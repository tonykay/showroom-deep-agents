def agent_response(result):
    """Extract the text content from an agent result.

    Handles both string content (Anthropic, OpenAI) and list-of-blocks
    content (some vLLM/LiteLLM endpoints).
    """
    content = result["messages"][-1].content
    if isinstance(content, list):
        return "\n".join(
            b["text"] for b in content
            if isinstance(b, dict) and b.get("type") == "text"
        )
    return content


def delegation_trace(result, subagents=None):
    """Show the sequence of subagent delegations from an agent result.

    Prints each task() tool call: which subagent was called, its model
    (if subagents config is provided), and what it was asked to do.

    Args:
        result: The agent invocation result dict.
        subagents: Optional list of subagent dicts — if provided,
                   the model for each subagent is shown in the trace.
    """
    # Build name -> model lookup if subagents provided
    models = {}
    if subagents:
        for sa in subagents:
            models[sa["name"]] = sa.get("model", "inherited")

    steps = []
    for msg in result["messages"]:
        if hasattr(msg, 'tool_calls') and msg.tool_calls:
            for tc in msg.tool_calls:
                if tc['name'] == 'task':
                    args = tc['args']
                    agent_name = args.get('subagent_type', 'unknown')
                    desc = args.get('description', '')[:80]
                    steps.append((agent_name, desc))

    if not steps:
        return "No delegations found."

    lines = ["", "=== Delegation Trace ==="]
    for i, (agent_name, desc) in enumerate(steps, 1):
        model_info = f" ({models[agent_name]})" if agent_name in models else ""
        lines.append(f"  Step {i}: {agent_name}{model_info}")
        lines.append(f"          {desc}...")
    lines.append(f"  Total: {len(steps)} delegation(s)")
    lines.append("")
    return "\n".join(lines)
