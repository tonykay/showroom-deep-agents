import os
import sys
from importlib.metadata import version

from deepagents import create_deep_agent

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-5-6")

print(f"Deep Agents {version('deepagents')} is installed")

agent = create_deep_agent(model=MODEL)
print(f"Agent type: {type(agent).__name__}")

try:
    result = agent.invoke({"messages": [("user", "Reply with one word: ready")]})
except Exception as error:
    sys.exit(f"No reply from {MODEL}\n{type(error).__name__}: {error}")

print(f"Reply from {MODEL}: {result['messages'][-1].text}")
