# Cómo validar ejemplos y soluciones

Una solución se considera real cuando ejecuta el método solicitado, produce un artefacto o métrica verificable y cubre las actividades indicadas. Un `print()` que describe qué hacer no cuenta como solución.

## Antes de consultar la solución

1. Guarda tu intento.
2. Registra el error o resultado obtenido.
3. Escribe qué esperabas que ocurriera.
4. Usa las pistas en orden.
5. Consulta `08_MAPA_EJERCICIOS_SOLUCION.md`.

## Al consultar la solución

Abre la carpeta equivalente dentro de `SOLUCIONES_V3`. Cada módulo contiene:

- `SOLUCION_EJECUTABLE.ipynb`;
- `RESPUESTAS_EJERCICIOS.md`;
- `EVIDENCIA_COBERTURA.json`;
- artefactos adicionales cuando el tema lo exige.

No compares únicamente números. Revisa contrato, split, semilla, método, diagnósticos, métricas, interpretación y decisión.

## Comprobación automática

```powershell
python scripts/audit_course_v3.py
python scripts/run_notebook_smoke_tests.py --level N1
```
