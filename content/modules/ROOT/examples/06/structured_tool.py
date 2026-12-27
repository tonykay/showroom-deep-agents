import os
from pydantic import BaseModel, Field
from langchain_core.tools import tool
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")

class CodeAnalysisInput(BaseModel):
    code: str = Field(description="The Python code to analyze")
    check_types: bool = Field(default=True, description="Whether to check for type hints")
    check_docstrings: bool = Field(default=True, description="Whether to check for docstrings")

@tool(args_schema=CodeAnalysisInput)
def analyze_code(code: str, check_types: bool = True, check_docstrings: bool = True) -> str:
    """Analyze Python code for quality issues like missing type hints and docstrings."""
    issues = []
    if check_types and "->" not in code and ":" not in code:
        issues.append("No type hints found")
    if check_docstrings and '"""' not in code and "'''" not in code:
        issues.append("No docstrings found")
    if not issues:
        return "Code looks good!"
    return "Issues found: " + ", ".join(issues)

agent = create_deep_agent(
    model=MODEL,
    tools=[analyze_code],
)

result = agent.invoke({"messages": [("user",
    "Analyze this code: def add(a, b): return a + b"
)]})

print(agent_response(result))
