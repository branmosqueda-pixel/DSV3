# Workflow Git obligatorio

## Convenciones

- `main`: entregas aprobadas.
- `develop`: integración del nivel actual.
- `feature/n1-m03-quality-rules`: ejercicio o mejora.
- `fix/...`: corrección.
- `experiment/...`: trabajo exploratorio que puede descartarse.

## Commits

Usa verbo imperativo y una unidad lógica:

- `feat: add stratified sampling analysis`
- `test: cover invalid quantity rules`
- `fix: prevent future data leakage`
- `docs: document model limitations`

## Flujo

```bash
git checkout -b feature/n1-m01-environment
git add .
git commit -m "feat: add environment verification"
git checkout develop
git merge --no-ff feature/n1-m01-environment
```

Nunca subas `.env`, claves, datos reales, modelos pesados o archivos de trabajo temporales.
