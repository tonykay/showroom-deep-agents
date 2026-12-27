import os
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

agent = create_deep_agent(model=MODEL)

result = agent.invoke({"messages": [("user",
    "Create a Python project structure for a REST API with "
    "user authentication, database models, and tests. "
    "Plan out the work first, then create the files."
)]})

# Show planning tool calls
for msg in result["messages"]:
    if hasattr(msg, 'tool_calls'):
        for tc in msg.tool_calls:
            if tc['name'] == 'write_todos':
                print("Planning step detected!")
                print(f"Todos: {tc['args']}")

# Show the final response
print("\n=== Agent Response ===")
print(agent_response(result))
