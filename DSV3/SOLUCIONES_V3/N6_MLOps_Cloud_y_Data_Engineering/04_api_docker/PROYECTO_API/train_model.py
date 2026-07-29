from pathlib import Path
import joblib
import pandas as pd
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

ROOT = Path(__file__).resolve().parents[4]
DATA = ROOT / "DATOS" / "clean" / "fintech_loans.csv"
OUT = Path(__file__).resolve().parent / "model.joblib"
FEATURES = ["annual_income", "loan_amount", "credit_score", "debt_to_income", "employment_months"]

def main() -> None:
    df = pd.read_csv(DATA)
    model = Pipeline([("scale", StandardScaler()), ("model", LogisticRegression(max_iter=2000, random_state=42))])
    model.fit(df[FEATURES], df["defaulted"])
    joblib.dump({"model": model, "features": FEATURES, "version": "1.0.0"}, OUT)
    print(f"Model saved to {OUT}")

if __name__ == "__main__":
    main()
