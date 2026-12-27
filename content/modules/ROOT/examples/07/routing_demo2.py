import os
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

fact_finder = {
    "name": "fact_finder",
    "description": "Use this subagent for ANY API-related questions, whether simple or complex.",
    "system_prompt": "You provide concise, factual answers. Focus on clarity and brevity.",
}

deep_analyst = {
    "name": "deep_analyst",
    "description": "Use this subagent for non-API analysis requiring critical thinking.",
    "system_prompt": "You perform deep analysis. Consider multiple perspectives, evaluate trade-offs, and provide thorough reasoning.",
}

agent = create_deep_agent(
    model=MODEL,
    subagents=[fact_finder, deep_analyst],
)

result = agent.invoke({"messages": [("user",
    "Should I use REST or GraphQL for my new API? Consider team expertise, tooling, and long-term maintenance.")]})

print("=== With changed descriptions ===")
for msg in result["messages"]:
    if hasattr(msg, 'tool_calls') and msg.tool_calls:
        for tc in msg.tool_calls:
            if tc['name'] == 'task':
                print(f"Routed to: {tc['args'].get('subagent_type')}\n")
