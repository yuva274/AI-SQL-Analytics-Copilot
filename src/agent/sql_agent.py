from typing import TypedDict

from langgraph.graph import StateGraph, START, END

from sql_generator import generate_sql, correct_sql
from sql_executor import execute_sql
from rag.schema_rag import retrieve_relevant_schema

class SQLAgentState(TypedDict):
    question: str
    schema: str
    sql_query: str
    query_results: str
    error: str
    attempts: int

# STEP 1: Retrieve relevant schema using RAG
def retrieve_schema_node(state: SQLAgentState):

    print("\nRetrieving relevant database schema using RAG...")

    relevant_schema = retrieve_relevant_schema(
        state["question"],
        k=4
    )

    print("\nRelevant schema retrieved successfully!")

    return {
        "schema": relevant_schema
    }

# STEP 2: Generate SQL
def generate_sql_node(state: SQLAgentState):

    print("\nGenerating SQL using LLM...")

    sql_query = generate_sql(
        state["question"],
        state["schema"]
    )

    return {
        "sql_query": sql_query,
        "error": "",
        "attempts": state["attempts"] + 1
    }

# STEP 3: Execute SQL
def execute_sql_node(state: SQLAgentState):

    print("\nExecuting SQL...")

    try:
        columns, rows = execute_sql(state["sql_query"])

        results = f"Columns: {columns}\nRows:\n"

        for row in rows:
            results += str(row) + "\n"

        return {
            "query_results": results,
            "error": ""
        }

    except Exception as error:

        return {
            "error": str(error),
            "query_results": ""
        }

# STEP 4: Correct failed SQL
def correct_sql_node(state: SQLAgentState):

    print("\nSQL execution failed!")
    print("Error:", state["error"])
    print("\nCorrecting SQL using LLM...")

    corrected_query = correct_sql(
        state["question"],
        state["schema"],
        state["sql_query"],
        state["error"]
    )

    return {
        "sql_query": corrected_query,
        "error": "",
        "attempts": state["attempts"] + 1
    }

# STEP 5: Decide whether to retry
def should_continue(state: SQLAgentState):

    if state["error"] and state["attempts"] < 3:
        return "correct"

    return "end"

# STEP 6: Build LangGraph workflow
workflow = StateGraph(SQLAgentState)

workflow.add_node("retrieve_schema", retrieve_schema_node)
workflow.add_node("generate", generate_sql_node)
workflow.add_node("execute", execute_sql_node)
workflow.add_node("correct", correct_sql_node)

workflow.add_edge(START, "retrieve_schema")
workflow.add_edge("retrieve_schema", "generate")
workflow.add_edge("generate", "execute")

workflow.add_conditional_edges(
    "execute",
    should_continue,
    {
        "correct": "correct",
        "end": END
    }
)

workflow.add_edge("correct", "execute")

sql_agent = workflow.compile()