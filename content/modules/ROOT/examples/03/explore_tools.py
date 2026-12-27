import os
import re
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

agent = create_deep_agent(model=MODEL)

result = agent.invoke({"messages": [("user",
    "List your tools. For each tool give the name and a one-line description. "
    "Use plain text, one tool per line, format: tool_name - description"
)]})

# Clean up any markdown formatting for terminal display
content = agent_response(result)
content = re.sub(r'\*\*([^*]+)\*\*', r'\1', content)  # Remove bold
content = re.sub(r'`([^`]+)`', r'\1', content)         # Remove code ticks
print(content)
