from pathlib import Path
import sys

PROJECT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(PROJECT_DIR / "src"))

from rag.schema_rag import (
    create_vector_database,
    retrieve_relevant_schema
)

print("\n===== RAG TEST STARTED =====")

# Step 1: Create the FAISS vector database
create_vector_database()

# Step 2: Ask a sample question
question = "Show total sales by product category."

print("\nUSER QUESTION:")
print(question)

# Step 3: Retrieve relevant database tables
relevant_schema = retrieve_relevant_schema(question)

print("\nRETRIEVED DATABASE SCHEMA:")
print(relevant_schema)

print("\n===== RAG TEST COMPLETED =====")
