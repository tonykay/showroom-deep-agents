from pathlib import Path
from validation import validate_subagent_config
from pydantic import ValidationError

# Test valid config
try:
    config = validate_subagent_config(Path("subagents.yaml"))
    print("✓ Config is valid")
    print(f"  Loaded {len(config)} subagents")
except ValidationError as e:
    print("✗ Config validation failed:")
    for error in e.errors():
        print(f"  - {error['loc']}: {error['msg']}")
