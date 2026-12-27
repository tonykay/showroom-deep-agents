import os
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

agent = create_deep_agent(
    model=MODEL,
    memory=["./AGENTS.md"],
)

result = agent.invoke({"messages": [("user",
    "I just decided we should also use Pydantic V2 for all data validation. "
    "Update the project's AGENTS.md to include this coding standard."
)]})

print(agent_response(result))
