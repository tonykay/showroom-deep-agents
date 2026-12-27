import os
import yaml
from pathlib import Path
from tools import web_search

def load_subagents_from_dir(dir_path: Path) -> list:
    """Load subagent definitions from a directory of YAML files.

    Same env var override as loader.py — {NAME}_MODEL overrides YAML.
    """
    available_tools = {
        "web_search": web_search,
    }

    subagents = []
    for yaml_file in sorted(dir_path.glob("*.yaml")):
        with open(yaml_file) as f:
            spec = yaml.safe_load(f)

        name = yaml_file.stem  # filename without extension
        subagent = {
            "name": name,
            "description": spec["description"],
            "system_prompt": spec["system_prompt"],
        }

        # Model: env var override, then YAML, then inherit
        env_key = f"{name.upper().replace('-', '_')}_MODEL"
        model = os.environ.get(env_key, spec.get("model"))
        if model:
            subagent["model"] = model

        if "tools" in spec:
            subagent["tools"] = [available_tools[t] for t in spec["tools"]]

        subagents.append(subagent)

    return subagents
