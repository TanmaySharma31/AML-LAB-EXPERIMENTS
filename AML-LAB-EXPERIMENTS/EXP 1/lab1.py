from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "HousePricePrediction.xlsx"
TARGET = "SalePrice"


def main():
    df = pd.read_excel(DATA_FILE)

    if "Id" in df.columns:
        df = df.drop(columns=["Id"])

    df = df.fillna(df.median(numeric_only=True))
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].fillna(df[col].mode()[0])

    df = pd.get_dummies(df, drop_first=True)

    X = df.drop(columns=[TARGET])
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(n_estimators=300, random_state=42)
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    print("House Price Prediction")
    print("======================")
    print(f"MAE : {mean_absolute_error(y_test, predictions):.2f}")
    print(f"RMSE: {mean_squared_error(y_test, predictions, squared=False):.2f}")
    print(f"R2  : {r2_score(y_test, predictions):.4f}")

    plt.figure(figsize=(8, 6))
    plt.scatter(y_test, predictions, alpha=0.7)
    low = min(y_test.min(), predictions.min())
    high = max(y_test.max(), predictions.max())
    plt.plot([low, high], [low, high], "r--")
    plt.xlabel("Actual Sale Price")
    plt.ylabel("Predicted Sale Price")
    plt.title("Actual vs Predicted House Prices")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()