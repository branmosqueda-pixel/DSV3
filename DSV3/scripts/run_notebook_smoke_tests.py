from __future__ import annotations

from pathlib import Path
import argparse
import importlib.util
import json
import os
import time

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
OPTIONAL = {
    "05_supervivencia": ["lifelines"],
    "02_data_engineering": ["pyarrow"],
    "03_mlflow_registry": ["mlflow"],
}


def main() -> int:
    parser = argparse.ArgumentParser(description="Ejecuta notebooks V3 de ejemplo y registra resultados.")
    parser.add_argument("--level", help="N1, N2, ..., N7")
    parser.add_argument("--timeout", type=int, default=600)
    args = parser.parse_args()
    pattern = f"{args.level}_*/modulos/*/02_EJEMPLOS_RESUELTOS.ipynb" if args.level else "N[1-7]_*/modulos/*/02_EJEMPLOS_RESUELTOS.ipynb"
    results=[]
    for path in sorted(ROOT.glob(pattern)):
        missing=[p for p in OPTIONAL.get(path.parent.name,[]) if importlib.util.find_spec(p) is None]
        rel=str(path.relative_to(ROOT))
        if missing:
            results.append({"path":rel,"status":"SKIP","reason":"missing: "+", ".join(missing)})
            print(f"SKIP {rel}: {missing}")
            continue
        start=time.perf_counter()
        try:
            nb=nbformat.read(path,as_version=4)
            NotebookClient(nb,timeout=args.timeout,kernel_name="python3",resources={"metadata":{"path":str(ROOT)}},allow_errors=False).execute()
            seconds=round(time.perf_counter()-start,2)
            results.append({"path":rel,"status":"PASS","seconds":seconds})
            print(f"PASS {rel} ({seconds}s)")
        except Exception as exc:
            seconds=round(time.perf_counter()-start,2)
            results.append({"path":rel,"status":"FAIL","seconds":seconds,"reason":f"{type(exc).__name__}: {exc}"})
            print(f"FAIL {rel}: {type(exc).__name__}: {exc}")
    out=ROOT/"AUDITORIA"/"notebook_smoke_results.json"
    out.parent.mkdir(exist_ok=True)
    out.write_text(json.dumps(results,indent=2,ensure_ascii=False),encoding="utf-8")
    failures=[r for r in results if r["status"]=="FAIL"]
    print({s:sum(r["status"]==s for r in results) for s in ["PASS","SKIP","FAIL"]})
    return 1 if failures else 0

if __name__ == "__main__":
    raise SystemExit(main())
