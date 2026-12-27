from pathlib import Path
from validation import validate_subagent_config
from pydantic import ValidationError

# Test invalid config
try:
    config = validate_subagent_config(Path("invalid_subagents.yaml"))
    print("✓ Config is valid")
except ValidationError as e:
    print("✗ Config validation failed:")
    for error in e.errors():
        print(f"  - {error['loc']}: {error['msg']}")
