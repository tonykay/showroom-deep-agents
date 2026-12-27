import os
from deepagents import create_deep_agent

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

agent = create_deep_agent(
    model=MODEL,
    skills=["./skills/", "./skills-override/"],
)

response = agent.run("Review the authentication.py file")
print(response)
