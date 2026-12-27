# Deep Agents Workshop Project

## Stack
- Python 3.13+ with uv package manager (never pip)
- deepagents SDK (LangChain + LangGraph)
- Model: configurable via DEEPAGENTS_MODEL env var

## Code Patterns
- All scripts use `MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")`
- Use `from utils import agent_response` for printing agent output
- FilesystemBackend requires `virtual_mode=False` and a system prompt with the working directory
- LocalShellBackend for exercises needing shell execution (execute tool)
- Run scripts with `uv run script.py` (not `python script.py`)
- Type hints on all function signatures
- Pydantic V2 for structured data

## Project Structure
- `utils.py` — agent_response() helper for multi-provider content format
- `workspace/` — agent file operations sandbox
- Scripts are standalone exercises, not a package

## Known Issues
- Reasoning models (qwen3, gpt-oss-120b) crash langchain-openai — use non-reasoning models
- Remote endpoints may return content as list of dicts — agent_response() handles this
- execute tool subprocess doesn't inherit full PATH — use basic commands or absolute paths
