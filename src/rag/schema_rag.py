import sqlite3
from pathlib import Path

from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent.parent

DB_PATH = PROJECT_DIR / "data" / "olist.db"
VECTOR_DB_PATH = PROJECT_DIR / "models" / "schema_faiss"


# Initialize embedding model
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# Step 1: Read database schema
def get_schema_documents():

    connection = sqlite3.connect(
        f"file:{DB_PATH.as_posix()}?mode=ro",
        uri=True
    )

    documents = []

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT name
            FROM sqlite_master
            WHERE type = 'table'
            AND name NOT LIKE 'sqlite_%'
        """)

        tables = cursor.fetchall()

        for (table_name,) in tables:

            cursor.execute(
                f'PRAGMA table_info("{table_name}")'
            )

            columns = cursor.fetchall()

            column_details = []

            for column in columns:
                column_name = column[1]
                data_type = column[2]

                column_details.append(
                    f"{column_name} ({data_type})"
                )

            schema_text = f"""
            Table: {table_name}

            Columns:
            {", ".join(column_details)}
            """

            documents.append(
                Document(
                    page_content=schema_text,
                    metadata={"table_name": table_name}
                )
            )

    finally:
        connection.close()

    return documents


# Step 2: Create FAISS vector database
def create_vector_database():

    print("\nReading database schema...")

    documents = get_schema_documents()

    print(f"Found {len(documents)} tables.")

    print("\nCreating embeddings...")

    vector_store = FAISS.from_documents(
        documents,
        embeddings
    )

    VECTOR_DB_PATH.mkdir(
        parents=True,
        exist_ok=True
    )

    vector_store.save_local(
        str(VECTOR_DB_PATH)
    )

    print("\nFAISS vector database created successfully!")

    return vector_store


# Step 3: Retrieve relevant schema
def retrieve_relevant_schema(question, k=4):

    if not (VECTOR_DB_PATH / "index.faiss").exists():
        raise FileNotFoundError(
            "FAISS index not found. Create the vector database first."
        )

    vector_store = FAISS.load_local(
        str(VECTOR_DB_PATH),
        embeddings,
        allow_dangerous_deserialization=True
    )

    results = vector_store.similarity_search(
        question,
        k=k
    )

    retrieved_schema = "\n".join(
        document.page_content
        for document in results
    )

    return retrieved_schema
