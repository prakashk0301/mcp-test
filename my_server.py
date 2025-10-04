import os
from openai import OpenAI
import pandas as pd
from fastmcp import FastMCP
from fastmcp.exceptions import ResourceError

mcp = FastMCP("My MCP Server")

@mcp.tool
def greet(name: str) -> str:
    """
    Generate a warm greeting for the given name using OpenAI's GPT model.

    Args:
        name (str): The name of the person to greet.

    Returns:
        str: A warm greeting if successful, or an error message if the API key
             is missing or the API call fails.
    """
    import os  # Optional: keep here if you're encapsulating the logic

    if not os.getenv("OPENAI_API_KEY"):
        return "🔒 OpenAI API key not configured."

    try:
        openai_client = OpenAI()

        response = openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a friendly assistant."},
                {"role": "user", "content": f"Write a warm greeting to {name}."}
            ],
            temperature=0.7,
            max_tokens=60,
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"❌ OpenAI error: {e}"


@mcp.tool
def limerick_greeting(name: str) -> str:
    """
    Generate a friendly limerick greeting using OpenAI's GPT model.

    Args:
        name (str): The name of the person to greet.

    Returns:
        str: A limerick-style greeting if successful, or an error message
             if the API key is missing or the request fails.
    """


    if not os.getenv("OPENAI_API_KEY"):
        return "🔒 OpenAI API key not configured."

    try:
        openai_client = OpenAI()

        response = openai_client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a witty poet who writes limericks."},
                {"role": "user", "content": f"Write a friendly limerick to greet someone named {name}."}
            ],
            temperature=0.8,
            max_tokens=80,
        )
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"❌ OpenAI error: {e}"

@mcp.resource("users://email/{email}")
def get_user_by_email(email: str) -> dict:
    """Fetch user info by email from CSV."""
    # Load user data from CSV
    user_df = pd.read_csv("users.csv")

    # Index the dataframe by email for faster lookup
    user_data_by_email = user_df.set_index("email").to_dict(orient="index")

    user_info = user_data_by_email.get(email)
    if not user_info:
        raise ResourceError(f"No user found for email: {email}")
    return user_info

# Basic prompt returning a string (converted to user message automatically)
@mcp.prompt(name="ask_about_any_topic")
def ask_about_topic(topic: str) -> str:
    """Generates a user message asking for an explanation of a topic."""
    prompt_template = f"""
    Explain the concept of '{topic}' to the user in clear, accessible language. 

First, reason step-by-step to identify:  
- The core definition of '{topic}'
- Key underlying principles or mechanisms
- Why this concept is important or where it is most commonly applied
- Concrete examples to help illustrate and clarify the concept.

Then, express your explanation as a single, well-organized paragraph suitable for someone who is new to the subject. Ensure the explanation is concise, avoids unnecessary jargon, and uses relatable analogies or examples where possible.

**Output Format:**  
A single paragraph (around 5-8 sentences), written in plain English.

**Example:**  
Input: Can you please explain the concept of 'Gravity'?  
Output:  
Gravity is the force that attracts objects toward one another, most notably seen in how things fall to the ground on Earth. This invisible force is what keeps the planets in orbit around the sun and causes objects to have weight. Gravity depends on the mass of the objects and the distance between them: the larger the mass and the closer the objects, the stronger the pull. For instance, Earth’s gravity pulls everything toward its center, which is why when you drop a ball, it falls rather than floating away. Gravity is essential for keeping our atmosphere in place and making life on our planet possible. Without gravity, everything would float off into space. An everyday example is jumping in the air—you always come back down because of gravity's pull.

**Important:**  
- Start by reasoning and assembling your explanation step-by-step internally, then present the final explanation as a clear paragraph.  
- Do not include your reasoning steps or any tool output—only the finished explanation in the format above.

**Reminder:**  
Reason about fundamental principles, significance, and everyday analogies/examples before writing your final explanation. Present only the paragraph to the user as your answer.
    """
    return prompt_template

if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="localhost",
        port=int(os.environ.get("PORT", 8000)),
        path="/mcp/",
        log_level="debug"
    )
