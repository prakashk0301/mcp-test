import asyncio
from fastmcp import Client

# ✅ Replace with your actual Render URL
# SERVER_URL = "https://mcp-test-413o.onrender.com/mcp/"
SERVER_URL = "http://localhost:8000/mcp/"


client = Client(SERVER_URL)

async def main():
    async with client:
        # 🔍 Check server availability
        await client.ping()
        print("✅ Server is up and responding!")

        # 📜 List available tools
        tools = await client.list_tools()
        tool_names = [tool.name for tool in tools]
        print("🛠 Available tools:", tool_names)

        if "greet" not in tool_names:
            print("❌ 'greet' tool not found on server.")
            return

        # 👋 Call the greet tool
        name = input("Enter your name: ")
        # result = await client.call_tool("limerick_greeting", {"name": name})
        result = await client.call_tool("greet", {"name": name})
        print("👋 Response from server:", result.content[0].text)

asyncio.run(main())
