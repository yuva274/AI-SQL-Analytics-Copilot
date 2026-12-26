import sqlite3
from pathlib import Path
import sqlglot
from sqlglot import exp

PROJECT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_DIR / "data" / "olist.db"

MAX_ROWS = 100

def validate_sql(query):

    if not query or not query.strip():
        raise ValueError("SQL query cannot be empty.")

    # Parse SQL using SQLite dialect
    try:
        statements = sqlglot.parse(query, read="sqlite")
    except Exception as error:
        raise ValueError(f"Invalid SQL syntax: {error}")

    # Reject multiple SQL statements
    if len(statements) != 1 or statements[0] is None:
        raise ValueError("Only one SQL statement is allowed.")

    parsed_query = statements[0]

    # Allow SELECT and WITH (CTE) queries
    if not isinstance(parsed_query, (exp.Select, exp.With)):
        raise ValueError("Only SELECT queries are allowed.")

    # Reject data modification or schema modification
    forbidden_types = (
        exp.Insert,
        exp.Update,
        exp.Delete,
        exp.Drop,
        exp.Alter,
        exp.Create,
        exp.Command,
    )

    for node in parsed_query.walk():
        if isinstance(node, forbidden_types):
            raise ValueError("Dangerous SQL operation detected.")

    # Add a maximum row limit if missing
    if parsed_query.args.get("limit") is None:
        parsed_query = parsed_query.limit(MAX_ROWS)

    return parsed_query.sql(dialect="sqlite")


def execute_sql(query):

    # Validate query before execution
    safe_query = validate_sql(query)

    # Open database in read-only mode
    connection = sqlite3.connect(
        f"file:{DB_PATH.as_posix()}?mode=ro",
        uri=True,
        timeout=10
    )

    try:
        cursor = connection.cursor()

        # Execute validated SQL
        cursor.execute(safe_query)

        rows = cursor.fetchmany(MAX_ROWS)

        columns = [
            description[0]
            for description in cursor.description
        ]

        return columns, rows

    finally:
        connection.close()
