from langchain_mcp_adapters.client import MultiServerMCPClient 
# from  langgraph.prebuilt import create_react_agent
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():
  client = MultiServerMCPClient(
    {
        "math": {
            "command": "python",
            # Make sure to update to the full absolute path to your math_server.py file
            "args": ["mathserver.py"],
            "transport": "stdio",
        },
        "weather": {
            # Make sure you start your weather server on port 8000
            "url": "http://localhost:8000/mcp",
            "transport": "streamable-http",
        }
    }
) 
  import os 
  os.environ['GROQ_API_KEY']=os.getenv('GROQ_API_KEY')

  tools = await client.get_tools()
  model = ChatGroq[model:"penai/gpt-oss-120b"]
  agent = create_agent(model, tools)
  math_response = await agent.ainvoke({"messages": "what's (3 + 5) x 12?"})
  weather_response = await agent.ainvoke({"messages": "what is the weather in nyc?"})