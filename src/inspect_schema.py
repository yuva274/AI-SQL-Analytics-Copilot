import sqlite3
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = PROJECT_DIR / "data" / "olist.db"
OUTPUT_PATH = PROJECT_DIR / "data" / "database_schema.txt"

connection = sqlite3.connect(DB_PATH)
cursor = connection.cursor()

cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
""")

tables = cursor.fetchall()

with open(OUTPUT_PATH, "w", encoding="utf-8") as output:

    for table in tables:
        table_name = table[0]

        output.write("\n" + "=" * 50 + "\n")
        output.write(f"TABLE: {table_name}\n")
        output.write("=" * 50 + "\n")

        cursor.execute(f'PRAGMA table_info("{table_name}")')

        for column in cursor.fetchall():
            output.write(
                f"Column: {column[1]} | Type: {column[2]}\n"
            )

connection.close()

print("Schema exported successfully!")
print("Saved at:", OUTPUT_PATH)