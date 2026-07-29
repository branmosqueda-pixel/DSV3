from pathlib import Path
import numpy as np
import pandas as pd
from lifelines import KaplanMeierFitter, CoxPHFitter
from lifelines.statistics import logrank_test

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "DATOS" / "clean" / "survival_customers.csv"
OUT = Path(__file__).resolve().parent / "resultados"
OUT.mkdir(exist_ok=True)

def main() -> None:
    df = pd.read_csv(DATA)
    assert df["tenure_months"].gt(0).all()
    assert df["churn_event"].isin([0, 1]).all()
    km = KaplanMeierFitter().fit(df.tenure_months, df.churn_event, label="General")
    km.survival_function_.to_csv(OUT / "km_general.csv")
    groups = sorted(df.contract.unique())
    if len(groups) >= 2:
        a, b = (df[df.contract.eq(g)] for g in groups[:2])
        result = logrank_test(a.tenure_months, b.tenure_months, event_observed_A=a.churn_event, event_observed_B=b.churn_event)
        (OUT / "logrank.txt").write_text(f"groups={groups[:2]}\np_value={result.p_value:.8g}\n", encoding="utf-8")
    cox_data = pd.get_dummies(df.drop(columns="customer_id"), columns=["contract"], drop_first=True, dtype=float)
    cph = CoxPHFitter(penalizer=0.01).fit(cox_data, duration_col="tenure_months", event_col="churn_event")
    cph.summary.to_csv(OUT / "cox_summary.csv")
    cph.check_assumptions(cox_data, p_value_threshold=0.05, show_plots=False, raise_on_fail=False)
    profiles = cox_data.drop(columns=["tenure_months", "churn_event"]).quantile([0.25, 0.75])
    survival = cph.predict_survival_function(profiles, times=[3, 6, 12]).T
    survival.columns = ["S_3m", "S_6m", "S_12m"]
    for c in ["S_3m", "S_6m", "S_12m"]:
        survival[c.replace("S_", "risk_")] = 1 - survival[c]
    survival.to_csv(OUT / "risk_profiles.csv")

if __name__ == "__main__":
    main()
