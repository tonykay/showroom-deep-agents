import os
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

agent = create_deep_agent(
    model=MODEL,
    system_prompt="""Before starting any task:
1. Always create a todo list with write_todos
2. Break work into steps of no more than 3 files each
3. Complete and check off each step before moving to the next
4. Never skip the planning phase""",
)

result = agent.invoke({"messages": [("user",
    "Create a Python project structure for a REST API with "
    "user authentication, database models, and tests."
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
