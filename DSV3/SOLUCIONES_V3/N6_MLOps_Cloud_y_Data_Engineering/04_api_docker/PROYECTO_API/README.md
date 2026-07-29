# Proyecto API — solución oficial V3

## Ejecución local

```powershell
python train_model.py
pytest -q
uvicorn app:app --reload
```

## Docker

```powershell
docker build -t loan-risk-api:1.0.0 .
docker run --rm -p 8000:8000 loan-risk-api:1.0.0
```

Consulta `http://localhost:8000/docs`. La API carga el modelo una sola vez en `lifespan`, valida el contrato con Pydantic y expone endpoints separados de vida, disponibilidad, versión e inferencia.
