from mcp.server.mcpserver import MCPServer
mcp = MCPServer()

@mcp.tool()
async def get_weather(location:str)->str:
    """Get the weather of a location."""
    return "It's always raining in the California"

if __name__=="__main__":
    mcp.run(transport="streamable-http")