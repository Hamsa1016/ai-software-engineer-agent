from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def explain_agent(code):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": f"""
Explain this code clearly.

Code:
{code}

Explain:
1. What this code does
2. Main functionality
3. Technologies used
4. Possible improvements
"""
            }
        ]
    )

    return response.choices[0].message.content