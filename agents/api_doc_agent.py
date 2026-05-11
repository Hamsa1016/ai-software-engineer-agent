from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def api_doc_agent(code):

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": f"""
Generate professional API documentation.

Backend Code:
{code}

Generate:
1. API endpoints
2. Request methods
3. Parameters
4. Response examples
5. Error responses

Format in markdown.
"""
            }
        ]
    )

    return response.choices[0].message.content