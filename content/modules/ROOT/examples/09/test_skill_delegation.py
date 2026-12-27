import os
from deepagents import create_deep_agent

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

agent = create_deep_agent(
    model=MODEL,
    skills=["./skills/"],
)

response = agent.run("Write a summary about progressive disclosure in AI agents")
print(response)
