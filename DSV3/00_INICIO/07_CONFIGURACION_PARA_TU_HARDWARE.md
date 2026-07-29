# Configuración para i5-9400F, 16 GB RAM y GTX 1650

## Reglas de cómputo

- Empieza con 10–20% de los datos para desarrollar; escala al final.
- Usa tipos `category`, `int32` o `float32` cuando sea seguro.
- Evita búsquedas de hiperparámetros exhaustivas. Usa RandomizedSearchCV u Optuna con presupuesto.
- Limita paralelismo a 4–5 procesos para no saturar RAM.
- En PyTorch usa imágenes 64–128 px, batch 16–64 y mixed precision solo si es compatible.
- Guarda features en Parquet y evita duplicar DataFrames grandes.
- Spark se estudia en modo local; no es necesario simular un cluster grande.

## Presupuestos recomendados

- Tuning clásico: 30–80 trials.
- Redes: 5–30 epochs con early stopping.
- Experimentos de CV: dataset sintético incluido, no ImageNet.
- Forecast: empieza por tienda agregada antes de tienda-producto.
