import os
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")
FAST_MODEL = os.environ.get("DEEPAGENTS_FAST_MODEL", "anthropic:claude-haiku-4-5-20251001")

researcher = {
    "name": "researcher",
    "description": "Research topics and gather factual information.",
    "system_prompt": "You are a research assistant. Provide clear, organized facts.",
    "model": FAST_MODEL,
}

analyst = {
    "name": "analyst",
    "description": "Perform deep analysis requiring careful reasoning.",
    "system_prompt": "You are an analytical expert. Consider multiple angles, evaluate trade-offs, and provide thorough reasoning.",
    "model": MODEL,
}

agent = create_deep_agent(
    model=MODEL,
    subagents=[researcher, analyst],
)

# Simple research task -> Haiku
result1 = agent.invoke({"messages": [("user", "What are the main features of Python?")]})
print("Task 1 complete (routed to researcher/Haiku)\n")

# Complex analysis -> Sonnet
result2 = agent.invoke({"messages": [("user",
    "Analyze whether Python or Rust is better for building a high-performance data processing pipeline. "
    "Consider performance, developer productivity, ecosystem maturity, and hiring.")]})
print("Task 2 complete (routed to analyst/Sonnet)\n")
