import os
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")
FAST_MODEL = os.environ.get("DEEPAGENTS_FAST_MODEL", "anthropic:claude-haiku-4-5-20251001")

subagents = [
    {
        "name": "researcher",
        "description": "Research topics and gather information.",
        "system_prompt": "You are a research assistant.",
        "model": FAST_MODEL,
    }
]

agent = create_deep_agent(
    model=MODEL,
    memory=["./AGENTS.md"],
    skills=["./skills/"],
    subagents=subagents,
)

result = agent.invoke({"messages": [("user",
    "Research the latest FastAPI best practices for async database operations, "
    "then review our authentication.py file against those best practices. "
    "Make sure your review follows our project's coding standards."
)]})

print(agent_response(result))
