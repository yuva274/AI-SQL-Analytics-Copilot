import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq

PROJECT_DIR = Path(__file__).resolve().parent.parent

load_dotenv(PROJECT_DIR / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=api_key
)

response = llm.invoke(
    "What is SQL? Explain in two simple sentences."
)

print("\nGROQ RESPONSE:")
print(response.content)

