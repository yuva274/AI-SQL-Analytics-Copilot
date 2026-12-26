from pathlib import Path
import sys

PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR / "src"))

from sql_generator import correct_sql
from sql_executor import execute_sql

# Read database schema
SCHEMA_PATH = PROJECT_DIR / "data" / "database_schema.txt"

with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
    database_schema = file.read()

# Original question
question = "Show the top 5 product categories by total sales."

# Deliberately incorrect SQL
failed_sql = """
SELECT product_name
FROM olist_products_dataset
LIMIT 5;
"""

print("\nINITIAL SQL:")
print(failed_sql)

# Execute incorrect SQL
try:
    columns, rows = execute_sql(failed_sql)

except Exception as error:

    error_message = str(error)

    print("\nSQL ERROR:")
    print(error_message)

    # Ask LLM to correct SQL
    corrected_query = correct_sql(
        question,
        database_schema,
        failed_sql,
        error_message
    )

    print("\nCORRECTED SQL:")
    print(corrected_query)

    # Execute corrected SQL
    try:
        columns, rows = execute_sql(corrected_query)

        print("\nCORRECTION SUCCESSFUL!")
        print("COLUMNS:", columns)

        for row in rows:
            print(row)

    except Exception as correction_error:
        print("\nCORRECTION FAILED:")
        print(correction_error)
