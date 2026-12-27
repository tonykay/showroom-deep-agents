import os
from deepagents import create_deep_agent
from langfuse.langchain import CallbackHandler
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

langfuse_handler = CallbackHandler(
    session_id="workshop-subagent-tracing",
    tags=["deep-agents-workshop", "subagents"],
)

researcher = {
    "name": "researcher",
    "description": "Research topics and provide concise summaries.",
    "system_prompt": "You are a research assistant. Be concise.",
}

agent = create_deep_agent(
    model=MODEL,
    subagents=[researcher],
)

result = agent.invoke(
    {"messages": [("user",
        "Use your researcher subagent to find out what the four pillars "
        "of Deep Agents are. Keep it brief."
    )]},
    config={"callbacks": [langfuse_handler]},
)

print(agent_response(result))
langfuse_handler.langfuse.flush()
print("\nTrace sent to LangFuse!")
