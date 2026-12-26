from pathlib import Path
import sys

PROJECT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_DIR / "src"))

from agent.sql_agent import sql_agent


question = "Show the top 5 product categories by total sales."

initial_state = {
    "question": question,
    "schema": "",
    "sql_query": "",
    "query_results": "",
    "error": "",
    "attempts": 0
}

print("\n========== AI SQL COPILOT ==========")

print("\nUSER QUESTION:")
print(question)

# Run the complete LangGraph workflow
result = sql_agent.invoke(initial_state)

print("\n========== FINAL RESULT ==========")

print("\nGENERATED SQL:")
print(result["sql_query"])

print("\nQUERY RESULTS:")
print(result["query_results"])

print("\nTOTAL ATTEMPTS:")
print(result["attempts"])

if result["error"]:
    print("\nFINAL ERROR:")
    print(result["error"])
    print("\nSQL execution failed.")
else:
    print("\nSQL execution successful!")

print("\n===================================")
