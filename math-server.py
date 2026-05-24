from mcp.server.fastmcp import FastMCP

mcp = FastMCP("math-server") # Create a new MCP server with the name "math-server"

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers together."""

    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract one number from another."""

    return a - b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers together."""

    return a * b

@mcp.tool()
def divide(a: int, b: int) -> int:
    """Divide one number by another."""

    if b == 0:
        raise ValueError("Cannot divide by zero.")
    
    return a / b

# stdio transport is used for communication between the MCP server and clients. 
# It allows the server to read requests from standard input and write responses to standard output.
# Mainly used when no internet is involved.

if __name__ == "__main__":
    mcp.run(transport="stdio") # Start the MCP server