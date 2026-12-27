import os
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

subagents = [
    {
        "name": "researcher",
        "description": "Research topics using web search.",
        "system_prompt": "You are a research assistant.",
        "model": "openai:gpt-4o",
    },
    {
        "name": "analyst",
        "description": "Deep analysis requiring careful reasoning.",
        "system_prompt": "You are an analytical expert.",
        "model": MODEL,
    },
]

agent = create_deep_agent(
    model=MODEL,
    memory=["./AGENTS.md"],
    subagents=subagents,
)

result = agent.invoke({"messages": [("user",
    "Research the top 3 Python async frameworks and have the analyst compare them."
)]})

print(agent_response(result))
