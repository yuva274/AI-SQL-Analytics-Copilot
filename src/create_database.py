import pandas as pd
import sqlite3
from pathlib import Path

# Project paths
PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data" / "raw"
DB_PATH = PROJECT_DIR / "data" / "olist.db"

# Create database connection
connection = sqlite3.connect(DB_PATH)

# Read all CSV files and create database tables
csv_files = list(DATA_DIR.glob("*.csv"))

if not csv_files:
    print("No CSV files found. Check the data/raw folder.")
else:
    print(f"Found {len(csv_files)} CSV files.")

    for file in csv_files:
        table_name = file.stem

        print(f"\nLoading: {file.name}")

        df = pd.read_csv(file)

        df.to_sql(
            table_name,
            connection,
            if_exists="replace",
            index=False
        )

        print(f"Table created: {table_name}")
        print(f"Rows: {len(df)}")

# Close connection
connection.close()

print("\nDatabase created successfully!")
print(f"Database location: {DB_PATH}")
