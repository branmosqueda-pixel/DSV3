from __future__ import annotations

from pathlib import Path
import ast
import csv
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
AUDIT_DIR = ROOT / "AUDITORIA"
AUDIT_DIR.mkdir(exist_ok=True)

KEY_REQUIREMENTS = {
    "06_ensembles_boosting": [
        "RandomForestClassifier", "XGBClassifier", "LGBMClassifier", ".fit(",
        "early_stopping", "joblib.dump", "latency_ms_1000",
    ],
    "05_supervivencia": [
        "KaplanMeierFitter", "logrank_test", "CoxPHFitter",
        "check_assumptions", "predict_survival_function",
    ],
    "04_api_docker": [
        "FastAPI", "BaseModel", "TestClient", "lifespan",
        "/health", "/ready", "/version", "/predict", "Dockerfile",
    ],
    "01_inferencia_causal": [
        "LogisticRegression", "WLS", "smd_before", "smd_after",
        "interaction", "cov_type='cluster'",
    ],
    "03_mlflow_registry": ["mlflow", "start_run", "log_metric", "log_artifact"],
}

TEXT_EXTENSIONS = {".md", ".txt", ".py", ".json", ".yml", ".yaml", ".toml", ".sql", ".m", ".dax"}
REQUIRED_THEORY = [
    "01_TEORIA_COMPLETA.md",
    "01B_MANUAL_AMPLIADO.md",
    "01C_TRATADO_TECNICO.md",
    "01D_CASOS_Y_DERIVACIONES.md",
]


def read_notebook_code(path: Path) -> tuple[str, int, int]:
    nb = json.loads(path.read_text(encoding="utf-8"))
    code_cells = ["".join(c.get("source", [])) for c in nb.get("cells", []) if c.get("cell_type") == "code"]
    code = "\n".join(code_cells)
    return code, len(code_cells), len(nb.get("cells", []))


def word_count(path: Path) -> int:
    return len(re.findall(r"\b\w+\b", path.read_text(encoding="utf-8"), flags=re.UNICODE))


