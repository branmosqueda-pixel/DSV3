# Rúbrica general — 100 puntos

| Criterio | Peso | Insuficiente | Competente | Excelente |
|---|---:|---|---|---|
| Formulación del problema | 10 | Métrica sin decisión | Decisión y métrica claras | Incluye costos, alternativas y guardrails |
| Datos y calidad | 15 | Sin validaciones | Reglas y trazabilidad | Pruebas, data card y análisis de sesgo |
| Método | 20 | Método no justificado | Baseline y método adecuados | Comparación rigurosa y sensibilidad |
| Evaluación | 20 | Test contaminado o métrica errónea | Validación correcta | Incertidumbre, segmentos y costo |
| Ingeniería | 15 | Notebook frágil | Código reproducible | Paquete, pruebas, CI y configuración |
| Comunicación | 10 | Resultados sin decisión | Recomendación clara | Narrativa ejecutiva y técnica coherentes |
| Riesgos y límites | 10 | No declarados | Limitaciones relevantes | Plan de mitigación, monitoreo y rollback |

## Fallos críticos

Aunque el total supere 80, no se aprueba si existe:

- data leakage no corregido;
- uso del conjunto de test para seleccionar modelo;
- afirmación causal sin diseño o supuestos;
- datos sensibles reales dentro del repositorio;
- entrega no reproducible;
- resultados fabricados o no respaldados por el código.
