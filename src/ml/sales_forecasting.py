import sqlite3
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent.parent

DB_PATH = PROJECT_DIR / "data" / "olist.db"
MODEL_PATH = PROJECT_DIR / "models" / "sales_forecasting_model.pkl"

EXCLUDE_LAST_DAYS = 14
FORECAST_DAYS = 7


# ==========================================
# 1. LOAD HISTORICAL SALES DATA
# ==========================================

def load_sales_data():

    print("\nLoading historical sales data...")

    connection = sqlite3.connect(
        f"file:{DB_PATH.as_posix()}?mode=ro",
        uri=True
    )

    query = """
    SELECT
        DATE(o.order_purchase_timestamp) AS sale_date,
        SUM(oi.price) AS daily_sales

    FROM olist_orders_dataset o

    JOIN olist_order_items_dataset oi
        ON o.order_id = oi.order_id

    WHERE o.order_status != 'canceled'

    GROUP BY DATE(o.order_purchase_timestamp)

    ORDER BY sale_date
    """

    try:
        df = pd.read_sql_query(query, connection)

    finally:
        connection.close()

    df["sale_date"] = pd.to_datetime(df["sale_date"])

    # Include dates without sales as zero
    df = (
        df.set_index("sale_date")
        .asfreq("D", fill_value=0)
        .rename_axis("sale_date")
        .reset_index()
    )

    df["daily_sales"] = df["daily_sales"].astype(float)

    print("Total daily records:", len(df))

    return df


# ==========================================
# 2. REMOVE INCOMPLETE FINAL PERIOD
# ==========================================

def filter_reliable_data(df):

    df = df.copy()

    original_end_date = df["sale_date"].max()

    reliable_end_date = (
        original_end_date
        - pd.Timedelta(days=EXCLUDE_LAST_DAYS)
    )

    df = df[
        df["sale_date"] <= reliable_end_date
    ].copy()

    print("\n===== DATA FILTERING =====")

    print("Original latest date:", original_end_date.date())

    print("Reliable latest date:", df["sale_date"].max().date())

    print("Records retained:", len(df))

    return df.reset_index(drop=True)


# ==========================================
# 3. FEATURE ENGINEERING
# ==========================================

def prepare_features(df):

    df = df.copy()

    # Calendar features
    df["day"] = df["sale_date"].dt.day

    df["month"] = df["sale_date"].dt.month

    df["year"] = df["sale_date"].dt.year

    df["day_of_week"] = df["sale_date"].dt.day_of_week

    df["week_of_year"] = (
        df["sale_date"].dt.isocalendar().week.astype(int)
    )

    # Historical sales features
    df["lag_1"] = df["daily_sales"].shift(1)

    df["lag_7"] = df["daily_sales"].shift(7)

    df["lag_14"] = df["daily_sales"].shift(14)

    df["rolling_mean_7"] = (
        df["daily_sales"]
        .shift(1)
        .rolling(window=7)
        .mean()
    )

    df["rolling_mean_14"] = (
        df["daily_sales"]
        .shift(1)
        .rolling(window=14)
        .mean()
    )

    df = df.dropna().reset_index(drop=True)

    return df


# ==========================================
# 4. TRAIN AND EVALUATE MODEL
# ==========================================

