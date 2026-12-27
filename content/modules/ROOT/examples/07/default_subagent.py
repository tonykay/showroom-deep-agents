import os
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

# No subagents defined
agent = create_deep_agent(
    model=MODEL,
    subagents=[],  # Empty list
)

result = agent.invoke({"messages": [("user",
    "Delegate this task to a subagent: Calculate the factorial of 10 and explain the result."
)]})

print("=== Result ===")
print(agent_response(result))
print("\n=== Delegation ===")
for msg in result["messages"]:
    if hasattr(msg, 'tool_calls') and msg.tool_calls:
        for tc in msg.tool_calls:
            if tc['name'] == 'task':
                print(f"Routed to: {tc['args'].get('subagent_type')}")
