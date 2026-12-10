import asyncio
import json
import os
import re
from contextlib import AsyncExitStack
import httpx

from dotenv import load_dotenv
from openai import OpenAI

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

TOOLS_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = TOOLS_DIR
CONFIG_PATH=os.path.join(PROJECT_ROOT, "config.json")

load_dotenv()


def load_mcp_config(path=CONFIG_PATH)->dict:
    with open(path, "r", encoding="utf-8") as f:
        raw = f.read()
    def substitute(match):
        var = match.group(1)
        value = os.environ.get(var)
        if value is None:
            raise RuntimeError(
                f"{var} not found in .env"
            )
        return value
    resolved=re.sub(r"\$\{([A-Z0-9_]+)\}", substitute, raw,)
    config=json.loads(resolved)
    return config["mcpServers"]


class MCPManager:
    def __init__(self):
        self.stack=AsyncExitStack()
        self.openai_tools=[]
        self.tool_to_session={}
        self.connected_servers={}
    async def connect_all(self, servers:dict):
        for name, config in servers.items():
            http_client = await self.stack.enter_async_context(
                httpx.AsyncClient(
                headers=config.get("headers", {})
                )
            )
            read, write, _ = await self.stack.enter_async_context(
                streamable_http_client(
                    config["url"],
                    http_client=http_client,
                )
            )
            session=await self.stack.enter_async_context(
                ClientSession(read, write)
            )
            await session.initialize()
            tools=await session.list_tools()
            self.connected_servers[name]={
                "tool_count":len(tools.tools),
                "connected":True,
            }
            for tool in tools.tools:
                self.openai_tools.append({
                    "type":"function",
                    "function": {
                        "name": tool.name,
                        "description": tool.description,
                        "parameters": tool.inputSchema,
                    },
                })
                self.tool_to_session[tool.name]=session
    
    def list_servers(self):
        return self.connected_servers
    
    async def call_tool(self, tool_name: str, arguments:dict):
        session=self.tool_to_session[tool_name]
        result=await session.call_tool(
            tool_name,
            arguments,
        )
        if result.structuredContent is not None:
            return {
                "success":True,
                "result":result.structuredContent
                }
        if result.content:
            text = result.content[0].text
            try:
                return json.loads(text)
            except json.JSONDecodeError:
                pass
            return {
                "success":True,
                "result":text,
            }
        return {
            "success":True,
            "result":None,
        }

    
    async def aclose(self):
        await self.stack.aclose()