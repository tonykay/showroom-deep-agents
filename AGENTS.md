# AGENTS.md

Guidance for coding agents working in this repository.

## Project purpose

A zero-to-hero, Antora-based workshop on **LangChain Deep Agents** (`deepagents`), built on the [Showroom template](https://github.com/rhpds/showroom_template_nookbag) for Red Hat Demo Platform. It runs from a first agent to a multi-agent AIOps capstone, with optional Bonus Modules.

Use the terms in `GLOSSARY.md` (**Module**, **Exercise**, **Bonus Module**). Decisions that need explaining are in `docs/adr/`.

## Task tracking and delivery

- Track all work in **GitHub Issues** with the `gh` CLI. Do not add markdown TODO lists.
- `main` deploys straight to the public site. Work on a branch and open a pull request; the maintainer decides when to merge.
- The Deep Agents 0.7 update collects on `update/deepagents-0.7`: one issue and one pull request per Module, targeting that branch. The tag `workshop-deepagents-0.4` marks the content before the update.

## Build and preview

```bash
# Preview the site (append :z to the volume mount on SELinux systems)
podman run --rm --name antora -v $PWD:/antora -p 8080:8080 -i -t ghcr.io/juliaaano/antora-viewer

# Full local Showroom with terminal and code editor
./localroom.sh start
```

Output goes to `www/` (gitignored). Site config is in `site.yml`.

## Layout

```
content/modules/ROOT/
  nav.adoc              # Sidebar; every page must be listed here
  pages/                # One AsciiDoc page per Module
  examples/<NN>/        # Files students create, one directory per Module
  examples/capstone     # Symlink to solutions/capstone
solutions/capstone/     # Capstone reference implementation, included by Module 12
workshop-env/           # Tested dependency versions (pyproject.toml and uv.lock)
tests/                  # Runs the workshop's own code; see Testing
notebooks/              # Downloadable Jupyter notebook
docs/adr/               # Decision records
docs/superpowers/       # Historical plans and specs; not kept up to date
```

## One copy of each script

Every file a student creates lives once under `examples/`. The page includes it, in both tabs:

```asciidoc
Run::
+
[source,role="execute"]
----
cat > hello_agent.py << 'EOF'
include::example$03/hello_agent.py[]
EOF
----

Code Preview::
+
[source,python]
----
include::example$03/hello_agent.py[]
----
```

Never paste a script into a page. Antora skips dotfiles and files without an extension, so an example's file name can differ from the name the student uses (`15/Dockerfile.txt`). Example instruction files are named `AGENTS-example.md`, so that coding agents do not mistake them for instructions about this repository. When a Module revises a file, each version is its own example (`08/subagents-2.yaml`).

## Testing

```bash
uv run --project workshop-env pytest tests -n 8                # Offline: stand-in model, no API key, no cost
uv run --project workshop-env pytest tests -k "test_module and 09"  # One Module
uv run --project workshop-env pytest tests --live              # Real model: needs ANTHROPIC_API_KEY, costs money
```

The tests follow each page as a student would: they create the files, then run the scripts the page says to run. The offline run fails if a command fails, if a script uses a deprecated Deep Agents API, or if an agent is given skills or memory that do not load. That last failure is silent in normal use.

They do not run `dcode`, containers, cluster commands or the notebook, and they do not judge the quality of answers. Output from each run is saved in `tests/.transcripts/`.

Modules known to be broken are listed in `tests/known_failures.py` with their issue number. Remove the entry in the pull request that fixes the Module. A Module is done only when its live run passes too.

## Content conventions

- Second person ("you", not "participants").
- Numbered steps in every Exercise (`. Step`), and a summary section at the end of every Module.
- Commands students run use `[source,role="execute"]`. Other code uses `[source,python]`, `[source,yaml]` and so on.
- Creating a file and running it are separate steps.
- Sample output: `.Sample output (your results may vary)` followed by a plain `----` block. Shorten long output to the first and last few lines.
- Images: `image::name.png[align="center",link=self,window=blank,width=700]`. Keys: `kbd:[Ctrl+C]`.
- `[tabs]` is for Run/Code Preview pairs and single-command variants (Podman/Docker, oc/kubectl), not multi-step content.
- `site.yml` overrides `footer-scripts.hbs` and `head-styles.hbs`. Keep `clipboard.js` there or the copy buttons break.

## Python conventions

- Python 3.13, type hints, Pydantic v2 for structured output.
- `uv` only, never `pip`. Students run `uv run script.py`.
- Models are `"provider:model-name"` strings read from the environment, so students can switch without editing code:

```python
MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-5-6")
FAST_MODEL = os.environ.get("DEEPAGENTS_FAST_MODEL", "anthropic:claude-haiku-5-5")
```

- Print results with `agent_response()` from `utils.py` (created in Module 2). Some endpoints return a list of content blocks instead of a string.

## Deep Agents 0.7: what changed

The workshop was written for 0.4, and Modules not yet updated still show the old behaviour. These are the differences that catch people out. Check the [changelog](https://github.com/langchain-ai/deepagents/blob/main/libs/deepagents/CHANGELOG.md) before relying on memory.

- **Planning is opt-in.** `write_todos` exists only with `middleware=[TodoListMiddleware()]`, imported from `langchain.agents.middleware`. Each subagent needs its own.
- **There is no built-in base prompt.** `BASE_AGENT_PROMPT` is deprecated and will be removed in 0.9.0.
- **Always pass `model`.** Calling `create_deep_agent()` without one is deprecated.
- **`virtual_mode=True` is the default** for `FilesystemBackend` and `LocalShellBackend`. The agent sees `root_dir` as `/`, and paths outside it are rejected. Do not put the real absolute path in the system prompt.
- **`virtual_mode` does not contain shell commands.** With `LocalShellBackend`, `execute` can reach anything the user can.
- **Skills and memory need a backend that can see the files.** Without `backend=`, the agent's files live in memory, so `skills=["./skills/"]` and `memory=["./AGENTS.md"]` load nothing, without an error. Paths are relative to the backend's `root_dir`, and a skills path names the directory that contains the skill directories.
- **Agents have `invoke`, `ainvoke` and `stream`, not `run`.** MCP tools are async-only, so agents that use them need `ainvoke`.
- **The terminal tool is `dcode`**, from the `deepagents-code` package. It replaces the `deepagents` command from `deepagents-cli` and needs Python 3.14 or later, so install it as a standalone tool.

## Shell commands

Use non-interactive flags, because `cp`, `mv` and `rm` may be aliased to prompt: `cp -f`, `mv -f`, `rm -f`.
