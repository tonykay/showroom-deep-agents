import os
from langchain_core.tools import tool
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

@tool
def word_count(text: str) -> int:
    """Count the number of words in the given text."""
    return len(text.split())

agent = create_deep_agent(
    model=MODEL,
    tools=[word_count],
)

result = agent.invoke({"messages": [("user",
    "How many words are in this sentence: "
    "'The quick brown fox jumps over the lazy dog'"
)]})

print(agent_response(result))
