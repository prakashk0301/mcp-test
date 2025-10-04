import asyncio
from fastmcp import Client

# 🔁 Replace with your actual FastMCP server URL (e.g., local or hosted)
SERVER_URL = "http://localhost:8000/mcp/"

client = Client(SERVER_URL)

async def main():
    async with client:
        # ✅ Check server health
        await client.ping()
        print("✅ Server is up and responding!")

        # 📜 List available resources
        resource_templates = await client.list_resource_templates()
        print(f"RESOURCES: {resource_templates}")
        resource_template_uris = [r.uriTemplate for r in resource_templates]
        print("📘 Available Resource Templates:", resource_template_uris)

        # ✉️ Input email for lookup
        email = input("Enter email to lookup: ").strip()

        # 🧭 Build resource URI
        resource_template_uri = f"users://email/{email}"

        if resource_template_uri not in resource_template_uris:
            print(f"⚠️ Resource not available directly: {resource_template_uri}")
            print("But trying to access it dynamically...")

        try:
            # 🔍 Read resource
            result = await client.read_resource(resource_template_uri)
            content = result[0].text
            print(f"📦 User data for {email}:\n{content}")
        except Exception as e:
            print("❌ Error retrieving user info:", e)

# Run the async main function
asyncio.run(main())
