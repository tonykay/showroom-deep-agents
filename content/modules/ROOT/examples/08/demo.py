import os
from pathlib import Path
from deepagents import create_deep_agent
from loader import load_subagents
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

# Load subagents from YAML
subagents = load_subagents(Path("subagents.yaml"))

agent = create_deep_agent(
    model=MODEL,
    subagents=subagents,
)

result = agent.invoke({"messages": [("user",
    "Research the key benefits of YAML for configuration management."
)]})

print(agent_response(result))
