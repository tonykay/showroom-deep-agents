import os
from deepagents import create_deep_agent
from deepagents.backends import FilesystemBackend
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

WORKSPACE = os.path.abspath("./workspace")

agent = create_deep_agent(
    model=MODEL,
    system_prompt=f"Your working directory is {WORKSPACE}. All file operations should use paths within this directory.",
    backend=FilesystemBackend(root_dir=WORKSPACE, virtual_mode=False),
)

result = agent.invoke({"messages": [("user",
    "Create a directory called 'myproject' with a README.md and a main.py file. "
    "The README should describe the project. The main.py should have a hello world function. "
    "Then list the files you created and read back the README to verify it."
)]})

print(agent_response(result))
