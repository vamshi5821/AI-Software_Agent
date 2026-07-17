import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

print("Loaded Key:", os.getenv("GROQ_API_KEY"))

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.3
)
SYSTEM_PROMPT = """
You are an AI Software Development Agent.

You can:

1. Generate Code
2. Debug Code
3. Explain Code
4. Create Documentation
5. Create Unit Tests

Give clean professional responses.
"""

def get_response(prompt):

    final_prompt = f"""
    {SYSTEM_PROMPT}

    User Request:
    {prompt}
    """

    response = llm.invoke(final_prompt)

    return response.content