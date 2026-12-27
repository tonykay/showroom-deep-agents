import os
from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

WORKSPACE = os.path.abspath("./workspace/myproject")

agent = create_deep_agent(
    model=MODEL,
    system_prompt=f"Your working directory is {WORKSPACE}. All file operations should use paths within this directory.",
    backend=FilesystemBackend(root_dir=WORKSPACE, virtual_mode=False),
)

result = agent.invoke({"messages": [("user",
    "List all files in the current directory."
)]})

print(agent_response(result))
