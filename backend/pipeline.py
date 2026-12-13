
from backend.sql_generator import generate_sql
from backend.sql_executor import execute_sql
from backend.data_analyzer import analyze_data
from backend.visualization import generate_visualization


def ask_my_data(question):

    print("\n" + "=" * 60)
    print("ASKMYDATA - AI DATA ANALYST")
    print("=" * 60)

    # STEP 1: Generate SQL
    print("\n[1] Generating SQL...")

    sql_query = generate_sql(question)

    print("\nGENERATED SQL:")
    print(sql_query)

    # STEP 2: Execute SQL
    print("\n[2] Executing SQL...")

    df = execute_sql(sql_query)

    print("\nQUERY RESULTS:")
    print(df.to_string(index=False))

    # STEP 3: Analyze data
    print("\n[3] Analyzing data...")

    analysis = analyze_data(df)

    print("\nDATA ANALYSIS:")
    print(analysis)

    # STEP 4: Generate visualization
    print("\n[4] Generating visualization...")

    chart = generate_visualization(df)

    if chart is not None:

        chart.show()

        print("\nVisualization generated successfully!")

    else:
        print("\nNo suitable visualization found.")

    print("\n" + "=" * 60)
    print("ASKMYDATA EXECUTION COMPLETED")
    print("=" * 60)

    return {
        "question": question,
        "sql": sql_query,
        "results": df,
        "analysis": analysis,
        "chart": chart
    }


if __name__ == "__main__":

    user_question = input(
        "\nAsk your data question: "
    )

    result = ask_my_data(user_question)
