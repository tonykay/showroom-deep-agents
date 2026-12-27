import os
from importlib.metadata import version

from deepagents import create_deep_agent

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-5-6")

print(f"Deep Agents {version('deepagents')} is installed")

agent = create_deep_agent(model=MODEL)
print(f"Agent type: {type(agent).__name__}")

result = agent.invoke({"messages": [("user", "Reply with one word: ready")]})
print(f"Reply from {MODEL}: {result['messages'][-1].text}")
