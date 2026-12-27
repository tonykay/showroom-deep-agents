import os
from pathlib import Path
from deepagents import create_deep_agent
from load_agents_md import load_agents_md

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

# Load subagents from .deepagents/agents/ AGENTS.md files
subagents = load_agents_md(Path(".deepagents/agents"))

# Load skills from .deepagents/skills/
agent = create_deep_agent(
    model=MODEL,
    subagents=subagents,
    skills=[".deepagents/skills/"],
)

print(f"Loaded {len(subagents)} subagents:")
for sa in subagents:
    print(f"  {sa['name']} ({sa.get('model', 'inherited')})")

result = agent.invoke({"messages": [("user",
    "Research the Observer design pattern, then explain it for a beginner."
)]})

from utils import agent_response, delegation_trace
print(delegation_trace(result, subagents=subagents))
print(agent_response(result))
