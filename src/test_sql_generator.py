from pathlib import Path
from sql_generator import generate_sql

PROJECT_DIR = Path(__file__).resolve().parent.parent

# Read database schema
SCHEMA_PATH = PROJECT_DIR / "data" / "database_schema.txt"

with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
    database_schema = file.read()

# Ask a question
user_question = "Show the top 5 product categories by total sales."

# Generate SQL
sql_query = generate_sql(user_question, database_schema)

print("\nUSER QUESTION:")
print(user_question)

print("\nGENERATED SQL QUERY:")
print(sql_query)