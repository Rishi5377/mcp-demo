from mcp.server.fastmcp import FastMCP

mcp = FastMCP("weather-server") # Create a new MCP server with the name "weather-server"

@mcp.tool()
async def get_weather(location: str) -> str:
    """Get the current weather for a given location."""

    # For demonstration purposes, we'll return a hardcoded weather report.
    # In a real implementation, you would fetch this data from a weather API.

    return "The current weather is sunny with a temperature of 25°C."

# streamable-http transport is used for communication between the MCP server and clients over HTTP. 
# It allows clients to send requests to the server and receive responses over HTTP, making it suitable for web-based applications.
# It is used when internet is involved and you want to allow clients to access the server remotely.


if __name__ == "__main__":
    mcp.run(transport="streamable-http") # Start the MCP server