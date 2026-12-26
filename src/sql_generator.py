
import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Load API key
load_dotenv(PROJECT_DIR / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Groq API key not found. Check your .env file.")

# Initialize Groq LLM
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0,
    api_key=api_key
)


# Function 1: Generate SQL
def generate_sql(user_question, database_schema):

    prompt = f"""
    You are an expert SQLite developer.

    Convert the user's question into a valid SQLite SQL query.

    DATABASE SCHEMA:
    {database_schema}

    USER QUESTION:
    {user_question}

    RULES:
    1. Generate only SQLite-compatible SQL.
    2. Use only tables and columns from the schema.
    3. Generate only SELECT queries.
    4. Never generate INSERT, UPDATE, DELETE, DROP or ALTER.
    5. Do not include explanations or markdown.
    6. Return only the SQL query.

    SQL QUERY:
    """

    response = llm.invoke(prompt)

    return response.content.strip()


# Function 2: Correct failed SQL
def correct_sql(
    user_question,
    database_schema,
    failed_sql,
    error_message
):

    prompt = f"""
    You are an expert SQLite developer.

    The previous SQL query failed during execution.

    USER QUESTION:
    {user_question}

    DATABASE SCHEMA:
    {database_schema}

    FAILED SQL:
    {failed_sql}

    ERROR MESSAGE:
    {error_message}

    Your task is to identify the error and generate a corrected SQL query.

    RULES:
    1. Generate valid SQLite SQL only.
    2. Generate SELECT queries only.
    3. Use only existing tables and columns.
    4. Never generate INSERT, UPDATE, DELETE, DROP or ALTER.
    5. Preserve the original user's intention.
    6. Do not include explanations or markdown.
    7. Return only the corrected SQL query.

    CORRECTED SQL:
    """

    response = llm.invoke(prompt)

    return response.content.strip()
