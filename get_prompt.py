import asyncio
from fastmcp import Client

# 🔁 Replace with your actual FastMCP server URL (e.g., local or hosted)
SERVER_URL = "http://localhost:8000/mcp/"

client = Client(SERVER_URL)

async def main():
    async with client:
        prompts = await client.list_prompts()
        # prompts -> list[mcp.types.Prompt]

        for prompt in prompts:
            print(f"Prompt: {prompt.name}")
            print(f"Description: {prompt.description}")
            if prompt.arguments:
                print(f"Arguments: {[arg.name for arg in prompt.arguments]}")

    async with client:
        # Simple prompt without arguments
        result = await client.get_prompt("ask_about_any_topic", {"topic": "Generative AI"})
        print(result)

        # Access the generated messages
        for message in result.messages:
            print(f"Role: {message.role}")
            print(f"Content: {message.content}")

# Run the async main function
asyncio.run(main())