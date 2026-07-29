# Casos resueltos y derivaciones — Capstone senior: producto de datos end-to-end

## Caso 1. Resolución guiada del problema central

**Contexto:** Se construye un sistema de priorización de riesgo con datos, modelo, artefacto, monitoreo y documentación.

**Pregunta:** ¿Puedes liderar desde una necesidad ambigua hasta una solución evaluada, desplegable, gobernada y defendible?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** La referencia entrena un pipeline, calcula ROC/PR/Brier, serializa model.joblib, guarda predicciones, baseline de monitoreo y model card. El capstone del estudiante debe extenderlo con política, API, CI y evaluación de impacto.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Discovery, Data contract, Modeling protocol. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con multi-team delivery. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

Este módulo no depende de una fórmula única. Sustituye la derivación algebraica por una derivación de contrato: entrada → validación → estado → salida → fallo. Dibuja el flujo y señala dónde puede existir información futura, estado compartido o un cambio de versión.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Escribe charter con decisión, usuario, población, restricciones, métricas y fuera de alcance.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Crea data card y auditoría de calidad con riesgos de representatividad.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Construye baseline y método principal con evaluación apropiada y análisis de errores.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Diseña arquitectura operativa, contratos, monitoreo, seguridad y estimación de costos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Cuantifica impacto esperado y diseña validación causal/experimental cuando sea posible.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Entrega repositorio reproducible, presentación ejecutiva y defensa adversarial con incidentes simulados.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Discovery aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Data contract aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Modeling protocol aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Decision policy aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Production artifact aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Monitoring baseline aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Governance aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Communication aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Defense aunque la métrica global fuera buena?
