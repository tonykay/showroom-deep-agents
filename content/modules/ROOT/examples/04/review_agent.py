import os
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

agent = create_deep_agent(
    model=MODEL,
    system_prompt="""You are a senior Python code reviewer.
When reviewing code, always check for:
1. Type safety and proper type hints
2. Error handling
3. Security vulnerabilities
4. Performance considerations

Be direct and specific in your feedback.""",
)

result = agent.invoke({"messages": [("user", """Review this code:

def get_user(id):
    data = eval(open(f"users/{id}.json").read())
    return data
""")]})

print(agent_response(result))
