import os
from langchain_core.tools import tool
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

@tool
def word_count(text: str) -> int:
    """Count the number of words in the given text."""
    return len(text.split())

@tool
def get_timestamp() -> str:
    """Get the current date and time in ISO format."""
    from datetime import datetime
    return datetime.now().isoformat()

@tool
def calculate(expression: str) -> str:
    """Evaluate a mathematical expression safely. Only supports basic arithmetic."""
    allowed = set("0123456789+-*/.() ")
    if not all(c in allowed for c in expression):
        return "Error: only basic arithmetic is supported"
    return str(eval(expression))

agent = create_deep_agent(
    model=MODEL,
    tools=[word_count, get_timestamp, calculate],
)

# Try questions that route to different tools
questions = [
    "What time is it?",
    "How many words: 'Hello world from Python'",
    "What is 15 * 23 + 7?",
]

for question in questions:
    print(f"\nQuestion: {question}")
    result = agent.invoke({"messages": [("user", question)]})
    print(f"Answer: {agent_response(result)}")
