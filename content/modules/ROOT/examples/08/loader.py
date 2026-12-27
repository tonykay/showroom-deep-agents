import os
import yaml
from pathlib import Path
from tools import web_search

def load_subagents(config_path: Path) -> list:
    """Load subagent definitions from a YAML file.

    Maps tool name strings in YAML to actual tool objects.
    This is a custom utility—deepagents doesn't natively
    load subagents from files.

    Model precedence (highest wins):
      1. Environment variable: {NAME}_MODEL (e.g. RESEARCHER_MODEL)
      2. YAML model: field
      3. No model — inherits from the main agent
    """
    # Registry of available tools
    available_tools = {
        "web_search": web_search,
    }

    with open(config_path) as f:
        config = yaml.safe_load(f)

    subagents = []
    for name, spec in config.items():
        subagent = {
            "name": name,
            "description": spec["description"],
            "system_prompt": spec["system_prompt"],
        }

        # Model: check env var override first, then YAML, then inherit
        # e.g. "researcher" checks RESEARCHER_MODEL
        #      "fact-checker" checks FACT_CHECKER_MODEL
        env_key = f"{name.upper().replace('-', '_')}_MODEL"
        model = os.environ.get(env_key, spec.get("model"))
        if model:
            subagent["model"] = model

        # Optional: tools
        if "tools" in spec:
            # Map tool name strings to actual tool objects
            subagent["tools"] = [available_tools[t] for t in spec["tools"]]

        subagents.append(subagent)

    return subagents
