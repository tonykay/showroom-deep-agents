# Use MLflow instead of LangFuse for the tracing module

The tracing Bonus Module was written for LangFuse. LangFuse's self-hosted setup has since grown to seven services, and its cloud version needs an account, which is a lot to ask for one optional module. We are moving to MLflow: it is Apache-licensed, runs as a single local process, traces Deep Agents (including nested subagents) with one `mlflow.langchain.autolog()` call, and is the tool Red Hat ships in OpenShift AI, where it was a Technology Preview as of 3.4.

LangFuse remains a good choice for teams already running it. We teach one tool so that the module stays short.
