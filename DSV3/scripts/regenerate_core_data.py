from pathlib import Path
import sqlite3
import numpy as np
import pandas as pd

SEED = 20260727
rng = np.random.default_rng(SEED)
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "DATOS"

# This script regenerates the compact mathematical dataset used in early labs.
# The larger retail bundle is intentionally shipped pre-generated to keep this
# script readable for a beginning student. Extend it during Nivel 1.
X = rng.normal(size=(6000, 5))
y = 50 + 12*X[:, 0] - 8*X[:, 1] + 3*X[:, 2]**2 + 5*X[:, 0]*X[:, 3] + rng.normal(0, 5, 6000)
df = pd.DataFrame(X, columns=[f"x{i}" for i in range(1, 6)])
df["target"] = y.round(4)
output = DATA / "clean" / "synthetic_regression.csv"
df.to_csv(output, index=False)
print(f"Wrote {len(df):,} rows to {output}")