def train_sales_model():

    historical_df = load_sales_data()

    historical_df = filter_reliable_data(historical_df)

    print("\nPreparing ML features...")

    df = prepare_features(historical_df)

    features = [
        "day",
        "month",
        "year",
        "day_of_week",
        "week_of_year",
        "lag_1",
        "lag_7",
        "lag_14",
        "rolling_mean_7",
        "rolling_mean_14"
    ]

    X = df[features]

    y = df["daily_sales"]

    # Chronological train-test split
    split_index = int(len(df) * 0.8)

    X_train = X.iloc[:split_index]

    X_test = X.iloc[split_index:]

    y_train = y.iloc[:split_index]

    y_test = y.iloc[split_index:]

    print("\n===== DATA SPLIT =====")

    print("Training records:", len(X_train))

    print("Testing records:", len(X_test))

    # Train Random Forest
    print("\nTraining Random Forest model...")

    model = RandomForestRegressor(
        n_estimators=200,
        max_depth=10,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X_train, y_train)

    # Random Forest predictions
    predictions = model.predict(X_test)

    # Previous-week baseline
    baseline_predictions = X_test["lag_7"]

    # Evaluation function
    def evaluate_model(actual, predicted):

        mae = mean_absolute_error(actual, predicted)

        rmse = np.sqrt(
            mean_squared_error(actual, predicted)
        )

        r2 = r2_score(actual, predicted)

        return mae, rmse, r2

    rf_mae, rf_rmse, rf_r2 = evaluate_model(
        y_test, predictions
    )

    base_mae, base_rmse, base_r2 = evaluate_model(
        y_test, baseline_predictions
    )

    # Display comparison
    print("\n========== MODEL COMPARISON ==========")

    print("\nRANDOM FOREST")

    print(f"MAE: {rf_mae:.2f}")

    print(f"RMSE: {rf_rmse:.2f}")

    print(f"R2 Score: {rf_r2:.4f}")

    print("\nPREVIOUS WEEK BASELINE")

    print(f"MAE: {base_mae:.2f}")

    print(f"RMSE: {base_rmse:.2f}")

    print(f"R2 Score: {base_r2:.4f}")

    if rf_mae < base_mae:
        print("\nRandom Forest has lower MAE than the baseline.")
    else:
        print("\nBaseline has lower MAE than Random Forest.")

    print("\n======================================")

    # Save model trained on the full reliable dataset
    print("\nTraining final model on all reliable records...")

    final_model = RandomForestRegressor(
        n_estimators=200,
        max_depth=10,
        min_samples_split=5,
        min_samples_leaf=2,
        random_state=42,
        n_jobs=-1
    )

    final_model.fit(X, y)

    MODEL_PATH.parent.mkdir(
        parents=True,
        exist_ok=True
    )

    joblib.dump(final_model, MODEL_PATH)

    print("\nFinal model saved successfully!")

    print("Model location:", MODEL_PATH)

    return final_model, historical_df, features


# ==========================================
# 5. FORECAST NEXT 7 DAYS
# ==========================================

def forecast_next_7_days(
    model,
    historical_df,
    features
):

    print("\nGenerating future sales predictions...")

    history = (
        historical_df.copy()
        .sort_values("sale_date")
    )

    sales_history = (
        history["daily_sales"]
        .astype(float)
        .tolist()
    )

    last_date = history["sale_date"].max()

    forecasts = []

    for day_number in range(1, FORECAST_DAYS + 1):

        forecast_date = (
            last_date
            + pd.Timedelta(days=day_number)
        )

        input_data = pd.DataFrame([{

            "day": forecast_date.day,

            "month": forecast_date.month,

            "year": forecast_date.year,

            "day_of_week": forecast_date.day_of_week,

            "week_of_year": int(
                forecast_date.isocalendar().week
            ),

            "lag_1": sales_history[-1],

            "lag_7": sales_history[-7],

            "lag_14": sales_history[-14],

            "rolling_mean_7": np.mean(
                sales_history[-7:]
            ),

            "rolling_mean_14": np.mean(
                sales_history[-14:]
            )

        }])

        prediction = float(
            model.predict(input_data[features])[0]
        )

        prediction = max(0, prediction)

        forecasts.append({

            "date": forecast_date.strftime("%Y-%m-%d"),

            "predicted_sales": round(prediction, 2)

        })

        # Append prediction for recursive forecasting
        sales_history.append(prediction)

    forecast_df = pd.DataFrame(forecasts)

    return forecast_df


# ==========================================
# 6. MAIN EXECUTION
# ==========================================

if __name__ == "__main__":

    print("\n======================================")

    print("      AI SALES FORECASTING SYSTEM")

    print("======================================")

    # Train model
    model, historical_df, features = train_sales_model()

    # Forecast next 7 days
    forecast_df = forecast_next_7_days(
        model,
        historical_df,
        features
    )

    print("\n========== NEXT 7 DAYS FORECAST ==========")

    print(
        forecast_df.to_string(index=False)
    )

    print("\n======================================")

    print("SALES FORECASTING COMPLETED SUCCESSFULLY")

    print("======================================")
