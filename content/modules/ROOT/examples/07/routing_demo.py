import os
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

fact_finder = {
    "name": "fact_finder",
    "description": "Use this subagent to find quick facts, definitions, and basic information. Best for straightforward lookups.",
    "system_prompt": "You provide concise, factual answers. Focus on clarity and brevity.",
}

deep_analyst = {
    "name": "deep_analyst",
    "description": "Use this subagent for complex analysis requiring critical thinking, trade-off evaluation, and nuanced reasoning.",
    "system_prompt": "You perform deep analysis. Consider multiple perspectives, evaluate trade-offs, and provide thorough reasoning.",
}

agent = create_deep_agent(
    model=MODEL,
    subagents=[fact_finder, deep_analyst],
)

# Ambiguous task 1
result1 = agent.invoke({"messages": [("user", "What is REST?")]})

print("=== Task 1: What is REST? ===")
for msg in result1["messages"]:
    if hasattr(msg, 'tool_calls') and msg.tool_calls:
        for tc in msg.tool_calls:
            if tc['name'] == 'task':
                print(f"Routed to: {tc['args'].get('subagent_type')}\n")

# Ambiguous task 2
result2 = agent.invoke({"messages": [("user",
    "Should I use REST or GraphQL for my new API? Consider team expertise, tooling, and long-term maintenance.")]})

print("=== Task 2: REST vs GraphQL decision ===")
for msg in result2["messages"]:
    if hasattr(msg, 'tool_calls') and msg.tool_calls:
        for tc in msg.tool_calls:
            if tc['name'] == 'task':
                print(f"Routed to: {tc['args'].get('subagent_type')}\n")
