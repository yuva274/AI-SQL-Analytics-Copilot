
from pathlib import Path
import sys

# Project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Add src folder to Python path
sys.path.insert(0, str(PROJECT_DIR / "src"))

from agent.sql_agent import sql_agent

# Read database schema
SCHEMA_PATH = PROJECT_DIR / "data" / "database_schema.txt"

with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
    database_schema = file.read()

# User question
question = "Show the top 5 product categories using the column product_name."
# Initial agent state
initial_state = {
    "question": question,
    "schema": database_schema,
    "sql_query": "",
    "query_results": "",
    "error": "",
    "attempts": 0
}

# Force an invalid SQL query for testing
initial_state["sql_query"] = """
SELECT product_name
FROM olist_products_dataset
"""

initial_state["error"] = "Initial test error"
initial_state["attempts"] = 1

# Start directly from the correction node
result = sql_agent.invoke(
    initial_state,
    config={"configurable": {"thread_id": "test-1"}},
    # Start the graph from its correction node using an input state
)
# Display results
print("\n========== SQL COPILOT RESULT ==========")

print("\nUSER QUESTION:")
print(result["question"])

print("\nGENERATED SQL:")
print(result["sql_query"])

print("\nQUERY RESULTS:")
print(result["query_results"])

if result["error"]:
    print("\nFINAL ERROR:")
    print(result["error"])

print("\nTOTAL ATTEMPTS:")
print(result["attempts"])

if result["error"]:
    print("\nSQL execution failed after maximum attempts.")
else:
    print("\nSQL execution successful!")
