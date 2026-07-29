# Stack y justificación

## Base

- Python 3.11: estabilidad y compatibilidad amplia.
- pandas/NumPy: manipulación tabular y cálculo vectorizado.
- SQLite/SQLAlchemy: base portable y acceso programático.
- DuckDB/Polars: análisis local eficiente y formatos columnares.
- SciPy/statsmodels: inferencia, pruebas, modelos estadísticos y series.
- scikit-learn: API consistente para pipelines, validación y ML clásico.

## Avanzado

- XGBoost/LightGBM: boosting tabular.
- SHAP: explicación con advertencias sobre causalidad y correlación.
- PyTorch: deep learning y control del entrenamiento.
- MLflow/Optuna: experimentos, tuning y artefactos.
- FastAPI/Docker: servicio y portabilidad.
- pytest/pre-commit/GitHub Actions: calidad automatizada.
- Azure ML: ejecución, registro y endpoints administrados.

## Por qué se separan entornos

PyTorch, Spark, Azure y herramientas MLOps tienen dependencias grandes y ciclos de actualización distintos. Separarlas reduce conflictos y permite completar la ruta base aunque una herramienta opcional falle.
