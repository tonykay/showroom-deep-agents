import os
from deepagents import create_deep_agent
from utils import agent_response, delegation_trace

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

# Point the SDK at the same skills directory the CLI uses
agent = create_deep_agent(
    model=MODEL,
    skills=["./skills/"],
)

result = agent.invoke({"messages": [("user",
    "Explain what a Python decorator does, for a beginner."
)]})

print(delegation_trace(result))
print(agent_response(result))
