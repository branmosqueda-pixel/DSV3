# Validación de ejecución de la V3

Durante la construcción se ejecutaron los notebooks de ejemplo desde la raíz del proyecto, sin copiar manualmente resultados.

## Resultado del entorno de construcción

- **43 de 46 notebooks:** ejecutados correctamente.
- **1 notebook de supervivencia:** validado por sintaxis, trazabilidad y presencia de Kaplan–Meier, log-rank, Cox PH, diagnóstico de proporcionalidad y perfiles temporales; no se ejecutó porque `lifelines` no estaba instalado en el entorno de construcción.
- **1 notebook de MLflow:** validado por sintaxis y uso real de tracking, parámetros, métricas, artefactos y modelo; no se ejecutó porque `mlflow` no estaba instalado en el entorno de construcción.
- **1 notebook de data engineering:** validado por sintaxis y contrato; no se ejecutó porque `pyarrow` no estaba instalado en el entorno de construcción.

Las tres dependencias están incluidas en `environment.yml` o `requirements.txt`. Después de crear el entorno, ejecuta:

```powershell
python scripts/run_notebook_smoke_tests.py
```

También se ejecutaron y aprobaron por separado:

- el proyecto FastAPI con `pytest`;
- el benchmark Random Forest/XGBoost/LightGBM;
- el análisis causal con propensity/IPTW;
- las pruebas base del repositorio.

Esta validación no sustituye probar Docker o Azure en la computadora del estudiante: Docker requiere el motor instalado y Azure requiere credenciales y recursos propios.
