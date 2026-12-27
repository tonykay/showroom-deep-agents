import yaml
from pathlib import Path
from pydantic import BaseModel, Field, RootModel, ValidationError

class SubAgentConfig(BaseModel):
    """Schema for a single subagent in YAML."""
    description: str = Field(min_length=10)
    system_prompt: str = Field(min_length=20)
    model: str | None = None
    tools: list[str] = Field(default_factory=list)

class SubAgentsConfig(RootModel[dict[str, SubAgentConfig]]):
    """Schema for the entire subagents.yaml file."""
    pass

def validate_subagent_config(config_path: Path) -> dict:
    """Load and validate a subagents YAML file.

    Raises ValidationError if config is invalid.
    """
    with open(config_path) as f:
        raw_config = yaml.safe_load(f)

    # Validate with Pydantic V2
    validated = SubAgentsConfig(raw_config)
    return validated.model_dump()

# Test with valid config
try:
    config = validate_subagent_config(Path("subagents.yaml"))
    print("✓ Config is valid")
except ValidationError as e:
    print("✗ Config validation failed:")
    print(e)
