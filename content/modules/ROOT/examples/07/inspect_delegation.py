import os
from deepagents import create_deep_agent

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

researcher = {
    "name": "researcher",
    "description": "Use this subagent to research topics and gather information. It focuses on finding facts and summarizing them clearly.",
    "system_prompt": """You are a research assistant. When given a topic:
1. Break it down into key aspects
2. Provide factual, well-organized information
3. Cite your reasoning
4. Keep responses concise but thorough""",
}

agent = create_deep_agent(
    model=MODEL,
    subagents=[researcher],
)

result = agent.invoke({"messages": [("user",
    "Research the key differences between REST and GraphQL APIs. "
    "Delegate this to your research subagent."
)]})

print("=== Delegation Analysis ===\n")
for msg in result["messages"]:
    if hasattr(msg, 'tool_calls') and msg.tool_calls:
        for tc in msg.tool_calls:
            if tc['name'] == 'task':
                print(f"Delegated to: {tc['args'].get('subagent_type')}")
                print(f"Task description: {tc['args'].get('description')[:100]}...")
                print()
