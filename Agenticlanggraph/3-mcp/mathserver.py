from mcp.server.mcpserver import MCPServer
mcp = MCPServer()

@mcp.tool()
def add(a:int,b:int)->int:
    """_summary_
    Add two numbers
    """
    return a + b

@mcp.tool()
def multiply(a:int,b:int)->int:
    """_Summary_
    Mulitply two numbers
    """
    return a*b

#The transport="stdio" argument tells the server to:
# use the standard input/output(stdin and stdout) to receive and respond to tool function calls.
if __name__=="__main__":
    mcp.run(transport="stdio")