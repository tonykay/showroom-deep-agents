"""Run every script the workshop tells students to run, in order."""

import os
from pathlib import Path

import pages
import pytest
from fake_model import FakeModel
from known_failures import KNOWN_FAILURES
from runner import Workspace

TRANSCRIPTS = Path(__file__).parent / ".transcripts"


@pytest.mark.parametrize("module", pages.tested_modules())
def test_module(module: str, tmp_path: Path, request: pytest.FixtureRequest) -> None:
    live = request.config.getoption("--live")
    if issue := KNOWN_FAILURES.get(module):
        request.applymarker(pytest.mark.xfail(reason=f"issue #{issue}", strict=not live))

    if live:
        if not os.environ.get("ANTHROPIC_API_KEY"):
            pytest.fail("--live needs ANTHROPIC_API_KEY")
        model, env = None, {k: v for k, v in os.environ.items() if k.startswith("DEEPAGENTS_")}
    else:
        model = FakeModel()
        env = {
            "ANTHROPIC_API_KEY": "offline", "ANTHROPIC_BASE_URL": model.url, "ANTHROPIC_API_URL": model.url,
            "OPENAI_API_KEY": "offline", "OPENAI_API_BASE": f"{model.url}/v1", "OPENAI_BASE_URL": f"{model.url}/v1",
        }
    try:
        workspace = Workspace(tmp_path, env)
        workspace.prepare(module)
        result = workspace.follow(module, timeout=600 if live else 60, model=model)
    finally:
        if model:
            model.close()

    TRANSCRIPTS.mkdir(exist_ok=True)
    (TRANSCRIPTS / f"{module}{'-live' if live else ''}.txt").write_text(result.transcript)
    if model and not result.problems:
        assert module == "02" or model.requests, "no script called the model"
    assert not result.problems, "\n\n".join(result.problems)
