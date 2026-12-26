from pathlib import Path
import sys

PROJECT_DIR = Path(__file__).resolve().parent.parent.parent
sys.path.insert(0, str(PROJECT_DIR / "src"))

from sql_executor import execute_sql
from analytics.business_insights import generate_business_insights

query = """
SELECT
    p.product_category_name AS product_category,
    ROUND(SUM(oi.price), 2) AS total_sales
FROM olist_order_items_dataset oi
JOIN olist_products_dataset p
    ON oi.product_id = p.product_id
GROUP BY p.product_category_name
ORDER BY total_sales DESC
LIMIT 5
"""

print("\nExecuting SQL query...")

columns, rows = execute_sql(query)

print("\nGenerating business insights...")

insights = generate_business_insights(columns, rows)

print("\n===== LIVE BUSINESS INSIGHTS =====")

for key, value in insights.items():
    print(f"{key}: {value}")

print("\n===== LIVE ANALYTICS COMPLETED =====")
