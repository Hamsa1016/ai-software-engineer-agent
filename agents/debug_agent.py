from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def debug_agent(code):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": f"""
Debug and optimize this code:

{code}

Find:
- bugs
- performance issues
- improvements
"""
            }
        ]
    )

    return response.choices[0].message.content