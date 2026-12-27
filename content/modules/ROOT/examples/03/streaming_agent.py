import os
from deepagents import create_deep_agent

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-5-6")

agent = create_deep_agent(model=MODEL)

question = {"messages": [("user", "Write a haiku about Python programming")]}

# stream_mode="messages" yields each piece of text as the model writes it
for token, metadata in agent.stream(question, stream_mode="messages"):
    print(token.text, end="", flush=True)
print()
