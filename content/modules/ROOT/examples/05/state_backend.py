import os
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

# No backend parameter = StateBackend (ephemeral, in-memory)
agent = create_deep_agent(model=MODEL)

result = agent.invoke({"messages": [("user",
    "Create a file called 'notes.txt' with some content. "
    "Then read it back to verify."
)]})

print(agent_response(result))
