import os
from pydantic import BaseModel, Field
from deepagents import create_deep_agent

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")


class CodeIssue(BaseModel):
    severity: str = Field(description="CRITICAL, WARNING, or INFO")
    line: str = Field(description="Approximate location in the code")
    issue: str = Field(description="One-sentence description of the problem")
    fix: str = Field(description="One-sentence suggested fix")


class CodeReview(BaseModel):
    summary: str = Field(description="One-sentence overall assessment")
    issues: list[CodeIssue] = Field(description="List of issues found")
    score: int = Field(description="Quality score from 1-10")


agent = create_deep_agent(model=MODEL)

# Use with_structured_output to force the response into our schema
structured_agent = agent | (lambda result: result)  # passthrough for now

# The LangChain way: bind structured output to the model
from langchain.chat_models import init_chat_model

model = init_chat_model(MODEL)
structured_model = model.with_structured_output(CodeReview)

code_to_review = """
def get_user(id):
    data = eval(open(f"users/{id}.json").read())
    return data
"""

review = structured_model.invoke(
    f"Review this Python code and identify all issues:\n\n{code_to_review}"
)

# review is now a CodeReview object, not a string
print(f"Summary: {review.summary}")
print(f"Score: {review.score}/10")
print(f"\nIssues ({len(review.issues)}):")
for issue in review.issues:
    print(f"  [{issue.severity}] {issue.line}: {issue.issue}")
    print(f"    Fix: {issue.fix}")