def main() -> int:
    failures: list[str] = []
    warnings: list[str] = []
    module_rows: list[dict] = []
    modules = sorted(p for p in ROOT.glob("N[1-7]_*/modulos/*") if p.is_dir())
    if len(modules) != 46:
        failures.append(f"Se esperaban 46 módulos y se encontraron {len(modules)}")

    for module in modules:
        level = module.parents[1].name
        row = {"level": level, "module": module.name}
        missing_theory = [name for name in REQUIRED_THEORY if not (module / name).exists()]
        if missing_theory:
            failures.append(f"{level}/{module.name}: faltan {missing_theory}")
        counts = {name: word_count(module / name) for name in REQUIRED_THEORY if (module / name).exists()}
        row["theory_words"] = sum(counts.values())
        row["theory_breakdown"] = counts
        if row["theory_words"] < 3500:
            failures.append(f"{level}/{module.name}: cobertura teórica menor a 3,500 palabras")

        example = module / "02_EJEMPLOS_RESUELTOS.ipynb"
        solution = ROOT / "SOLUCIONES_V3" / level / module.name / "SOLUCION_EJECUTABLE.ipynb"
        for label, path in [("ejemplo", example), ("solución", solution)]:
            if not path.exists():
                failures.append(f"{level}/{module.name}: falta notebook de {label}")
                continue
            code, code_cells, total_cells = read_notebook_code(path)
            try:
                ast.parse(code)
            except SyntaxError as exc:
                failures.append(f"{path.relative_to(ROOT)}: sintaxis inválida: {exc}")
            code_without_print = re.sub(r"(?m)^\s*print\(.*$", "", code).strip()
            if len(code_without_print) < 600:
                failures.append(f"{path.relative_to(ROOT)}: posible stub; código sustantivo insuficiente")
            if code_cells < 2:
                failures.append(f"{path.relative_to(ROOT)}: menos de dos celdas de código")
            row[f"{label}_code_characters"] = len(code)
            row[f"{label}_code_cells"] = code_cells
            row[f"{label}_total_cells"] = total_cells

        guide = module / "08_MAPA_EJERCICIOS_SOLUCION.md"
        response_guide = ROOT / "SOLUCIONES_V3" / level / module.name / "RESPUESTAS_EJERCICIOS.md"
        evidence = ROOT / "SOLUCIONES_V3" / level / module.name / "EVIDENCIA_COBERTURA.json"
        for path in [guide, response_guide, evidence]:
            if not path.exists():
                failures.append(f"{level}/{module.name}: falta trazabilidad {path.name}")

        if module.name in KEY_REQUIREMENTS and example.exists() and solution.exists():
            combined = read_notebook_code(example)[0] + "\n" + read_notebook_code(solution)[0]
            assets_dir = ROOT / "SOLUCIONES_V3" / level / module.name
            for asset in assets_dir.rglob("*"):
                if asset.is_file() and asset.suffix.lower() in TEXT_EXTENSIONS:
                    try:
                        combined += "\n" + asset.read_text(encoding="utf-8")
                    except UnicodeDecodeError:
                        pass
            for token in KEY_REQUIREMENTS[module.name]:
                if token not in combined:
                    failures.append(f"{level}/{module.name}: falta evidencia requerida `{token}`")

        module_rows.append(row)

    old_solution_refs = []
    latex_errors = []
    generic_phrases = [
        "En práctica, **",
        "La interpretación correcta depende",
        "Para dominarlo, construye",
        "Especifica entrada, operación, salida",
        "registra el resultado, el umbral",
        "Describe síntoma, causa probable",
    ]
    generic_hits = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        if AUDIT_DIR in path.parents:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if path.resolve() != Path(__file__).resolve() and "SOLUCIONES_" + "V2" in text:
            old_solution_refs.append(str(path.relative_to(ROOT)))
        if path.suffix.lower() == ".md" and re.search(r"\\\\[A-Za-z]+", text):
            latex_errors.append(str(path.relative_to(ROOT)))
        for phrase in generic_phrases:
            if phrase in text and path.name.startswith("01"):
                generic_hits.append((str(path.relative_to(ROOT)), phrase))

    if old_solution_refs:
        failures.append(f"Persisten referencias a SOLUCIONES_V2: {old_solution_refs[:10]}")
    if latex_errors:
        failures.append(f"Fórmulas con doble escape detectadas: {latex_errors[:10]}")
    if generic_hits:
        failures.append(f"Persisten frases de plantilla en teoría: {generic_hits[:10]}")

    all_files = [p for p in ROOT.rglob("*") if p.is_file()]
    max_path = max((len(str(p.relative_to(ROOT))) for p in all_files), default=0)
    if max_path > 180:
        failures.append(f"Ruta interna máxima demasiado larga: {max_path}")

    total_theory_words = sum(int(r["theory_words"]) for r in module_rows)
    report = {
        "version": "3.0",
        "root": ROOT.name,
        "modules": len(modules),
        "module_notebooks": len(list(ROOT.glob("N[1-7]_*/modulos/*/02_EJEMPLOS_RESUELTOS.ipynb"))),
        "solution_notebooks": len(list((ROOT / "SOLUCIONES_V3").glob("N[1-7]_*/*/SOLUCION_EJECUTABLE.ipynb"))),
        "theory_files": sum((m / f).exists() for m in modules for f in REQUIRED_THEORY),
        "total_theory_words": total_theory_words,
        "minimum_theory_words_per_module": min((r["theory_words"] for r in module_rows), default=0),
        "maximum_theory_words_per_module": max((r["theory_words"] for r in module_rows), default=0),
        "file_count": len(all_files),
        "max_internal_path_characters": max_path,
        "failures": failures,
        "warnings": warnings,
        "status": "PASS" if not failures else "FAIL",
    }
    (AUDIT_DIR / "audit_v3.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")

    with (AUDIT_DIR / "module_metrics.csv").open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["level", "module", "theory_words", "ejemplo_code_characters", "ejemplo_code_cells", "solución_code_characters", "solución_code_cells"])
        writer.writeheader()
        for r in module_rows:
            writer.writerow({k: r.get(k) for k in writer.fieldnames})

    lines = [
        "# Auditoría estructural V3",
        "",
        f"**Estado:** {report['status']}",
        "",
        f"- Módulos: {report['modules']}",
        f"- Notebooks de ejemplos: {report['module_notebooks']}",
        f"- Notebooks de soluciones: {report['solution_notebooks']}",
        f"- Archivos teóricos principales: {report['theory_files']}",
        f"- Palabras teóricas aproximadas: {report['total_theory_words']:,}",
        f"- Cobertura por módulo: {report['minimum_theory_words_per_module']:,}–{report['maximum_theory_words_per_module']:,} palabras",
        f"- Ruta interna máxima: {report['max_internal_path_characters']} caracteres",
        "",
        "## Fallos",
        "",
    ]
    lines += [f"- {x}" for x in failures] if failures else ["No se detectaron fallos estructurales."]
    (AUDIT_DIR / "REPORTE_AUDITORIA_ESTRUCTURAL.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
