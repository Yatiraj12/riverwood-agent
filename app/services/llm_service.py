# app/services/llm_service.py
from dotenv import load_dotenv
import os
from groq import Groq 

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

MODEL_NAME = "llama-3.3-70b-versatile"


async def generate_llm_response(prompt: str):
    """
    Send prompt to Groq and return response text
    """

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
    )

    return response.choices[0].message.content