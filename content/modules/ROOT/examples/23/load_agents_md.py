import os
import re
from pathlib import Path


def load_agents_md(agents_dir: Path) -> list:
    """Load subagent definitions from AGENTS.md files.

    Each subdirectory in agents_dir should contain an AGENTS.md
    with YAML frontmatter (name, description, model) and a
    markdown body (system_prompt).

    Same env var override as the YAML loader:
    {NAME}_MODEL overrides the frontmatter model.
    """
    subagents = []
    for agent_dir in sorted(agents_dir.iterdir()):
        agents_md = agent_dir / "AGENTS.md"
        if not agents_md.is_file():
            continue

        text = agents_md.read_text()

        # Parse YAML frontmatter between --- markers
        match = re.match(r'^---\s*\n(.*?)\n---\s*\n(.*)', text, re.DOTALL)
        if not match:
            continue

        frontmatter, body = match.groups()

        # Simple YAML parsing for flat key: value pairs
        meta = {}
        for line in frontmatter.strip().splitlines():
            if ':' in line:
                key, val = line.split(':', 1)
                meta[key.strip()] = val.strip()

        name = meta.get("name", agent_dir.name)
        subagent = {
            "name": name,
            "description": meta.get("description", ""),
            "system_prompt": body.strip(),
        }

        # Model: env var override, then frontmatter, then inherit
        env_key = f"{name.upper().replace('-', '_')}_MODEL"
        model = os.environ.get(env_key, meta.get("model"))
        if model:
            subagent["model"] = model

        subagents.append(subagent)

    return subagents
