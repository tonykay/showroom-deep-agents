"""A local stand-in for the Anthropic and OpenAI chat APIs.

It costs nothing and gives the same answer every time. On the first turn it calls each
custom tool and one subagent, so that tool wiring is exercised; after that it replies
with text. Every request is recorded so that tests can check what the agent sent.
"""

import json
import re
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from typing import Any

BUILTIN_TOOLS = {
    "ls", "read_file", "write_file", "edit_file", "delete", "glob", "grep", "execute", "write_todos",
}


def example_value(schema: dict[str, Any], defs: dict[str, Any] | None = None) -> Any:
    """The smallest value that satisfies a JSON schema."""
    defs = defs or schema.get("$defs", {})
    if "$ref" in schema:
        return example_value(defs[schema["$ref"].rsplit("/", 1)[-1]], defs)
    if "enum" in schema:
        return schema["enum"][0]
    if "const" in schema:
        return schema["const"]
    for key in ("anyOf", "oneOf", "allOf"):
        if key in schema:
            return example_value(schema[key][0], defs)
    match schema.get("type"):
        case "object":
            props = schema.get("properties", {})
            return {k: example_value(props[k], defs) for k in schema.get("required", [])}
        case "array":
            return [example_value(schema.get("items", {}), defs)]
        case "integer" | "number":
            return schema.get("minimum", 1)
        case "boolean":
            return True
        case "null":
            return None
    return "example"


def plan_calls(tools: list[dict], first_turn: bool, forced: str | None) -> list[tuple[str, dict]]:
    if forced is not None:
        chosen = [t for t in tools if t["name"] == forced] or tools[:1]
    elif first_turn:
        chosen = [t for t in tools if t["name"] not in BUILTIN_TOOLS]
    else:
        chosen = []
    calls = []
    for t in chosen:
        args = example_value(t["schema"])
        if t["name"] == "task":
            names = re.findall(r"^\s*- \"?([\w-]+)\"?:", t["description"], re.M)
            custom = [n for n in names if n != "general-purpose"]
            args["subagent_type"] = (custom or ["general-purpose"])[0]
        calls.append((t["name"], args))
    return calls


