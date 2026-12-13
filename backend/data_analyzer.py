
import pandas as pd


def analyze_data(df):

    if df.empty:
        return {
            "status": "empty",
            "message": "No records found for analysis."
        }

    analysis = {
        "status": "success",
        "total_rows": len(df),
        "total_columns": len(df.columns),
        "columns": list(df.columns),
        "missing_values": df.isnull().sum().to_dict()
    }

    # Numeric column analysis
    numeric_columns = df.select_dtypes(
        include="number"
    ).columns

    numeric_analysis = {}

    for column in numeric_columns:

        numeric_analysis[column] = {
            "sum": round(float(df[column].sum()), 2),
            "mean": round(float(df[column].mean()), 2),
            "minimum": round(float(df[column].min()), 2),
            "maximum": round(float(df[column].max()), 2)
        }

    analysis["numeric_analysis"] = numeric_analysis

    # Identify highest and lowest values
    for column in numeric_columns:

        analysis[f"{column}_highest_row"] = (
            df.loc[df[column].idxmax()].to_dict()
        )

        analysis[f"{column}_lowest_row"] = (
            df.loc[df[column].idxmin()].to_dict()
        )

    return analysis


if __name__ == "__main__":

    # Test using sample results
    sample_data = pd.DataFrame({
        "category": [
            "Health", "Electronics", "Furniture",
            "Fashion", "Sports"
        ],
        "revenue": [
            50000, 75000, 30000, 45000, 25000
        ]
    })

    result = analyze_data(sample_data)

    print("\nDATA ANALYSIS RESULTS:")
    print(result)
