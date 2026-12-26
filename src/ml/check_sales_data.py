from pathlib import Path
import sys

PROJECT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(PROJECT_DIR / "src"))

from ml.sales_forecasting import load_sales_data

# Load historical sales
df = load_sales_data()

# Display latest 14 days
print("\n===== LATEST 14 DAYS OF HISTORICAL SALES =====")
print(df.tail(14).to_string(index=False))

# Count zero-sales and positive-sales days
print("\nTotal days:", len(df))

print(
    "Days with zero sales:",
    (df["daily_sales"] == 0).sum()
)

print(
    "Days with sales:",
    (df["daily_sales"] > 0).sum()
)

# Display date range
print("\nEarliest date:", df["sale_date"].min())
print("Latest date:", df["sale_date"].max())
