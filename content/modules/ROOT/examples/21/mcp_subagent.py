import os
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")


async def main():
    server_params = StdioServerParameters(
        command="uv",
        args=["run", os.path.abspath("status_server.py")],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            mcp_tools = await load_mcp_tools(session)

            # Define a subagent with MCP tools
            status_checker = {
                "name": "sre_status_checker",
                "description": (
                    "Use this to check the operational status of infrastructure "
                    "services like GitHub, AWS S3, Cloudflare, PyPI, and Let's Encrypt. "
                    "Always use this first when investigating potential outages."
                ),
                "system_prompt": (
                    "You are an SRE status checker. Use your tools to check "
                    "service status pages and report findings clearly. "
                    "Flag any service that isn't fully operational."
                ),
                "tools": mcp_tools,
            }

            # Main agent with the status checker as a subagent
            agent = create_deep_agent(
                model=MODEL,
                system_prompt=(
                    "You are an SRE operations manager. When investigating "
                    "incidents, always check external service status first by "
                    "delegating to your sre_status_checker subagent."
                ),
                subagents=[status_checker],
            )

            result = agent.invoke({"messages": [("user",
                "We're seeing intermittent failures in our CI/CD pipeline. "
                "Check if GitHub and any of our external dependencies "
                "(PyPI, Cloudflare) are having issues."
            )]})

            print(agent_response(result))


asyncio.run(main())