class FakeModel:
    def __init__(self) -> None:
        self.requests: list[dict] = []
        fake = self

        class Handler(BaseHTTPRequestHandler):
            protocol_version = "HTTP/1.1"

            def log_message(self, *args: Any) -> None:
                pass

            def do_POST(self) -> None:
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                fake.requests.append(body)
                if self.path.startswith("/v1/messages"):
                    events, full = fake.anthropic(body)
                elif self.path.startswith("/v1/chat/completions"):
                    events, full = fake.openai(body)
                elif self.path.startswith("/v1/responses"):
                    events, full = fake.openai_responses(body)
                else:
                    self.send_error(404, f"fake model has no {self.path}")
                    return
                if body.get("stream"):
                    data, kind = events.encode(), "text/event-stream"
                else:
                    data, kind = json.dumps(full).encode(), "application/json"
                self.send_response(200)
                self.send_header("Content-Type", kind)
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)

        self._server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self._server.server_port}"
        threading.Thread(target=self._server.serve_forever, daemon=True).start()

    def close(self) -> None:
        self._server.shutdown()
        self._server.server_close()

    def sent_text(self) -> str:
        return json.dumps(self.requests, ensure_ascii=False)

    def anthropic(self, body: dict) -> tuple[str, dict]:
        tools = [
            {"name": t["name"], "description": t.get("description", ""), "schema": t["input_schema"]}
            for t in body.get("tools", []) if "input_schema" in t
        ]
        choice = body.get("tool_choice") or {}
        forced = {"tool": choice.get("name"), "any": ""}.get(choice.get("type"))
        seen = '"tool_result"' in json.dumps(body["messages"])
        fmt = (body.get("output_config") or {}).get("format") or body.get("output_format")
        text = json.dumps(example_value(fmt["schema"])) if fmt else "Example answer."
        content: list[dict] = [
            {"type": "tool_use", "id": f"toolu_{len(self.requests)}_{i}", "name": n, "input": a}
            for i, (n, a) in enumerate(plan_calls(tools, not seen, forced))
        ]
        stop = "tool_use" if content else "end_turn"
        content = content or [{"type": "text", "text": text}]
        usage = {"input_tokens": 1, "output_tokens": 1}
        msg = {
            "id": f"msg_{len(self.requests)}", "type": "message", "role": "assistant",
            "model": body["model"], "content": content, "stop_reason": stop,
            "stop_sequence": None, "usage": usage,
        }
        events = [{"type": "message_start", "message": {**msg, "content": [], "stop_reason": None}}]
        for i, c in enumerate(content):
            if c["type"] == "text":
                start, delta = {**c, "text": ""}, {"type": "text_delta", "text": c["text"]}
            else:
                start = {**c, "input": {}}
                delta = {"type": "input_json_delta", "partial_json": json.dumps(c["input"])}
            events += [
                {"type": "content_block_start", "index": i, "content_block": start},
                {"type": "content_block_delta", "index": i, "delta": delta},
                {"type": "content_block_stop", "index": i},
            ]
        events += [
            {"type": "message_delta", "delta": {"stop_reason": stop, "stop_sequence": None}, "usage": usage},
            {"type": "message_stop"},
        ]
        return "".join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in events), msg

    def openai(self, body: dict) -> tuple[str, dict]:
        tools = [
            {"name": f["name"], "description": f.get("description", ""), "schema": f.get("parameters", {})}
            for f in (t["function"] for t in body.get("tools", []) if t.get("type") == "function")
        ]
        seen = any(m["role"] == "tool" for m in body["messages"])
        calls = [
            {"index": i, "id": f"call_{len(self.requests)}_{i}", "type": "function",
             "function": {"name": n, "arguments": json.dumps(a)}}
            for i, (n, a) in enumerate(plan_calls(tools, not seen, None))
        ]
        message = {"role": "assistant", "content": None if calls else "Example answer."}
        if calls:
            message["tool_calls"] = calls
        finish = "tool_calls" if calls else "stop"
        base = {"id": f"chatcmpl-{len(self.requests)}", "created": 0, "model": body["model"]}
        full = {
            **base, "object": "chat.completion",
            "choices": [{"index": 0, "message": message, "finish_reason": finish}],
            "usage": {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2},
        }
        chunk = {**base, "object": "chat.completion.chunk"}
        chunks = [
            {**chunk, "choices": [{"index": 0, "delta": message, "finish_reason": None}]},
            {**chunk, "choices": [{"index": 0, "delta": {}, "finish_reason": finish}]},
        ]
        return "".join(f"data: {json.dumps(c)}\n\n" for c in chunks) + "data: [DONE]\n\n", full

    def openai_responses(self, body: dict) -> tuple[str, dict]:
        tools = [
            {"name": t["name"], "description": t.get("description", ""), "schema": t.get("parameters", {})}
            for t in body.get("tools", []) if t.get("type") == "function"
        ]
        turn = len(self.requests)
        items = body["input"] if isinstance(body["input"], list) else []
        seen = any(i.get("type") == "function_call_output" for i in items)
        output: list[dict] = [
            {"type": "function_call", "id": f"fc_{turn}_{i}", "call_id": f"call_{turn}_{i}",
             "name": n, "arguments": json.dumps(a), "status": "completed"}
            for i, (n, a) in enumerate(plan_calls(tools, not seen, None))
        ] or [
            {"type": "message", "id": f"msg_{turn}", "role": "assistant", "status": "completed",
             "content": [{"type": "output_text", "text": "Example answer.", "annotations": []}]}
        ]
        full = {
            "id": f"resp_{turn}", "object": "response", "created_at": 0, "model": body["model"],
            "status": "completed", "output": output, "parallel_tool_calls": True, "tool_choice": "auto",
            "tools": [], "error": None, "incomplete_details": None, "instructions": None, "metadata": {},
            "usage": {"input_tokens": 1, "output_tokens": 1, "total_tokens": 2,
                      "input_tokens_details": {"cached_tokens": 0},
                      "output_tokens_details": {"reasoning_tokens": 0}},
        }
        events: list[dict] = [{"type": "response.created", "response": {**full, "status": "in_progress", "output": []}}]
        for i, item in enumerate(output):
            if item["type"] == "message":
                events += [
                    {"type": "response.output_item.added", "output_index": i, "item": {**item, "content": []}},
                    {"type": "response.output_text.delta", "output_index": i, "content_index": 0,
                     "item_id": item["id"], "delta": "Example answer.", "logprobs": []},
                ]
            else:
                events += [
                    {"type": "response.output_item.added", "output_index": i, "item": {**item, "arguments": ""}},
                    {"type": "response.function_call_arguments.delta", "output_index": i,
                     "item_id": item["id"], "delta": item["arguments"]},
                ]
            events.append({"type": "response.output_item.done", "output_index": i, "item": item})
        events.append({"type": "response.completed", "response": full})
        for n, e in enumerate(events):
            e["sequence_number"] = n
        return "".join(f"event: {e['type']}\ndata: {json.dumps(e)}\n\n" for e in events), full
