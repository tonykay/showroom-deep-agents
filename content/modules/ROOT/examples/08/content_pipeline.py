import os
from pathlib import Path
from deepagents import create_deep_agent
from loader import load_subagents
from utils import agent_response, delegation_trace

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

# Load all three subagents
subagents = load_subagents(Path("subagents.yaml"))

agent = create_deep_agent(
    model=MODEL,
    subagents=subagents,
)

result = agent.invoke({"messages": [("user",
    "Create a 3-paragraph explanation of microservices architecture. "
    "First research the topic, then write the content, then review it for quality."
)]})

# Show which subagents were called, their models, and in what order
print(delegation_trace(result, subagents=subagents))
print(agent_response(result))
