from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq

from dotenv import load_dotenv
load_dotenv() # Load environment variables from .env file

import os
import asyncio
import sys

async def main():
    # Create a MultiServerMCPClient to connect to multiple MCP servers
    mcp_client = MultiServerMCPClient(
        # Connect to the math server and weather server
        {
            "math-server": {
                "command": sys.executable,
                "args": ["math-server.py"],
                "transport": "stdio",
            },
            "weather-server": {
                "url": "http://localhost:8000/mcp", # URL of the weather server
                "transport": "streamable-http",
            },
        }
    )

    # Create a ChatGroq language model
    llm = ChatGroq(model="llama-3.1-8b-instant")

    tools = await mcp_client.get_tools() # Get the tools available from the MCP servers

    # Create a ReAct agent that uses the MCP client to interact with the servers
    agent = create_agent(model=llm, tools=tools)

    # Use the agent to perform some tasks
    response1 = await agent.ainvoke({"messages": [{"role": "user", "content": "What is 5 + 3?"}]})
    print(response1["messages"][-1].content) # Should print "8"

    response2 = await agent.ainvoke({"messages": [{"role": "user", "content": "What is the current weather in New York?"}]})
    print(response2["messages"][-1].content) # Should print the weather report for New York


asyncio.run(main()) # Run the main function asynchronously