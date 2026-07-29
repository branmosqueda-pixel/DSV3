from pathlib import Path
import numpy as np
import pandas as pd
import statsmodels.api as sm
from sklearn.linear_model import LogisticRegression

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "DATOS" / "clean" / "marketing_observational.csv"
OUT = Path(__file__).resolve().parent / "resultados"
OUT.mkdir(exist_ok=True)

def standardized_mean_difference(x: np.ndarray, t: np.ndarray, w: np.ndarray | None = None) -> float:
    if w is None:
        return float((x[t == 1].mean() - x[t == 0].mean()) / np.sqrt((x[t == 1].var() + x[t == 0].var()) / 2))
    def wm(mask): return np.average(x[mask], weights=w[mask])
    def wv(mask):
        mean = wm(mask)
        return np.average((x[mask] - mean) ** 2, weights=w[mask])
    return float((wm(t == 1) - wm(t == 0)) / np.sqrt((wv(t == 1) + wv(t == 0)) / 2))

def main() -> None:
    df = pd.read_csv(DATA)
    t = df.received_campaign.to_numpy(); y = df.next_30d_spend
    covariates = ["engagement_score", "income_proxy"]
    ps = LogisticRegression(max_iter=2000).fit(df[covariates], t).predict_proba(df[covariates])[:, 1]
    ps = np.clip(ps, 0.02, 0.98)
    weights = np.where(t == 1, 1 / ps, 1 / (1 - ps))
    balance = pd.DataFrame({"feature":covariates,"smd_before":[standardized_mean_difference(df[c].to_numpy(),t) for c in covariates],"smd_after":[standardized_mean_difference(df[c].to_numpy(),t,weights) for c in covariates]})
    effect = sm.WLS(y, sm.add_constant(t), weights=weights).fit(cov_type="HC3")
    balance.to_csv(OUT / "balance.csv", index=False)
    (OUT / "effect.txt").write_text(f"IPTW effect={effect.params.iloc[1]:.6f}\n95% CI={effect.conf_int().iloc[1].tolist()}\n", encoding="utf-8")

if __name__ == "__main__":
    main()
