import pandas as pd


def generate_business_insights(columns, rows):

    """
    Convert SQL query results into business insights.
    """

    if not rows:
        return {
            "message": "No data available to generate insights."
        }

    # Convert SQL results into a Pandas DataFrame
    df = pd.DataFrame(rows, columns=columns)

    insights = {}

    insights["total_records"] = len(df)

    # Identify numeric columns
    numeric_columns = df.select_dtypes(
        include=["number"]
    ).columns.tolist()

    if not numeric_columns:
        insights["message"] = (
            "No numeric columns available for analysis."
        )
        return insights

    # Analyze each numeric column
    for column in numeric_columns:

        insights[f"{column}_total"] = round(
            df[column].sum(), 2
        )

        insights[f"{column}_average"] = round(
            df[column].mean(), 2
        )

        insights[f"{column}_maximum"] = round(
            df[column].max(), 2
        )

        insights[f"{column}_minimum"] = round(
            df[column].min(), 2
        )

    # Identify highest and lowest category
    text_columns = df.select_dtypes(
        include=["object", "string"]
    ).columns.tolist()

    if text_columns and numeric_columns:

        category_column = text_columns[0]
        value_column = numeric_columns[0]

        highest_row = df.loc[
            df[value_column].idxmax()
        ]

        lowest_row = df.loc[
            df[value_column].idxmin()
        ]

        insights["highest_performing_category"] = (
            str(highest_row[category_column])
        )

        insights["highest_category_value"] = round(
            float(highest_row[value_column]), 2
        )

        insights["lowest_performing_category"] = (
            str(lowest_row[category_column])
        )

        insights["lowest_category_value"] = round(
            float(lowest_row[value_column]), 2
        )

    return insights


if __name__ == "__main__":

    # Sample SQL query result
    columns = [
        "product_category",
        "total_sales"
    ]

    rows = [
        ("beleza_saude", 1258681.34),
        ("relogios_presentes", 1205005.68),
        ("cama_mesa_banho", 1036988.68),
        ("esporte_lazer", 988048.97),
        ("informatica_acessorios", 911954.32)
    ]

    result = generate_business_insights(
        columns,
        rows
    )

    print("\n===== BUSINESS INSIGHTS =====")

    for key, value in result.items():

        print(f"{key}: {value}")

    print("\n===== ANALYSIS COMPLETED =====")
