"""The stand-in model must behave like the APIs it replaces."""

import pytest
from fake_model import FakeModel
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import AIMessageChunk
from langchain_openai import ChatOpenAI


def lookup(city: str) -> str:
    """Look up a city."""
    return city


@pytest.mark.parametrize("stream", [False, True])
@pytest.mark.parametrize("api", ["anthropic", "chat", "responses"])
def test_text_and_tool_calls(api: str, stream: bool) -> None:
    fake = FakeModel()
    try:
        if api == "anthropic":
            model = ChatAnthropic(model_name="claude-sonnet-5-6", api_key="x", base_url=fake.url)
        else:
            model = ChatOpenAI(model="gpt-4o", api_key="x", base_url=f"{fake.url}/v1", use_responses_api=api == "responses")

        def ask(m):
            if not stream:
                return m.invoke("hi")
            total = AIMessageChunk("")
            for chunk in m.stream("hi"):
                total += chunk
            return total

        assert ask(model).text == "Example answer."
        calls = ask(model.bind_tools([lookup])).tool_calls
        assert [(c["name"], c["args"]) for c in calls] == [("lookup", {"city": "example"})]
    finally:
        fake.close()
