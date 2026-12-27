import os
from deepagents import create_deep_agent
from langfuse.langchain import CallbackHandler

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

langfuse_handler = CallbackHandler(
    session_id="workshop-streaming-tracing",
    tags=["deep-agents-workshop", "streaming"],
)

agent = create_deep_agent(model=MODEL)

for event in agent.stream(
    {"messages": [("user", "Write a haiku about observability")]},
    config={"callbacks": [langfuse_handler]},
):
    for value in event.values():
        if not isinstance(value, dict):
            continue
        messages = value.get("messages")
        if messages is None:
            continue
        if hasattr(messages, 'value'):
            messages = messages.value
        if not isinstance(messages, list):
            messages = [messages]
        for msg in messages:
            if hasattr(msg, 'content') and msg.content:
                print(msg.content, end="", flush=True)

print()
langfuse_handler.langfuse.flush()
print("Trace sent to LangFuse!")
