
from sqlalchemy import text
from backend.database import engine


def get_database_schema():

    schema_query = """
    SELECT
        table_name,
        column_name,
        data_type
    FROM information_schema.columns
    WHERE table_schema = 'public'
    ORDER BY table_name, ordinal_position;
    """

    with engine.connect() as connection:

        result = connection.execute(text(schema_query))

        rows = result.fetchall()

    schema = {}

    for table_name, column_name, data_type in rows:

        if table_name not in schema:
            schema[table_name] = []

        schema[table_name].append({
            "column": column_name,
            "type": data_type
        })

    return schema


if __name__ == "__main__":

    database_schema = get_database_schema()

    for table, columns in database_schema.items():

        print(f"\nTABLE: {table}")

        for column in columns:
            print(
                f"  {column['column']} "
                f"({column['type']})"
            )
