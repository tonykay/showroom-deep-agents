import os
from deepagents import create_deep_agent
from langfuse.langchain import CallbackHandler
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

# Initialize LangFuse tracing
langfuse_handler = CallbackHandler(
    session_id="workshop-tracing",
    tags=["deep-agents-workshop"],
)

agent = create_deep_agent(model=MODEL)

# Pass the handler via config — LangGraph forwards it to all LLM calls
result = agent.invoke(
    {"messages": [("user", "What tools do you have? List them briefly.")]},
    config={"callbacks": [langfuse_handler]},
)

print(agent_response(result))

# Flush to ensure all traces are sent
langfuse_handler.langfuse.flush()
print("\nTrace sent to LangFuse!")
