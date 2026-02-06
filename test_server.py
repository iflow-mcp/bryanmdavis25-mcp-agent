"""Simple test MCP server"""
import asyncio
from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name="test-server", instructions="Test MCP server")

@mcp.tool()
def test_tool(name: str) -> str:
    """A simple test tool"""
    return f"Hello, {name}!"

if __name__ == "__main__":
    mcp.run()
