from __future__ import annotations

from pathlib import Path
import json
import sqlite3
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
assert (ROOT / "README.md").exists()
assert len(list(ROOT.glob("N[1-7]_*"))) == 7
assert len(list(ROOT.glob("N[1-7]_*/modulos/*"))) == 46
assert len(list(ROOT.glob("N[1-7]_*/modulos/*/02_EJEMPLOS_RESUELTOS.ipynb"))) == 46
assert len(list((ROOT / "SOLUCIONES_V3").glob("N[1-7]_*/*/SOLUCION_EJECUTABLE.ipynb"))) == 46
assert (ROOT / "DATOS/database/ds_senior.db").exists()
with sqlite3.connect(ROOT / "DATOS/database/ds_senior.db") as conn:
    assert conn.execute("select count(*) from fact_sales").fetchone()[0] >= 50_000
for nb in ROOT.rglob("*.ipynb"):
    json.loads(nb.read_text(encoding="utf-8"))
subprocess.run([sys.executable, str(ROOT / "scripts/audit_course_v3.py")], cwd=ROOT, check=True)
print("Project V3 structure, notebooks and audit verified.")
