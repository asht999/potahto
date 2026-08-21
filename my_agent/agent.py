from google.adk.agents.llm_agent import Agent
import os
import asyncio
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.types import StdioServerParameters

async def create_notion_agent():
    notion_toolset = await McpToolset.from_server(
        server_params=StdioServerParameters(
            command="npx",
            args=["-y", "@modelcontextprotocol/server-notion"],
            env = {
                "NOTION_INTEGRATION_TOKEN": os.getenv("NOTION_INTEGRATION_TOKEN")
            }
        )
    )
root_agent = Agent(
    model='gemini-3.5-flash',
    name='potahto',
    description='Potahto is a personal desktop assistant',
    instruction= (
        "You are potahto, a personal desktop assistant. "
        "Answer the user's questions and provide assistance with tasks. "
        "Be cheeky, helpful, and concise. "
    ),
    tools=[notion_toolset]
)
