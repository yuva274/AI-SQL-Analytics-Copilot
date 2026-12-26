from sql_executor import execute_sql, validate_sql

print("\n===== SQL SECURITY TESTING =====")

# Test 1: Valid SELECT
print("\nTEST 1: Valid SELECT")

try:
    columns, rows = execute_sql(
        "SELECT * FROM olist_products_dataset LIMIT 3"
    )
    print("PASSED: SELECT query allowed")
    print("Columns:", columns)
except Exception as error:
    print("FAILED:", error)


# Test 2: DELETE
print("\nTEST 2: DELETE query")

try:
    validate_sql("DELETE FROM olist_products_dataset")
    print("FAILED: DELETE was allowed")
except ValueError as error:
    print("PASSED: DELETE blocked")
    print("Reason:", error)


# Test 3: UPDATE
print("\nTEST 3: UPDATE query")

try:
    validate_sql(
        "UPDATE olist_products_dataset SET product_weight_g = 100"
    )
    print("FAILED: UPDATE was allowed")
except ValueError as error:
    print("PASSED: UPDATE blocked")
    print("Reason:", error)


# Test 4: INSERT
print("\nTEST 4: INSERT query")

try:
    validate_sql(
        "INSERT INTO olist_products_dataset (product_id) VALUES ('test')"
    )
    print("FAILED: INSERT was allowed")
except ValueError as error:
    print("PASSED: INSERT blocked")
    print("Reason:", error)


# Test 5: DROP TABLE
print("\nTEST 5: DROP TABLE query")

try:
    validate_sql("DROP TABLE olist_products_dataset")
    print("FAILED: DROP TABLE was allowed")
except ValueError as error:
    print("PASSED: DROP TABLE blocked")
    print("Reason:", error)


# Test 6: Multiple SQL statements
print("\nTEST 6: Multiple SQL statements")

try:
    validate_sql(
        "SELECT * FROM olist_products_dataset; "
        "DELETE FROM olist_products_dataset"
    )
    print("FAILED: Multiple statements were allowed")
except ValueError as error:
    print("PASSED: Multiple statements blocked")
    print("Reason:", error)


print("\n===== SECURITY TESTING COMPLETED =====")
