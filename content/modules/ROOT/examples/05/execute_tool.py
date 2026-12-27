import os
from deepagents import create_deep_agent
from deepagents.backends import LocalShellBackend
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")
WORKSPACE = os.path.abspath("./workspace")

agent = create_deep_agent(
    model=MODEL,
    system_prompt=f"Your working directory is {WORKSPACE}.",
    backend=LocalShellBackend(root_dir=WORKSPACE, virtual_mode=False),
)

result = agent.invoke({"messages": [("user",
    "Use your execute tool to run 'ls -la' to show the contents of the current directory, "
    "then run 'date' to show the current date and time. "
    "Then find out which python is being used and what version it is."
)]})

print(agent_response(result))
