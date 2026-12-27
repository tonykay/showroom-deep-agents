import os
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

agent = create_deep_agent(
    model=MODEL,
    memory=["./AGENTS.md"],
)

result = agent.invoke({"messages": [("user",
    "What coding standards should I follow in this project?"
)]})

print(agent_response(result))
