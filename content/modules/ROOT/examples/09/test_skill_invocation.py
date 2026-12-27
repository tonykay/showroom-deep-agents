import os
from deepagents import create_deep_agent

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

agent = create_deep_agent(
    model=MODEL,
    skills=["./skills/"],
)

# Request 1: Triggers the code-review skill
response = agent.run("Review the authentication.py file for security issues")

# Request 2: Unrelated request
response = agent.run("What's 15 * 23?")
