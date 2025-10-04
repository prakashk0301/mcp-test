import asyncio
import os
from fastmcp import Client

# ✅ Use environment variable for API key
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
if not TAVILY_API_KEY:
    raise ValueError("Missing TAVILY_API_KEY in environment variables.")

SERVER_URL = f"https://mcp.tavily.com/mcp/?tavilyApiKey={TAVILY_API_KEY}"
print(SERVER_URL)
client = Client(SERVER_URL)


async def main():
    async with client:
        # 🔍 Check server availability
        await client.ping()
        print("✅ Server is up and responding!")

        # 🛠 List available tools
        tools = await client.list_tools()
        tool_names = [tool.name for tool in tools]
        print("🧰 Available tools:", tool_names)

        # ✅ Check if Tavily search tool exists
        if "tavily_search" not in tool_names:
            print("❌ 'tavily_search' tool not found on server.")
            return

        # 🔎 Get query from user
        query = input("Enter your search query: ")
        result = await client.call_tool("tavily_search", {"query": query})

        # 🖨 Display search results
        for idx, content in enumerate(result.content):
            print(f"\n📄 Result {idx + 1}:\n{content.text.strip()}")


# 🚀 Run the event loop
asyncio.run(main())
