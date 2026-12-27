import os
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from langchain_mcp_adapters.tools import load_mcp_tools
from deepagents import create_deep_agent
from utils import agent_response

MODEL = os.environ.get("DEEPAGENTS_MODEL", "anthropic:claude-sonnet-4-6")


async def main():
    # Connect to the MCP server as a subprocess
    server_params = StdioServerParameters(
        command="uv",
        args=["run", os.path.abspath("status_server.py")],
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # Load MCP tools into LangChain format
            tools = await load_mcp_tools(session)
            print(f"Loaded {len(tools)} MCP tools: {[t.name for t in tools]}")

            # Create a Deep Agent with MCP tools
            agent = create_deep_agent(model=MODEL, tools=tools)

            result = agent.invoke({"messages": [("user",
                "Check the status of GitHub and PyPI. "
                "Are they operational?"
            )]})

            print(agent_response(result))


asyncio.run(main())
