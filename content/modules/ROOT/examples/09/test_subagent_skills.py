import os
from deepagents import create_deep_agent

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

reviewer_subagent = {
    "name": "code-reviewer",
    "description": "Reviews code for quality, security, and style issues.",
    "system_prompt": "You are a code review specialist.",
    "skills": ["./skills/"],
}

agent = create_deep_agent(
    model=MODEL,
    subagents=[reviewer_subagent],
)

response = agent.run("Please review authentication.py")
print(response)
