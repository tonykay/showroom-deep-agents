"""Read workshop pages the way a student does: commands in order, with includes resolved."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODULE = ROOT / "content/modules/ROOT"
PAGES = MODULE / "pages"
EXAMPLES = MODULE / "examples"

_BLOCK = re.compile(r'\[source,role="execute"\]\n----\n(.*?)\n----\n', re.S)
_INCLUDE = re.compile(r"^include::example\$(\S+?)\[\]$", re.M)
_HEREDOC = re.compile(r"<< *'?(\w+)'?(.*?)\n.*?\n\1(?=\n|$)", re.S)

# Commands the tests can run. `uv`, `deepagents` and `dcode` are stand-ins (see runner.py).
_RUNNABLE = re.compile(
    r"^(?:[A-Z_]+=\S+ +)*(?:mkdir|cp|cd|cat|ls|find|sort|chmod|deepagents|dcode|uv run (?:\S+/)?\w+\.py)\b"
)


def modules() -> dict[str, Path]:
    """Map a module number ("09") to its page."""
    return {p.name[:2]: p for p in sorted(PAGES.glob("[0-9][0-9]-*.adoc"))}


def resolve(text: str) -> str:
    return _INCLUDE.sub(lambda m: (EXAMPLES / m[1]).read_text().rstrip("\n"), text)


def raw_blocks(page: Path) -> list[str]:
    return _BLOCK.findall(page.read_text())


def _commands(block: str) -> list[str]:
    """The simple commands in a block, without heredoc bodies."""
    text = _HEREDOC.sub(r"\2", block).replace("\\\n", " ")
    parts = re.split(r"\n|\|\||&&|\||;", text)
    return [p.strip() for p in parts if p.strip() and not p.strip().startswith("#")]


def runnable(block: str) -> bool:
    # Tests already start in the project directory.
    if block.startswith("cd deep-agents-workshop"):
        return False
    return all(_RUNNABLE.match(c) for c in _commands(block))


def runs_script(block: str) -> bool:
    return any(re.search(r"\buv run \S+\.py\b", c) for c in _commands(block))


def blocks(page: Path) -> list[str]:
    """Commands on the page that the tests can run, ready for bash."""
    return [resolve(b) for b in raw_blocks(page) if runnable(b)]


def tested_modules() -> list[str]:
    return [n for n, p in modules().items() if any(runs_script(b) for b in blocks(p))]
