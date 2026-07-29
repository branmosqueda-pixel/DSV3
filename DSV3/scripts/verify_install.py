from __future__ import annotations

import argparse
import importlib
import platform
import sqlite3
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = [
    "numpy", "pandas", "scipy", "statsmodels", "sklearn", "sqlalchemy",
    "matplotlib", "seaborn", "pytest", "pyarrow", "networkx", "nbclient",
    "nbformat", "joblib", "yaml", "httpx",
]
FULL = ["duckdb", "polars", "lifelines", "xgboost", "lightgbm", "shap", "optuna", "mlflow", "fastapi", "prophet"]
DEEP_LEARNING = ["torch", "torchvision"]
MLOPS_CLOUD = ["azure.ai.ml", "azure.identity"]


def check(names: list[str], required: bool) -> list[tuple[str, str]]:
    failed=[]
    for name in names:
        try:
            module=importlib.import_module(name)
            print(f"[OK] {name}: {getattr(module, '__version__', 'installed')}")
        except Exception as exc:
            label="FAIL" if required else "MISSING"
            print(f"[{label}] {name}: {exc}")
            if required: failed.append((name,str(exc)))
    return failed


def main() -> int:
    parser=argparse.ArgumentParser(description="Verifica dependencias y datos del curso V3.")
    parser.add_argument("--full", action="store_true", help="Exige stack completo de estadística, ML y MLOps local.")
    parser.add_argument("--dl", action="store_true", help="Exige PyTorch y torchvision.")
    parser.add_argument("--azure", action="store_true", help="Exige SDK de Azure ML e identidad.")
    args=parser.parse_args()

    print("Python:",sys.version)
    print("Executable:",sys.executable)
    print("Platform:",platform.platform())
    if sys.version_info[:2] != (3,11):
        print("[WARNING] El currículo se diseñó para Python 3.11.")

    failed=check(CORE,required=True)
    failed+=check(FULL,required=args.full)
    if args.dl: failed+=check(DEEP_LEARNING,required=True)
    if args.azure: failed+=check(MLOPS_CLOUD,required=True)

    db=ROOT/"DATOS"/"database"/"ds_senior.db"
    with sqlite3.connect(db) as conn:
        rows=conn.execute("select count(*) from fact_sales").fetchone()[0]
    print(f"[OK] SQLite fact_sales rows: {rows:,}")
    if rows < 50_000: failed.append(("SQLite","fact_sales tiene menos de 50,000 filas"))

    if failed:
        print("\nDependencias o verificaciones fallidas:")
        for name,error in failed: print(f"- {name}: {error}")
        return 1
    print("\nInstallation verified.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
