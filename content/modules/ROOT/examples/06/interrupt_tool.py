import os
from langchain_core.tools import tool
from langgraph.checkpoint.memory import MemorySaver
from langgraph.types import Command
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

@tool
def word_count(text: str) -> int:
    """Count the number of words in the given text."""
    return len(text.split())

@tool
def calculate(expression: str) -> str:
    """Evaluate a mathematical expression safely. Only supports basic arithmetic."""
    allowed = set("0123456789+-*/.() ")
    if not all(c in allowed for c in expression):
        return "Error: only basic arithmetic is supported"
    return str(eval(expression))

# Interrupts require a checkpointer to save state between pause and resume
checkpointer = MemorySaver()

agent = create_deep_agent(
    model=MODEL,
    tools=[word_count, calculate],
    interrupt_on={"calculate": True},
    checkpointer=checkpointer,
)

# The agent will pause before executing the calculate tool
config = {"configurable": {"thread_id": "interrupt-demo"}}
print("Sending: 'What is 100 * 50?'")
result = agent.invoke(
    {"messages": [("user", "What is 100 * 50?")]},
    config=config,
)

# Check if we hit an interrupt
state = agent.get_state(config)
if state.next:
    print(f"\n*** INTERRUPT: Agent paused at {state.next} ***")
    # Show what the agent wants to do
    last_msg = state.values["messages"][-1]
    if hasattr(last_msg, 'tool_calls'):
        for tc in last_msg.tool_calls:
            print(f"    Tool: {tc['name']}")
            print(f"    Args: {tc['args']}")

    # Auto-approve for demo purposes
    print("\n[Auto-approving for demo...]")
    # Resume by providing approval decisions
    decisions = {"decisions": [{"type": "approve"}]}
    result = agent.invoke(Command(resume=decisions), config=config)
    print(f"\nResult: {agent_response(result)}")
else:
    print(f"Result: {agent_response(result)}")
