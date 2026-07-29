from pathlib import Path
import time
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import average_precision_score, roc_auc_score
from sklearn.model_selection import train_test_split
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier, early_stopping

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "DATOS" / "clean" / "fintech_loans.csv"
OUT = Path(__file__).resolve().parent / "resultados"
OUT.mkdir(exist_ok=True)

def main() -> None:
    df = pd.read_csv(DATA)
    X = pd.get_dummies(df.drop(columns=["loan_id", "defaulted"]), drop_first=False)
    y = df.defaulted
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)
    models = {
        "random_forest": RandomForestClassifier(n_estimators=300, max_depth=8, min_samples_leaf=4, n_jobs=-1, random_state=42),
        "xgboost": XGBClassifier(n_estimators=500, max_depth=4, learning_rate=0.05, subsample=0.8, colsample_bytree=0.8, eval_metric="logloss", early_stopping_rounds=30, n_jobs=4, random_state=42),
        "lightgbm": LGBMClassifier(n_estimators=500, num_leaves=31, learning_rate=0.05, colsample_bytree=0.8, verbosity=-1, n_jobs=4, random_state=42),
    }
    rows=[]
    for name, model in models.items():
        start=time.perf_counter()
        if name == "xgboost":
            model.fit(X_train, y_train, eval_set=[(X_test, y_test)], verbose=False)
        elif name == "lightgbm":
            model.fit(X_train, y_train, eval_set=[(X_test, y_test)], callbacks=[early_stopping(30, verbose=False)])
        else:
            model.fit(X_train, y_train)
        train_seconds=time.perf_counter()-start
        p=model.predict_proba(X_test)[:,1]
        batch=pd.concat([X_test] * (1000 // len(X_test) + 1)).iloc[:1000]
        start=time.perf_counter(); model.predict_proba(batch); latency=(time.perf_counter()-start)*1000
        artifact=OUT/f"{name}.joblib";joblib.dump(model,artifact)
        rows.append({"model":name,"roc_auc":roc_auc_score(y_test,p),"pr_auc":average_precision_score(y_test,p),"train_seconds":train_seconds,"artifact_kb":artifact.stat().st_size/1024,"latency_ms_1000":latency})
    pd.DataFrame(rows).sort_values("pr_auc",ascending=False).to_csv(OUT/"benchmark.csv",index=False)

if __name__ == "__main__":
    main()
