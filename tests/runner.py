"""Follow a module's commands in a throwaway workspace."""

import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

import pages

# Signs that something is wrong even though the script exits normally.
_BAD_OUTPUT = [
    (re.compile(r"Cannot load skills from .*"), "skills path does not exist"),
    (re.compile(r".*(?:deprecated|removed) in `*deepagents[ =].*"), "deprecated Deep Agents API"),
]
_BAD_REQUEST = [
    ("(No skills available yet", "the agent was given `skills=` but none loaded"),
    ("(No memory loaded)", "the agent was given `memory=` but none loaded"),
]


@dataclass
class Result:
    problems: list[str] = field(default_factory=list)
    transcript: str = ""


class Workspace:
    def __init__(self, tmp: Path, extra_env: dict[str, str]) -> None:
        self.root = tmp / "deep-agents-workshop"
        self.cwd_file = tmp / "cwd"
        home, shims = tmp / "home", tmp / "shims"
        for d in (self.root, home, shims):
            d.mkdir()
        self._shim(shims / "uv", f'[ "$1" = run ] && shift\nexec "{sys.executable}" "$@"')
        # The terminal agent needs a person or a real model, so it is not run here.
        for name in ("deepagents", "dcode"):
            self._shim(shims / name, 'echo "[not run by tests] $0 $*"')
        env = {k: v for k, v in os.environ.items() if not k.startswith(("LANGSMITH_", "LANGCHAIN_", "DEEPAGENTS_"))}
        self.env = {
            **env,
            "HOME": str(home),
            "PATH": f"{shims}:{Path(sys.executable).parent}:{env['PATH']}",
            "PYTHONWARNINGS": "default",
            **extra_env,
        }
        self.reset_cwd()

    @staticmethod
    def _shim(path: Path, body: str) -> None:
        path.write_text(f"#!/bin/bash\n{body}\n")
        path.chmod(0o755)

    def reset_cwd(self) -> None:
        self.cwd_file.write_text(str(self.root))

    def bash(self, block: str, timeout: int) -> tuple[int, str]:
        script = f'set -eo pipefail\ntrap \'pwd > "{self.cwd_file}"\' EXIT\n{block}\n'
        try:
            p = subprocess.run(
                ["bash", "-c", script], cwd=self.cwd_file.read_text().strip(), env=self.env, text=True,
                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=timeout,
            )
        except subprocess.TimeoutExpired as e:
            return 124, f"{(e.stdout or b'').decode(errors='replace')}\ntimed out after {timeout}s"
        return p.returncode, p.stdout

    def prepare(self, module: str) -> None:
        """Create the files from earlier modules without running their scripts.

        Errors are ignored here: each module's own test reports them.
        """
        for number, page in pages.modules().items():
            if number >= module:
                break
            self.reset_cwd()
            for block in pages.blocks(page):
                if not pages.runs_script(block):
                    self.bash(block, timeout=20)
        self.reset_cwd()

    def follow(self, module: str, timeout: int, model=None) -> Result:
        result = Result()
        for block in pages.blocks(pages.modules()[module]):
            label = block.splitlines()[0] if not pages.runs_script(block) else block
            before = len(model.requests) if model else 0
            code, out = self.bash(block, timeout)
            result.transcript += f"$ {label}\n{out}\n"
            if code:
                result.problems.append(f"`{label}` exited with {code}:\n{out[-1500:]}")
            for pattern, why in _BAD_OUTPUT:
                if m := pattern.search(out):
                    result.problems.append(f"`{label}`: {why}: {m[0].strip()[:300]}")
            if model:
                sent = str(model.requests[before:])
                result.problems += [f"`{label}`: {why}" for marker, why in _BAD_REQUEST if marker in sent]
        return result
