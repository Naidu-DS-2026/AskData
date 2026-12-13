
import re
import pandas as pd

from sqlalchemy import text
from backend.database import engine


def validate_sql(sql):

    sql = sql.strip()

    # Remove trailing semicolon
    sql = sql.rstrip(";").strip()

    # Allow only SELECT or WITH queries
    if not re.match(r"^(SELECT|WITH)\b", sql, re.IGNORECASE):
        raise ValueError("Only SELECT queries are allowed.")

    # Block multiple SQL statements
    if ";" in sql:
        raise ValueError("Multiple SQL statements are not allowed.")

    # Block dangerous SQL keywords
    forbidden_keywords = [
        "INSERT", "UPDATE", "DELETE", "DROP",
        "ALTER", "CREATE", "TRUNCATE", "GRANT",
        "REVOKE", "COPY", "CALL", "DO"
    ]

    pattern = r"\b(" + "|".join(forbidden_keywords) + r")\b"

    if re.search(pattern, sql, re.IGNORECASE):
        raise ValueError("Unsafe SQL operation detected.")

    return sql


def execute_sql(sql):

    try:

        safe_sql = validate_sql(sql)

        with engine.connect() as connection:

            result = connection.execute(text(safe_sql))

            columns = result.keys()
            rows = result.fetchall()

            df = pd.DataFrame(rows, columns=columns)

        return df

    except Exception as e:

        raise RuntimeError(f"SQL execution failed: {e}") from e


if __name__ == "__main__":

    test_query = """
    SELECT
        product_category_name,
        COUNT(*) AS total_products
    FROM products
    GROUP BY product_category_name
    ORDER BY total_products DESC
    LIMIT 10
    """

    result = execute_sql(test_query)

    print("\nQUERY RESULTS:")
    print(result)

    print("\nSQL EXECUTION SUCCESSFUL!")
