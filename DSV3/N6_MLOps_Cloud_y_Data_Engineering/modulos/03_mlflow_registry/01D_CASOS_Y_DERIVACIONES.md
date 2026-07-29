# Casos resueltos y derivaciones — MLflow, tracking y registro de modelos

## Caso 1. Resolución guiada del problema central

**Contexto:** Un bosque se entrena varias veces y se necesita identificar el artefacto que produjo la mejor evaluación.

**Pregunta:** ¿Cómo relacionar cada modelo con código, datos, parámetros, métricas y estado de aprobación?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se crea experimento local, se registran parámetros y AUC, y mlflow.sklearn.log_model guarda el bosque. MlflowClient lista runs ordenados.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Run, Tracking URI, Artifact. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con remote backend. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

Este módulo no depende de una fórmula única. Sustituye la derivación algebraica por una derivación de contrato: entrada → validación → estado → salida → fallo. Dibuja el flujo y señala dónde puede existir información futura, estado compartido o un cambio de versión.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define qué parámetros, métricas, tags y artefactos deben registrarse.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Ejecuta al menos cinco runs comparables con MLflow y un dataset identificado por hash.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Registra modelo, firma, ejemplo de entrada y métricas por subgrupo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Compara runs mediante una tabla y selecciona candidato con criterios predefinidos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Crea estados Challenger/Champion o alias equivalentes y documenta aprobación.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Simula rechazo automático por degradación, falta de artefacto o incumplimiento de guardrail.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Run aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Tracking URI aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Artifact aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Signature aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Registry aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Lineage aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Promotion gates aunque la métrica global fuera buena?
