# Casos resueltos y derivaciones — Flujo de Machine Learning y prevención de leakage

## Caso 1. Resolución guiada del problema central

**Contexto:** Un modelo de default usa una variable registrada después de la mora y obtiene AUC casi perfecta.

**Pregunta:** ¿Cómo evaluar un modelo como se utilizará realmente, sin permitirle información del futuro?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se entrena un pipeline sin variable futura y otro solo con collection_status_after_90d. El segundo parece superior, pero es imposible de usar al momento de decisión.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Target y horizonte, Ventana de observación, Leakage de target. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con point-in-time joins. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

Este módulo no depende de una fórmula única. Sustituye la derivación algebraica por una derivación de contrato: entrada → validación → estado → salida → fallo. Dibuja el flujo y señala dónde puede existir información futura, estado compartido o un cambio de versión.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define momento de predicción, población, objetivo y variables disponibles en ese momento.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Identifica variables sospechosas de leakage mediante nombres, correlaciones y proceso de negocio.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Crea baseline dummy y partición train/validation/test reproducible.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Construye un pipeline mínimo y compara desempeño con y sin una variable filtrada.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Demuestra leakage de preprocesamiento ajustando un scaler antes del split y corrígelo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Redacta un diagrama temporal de disponibilidad y una lista de controles preventivos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Target y horizonte aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Ventana de observación aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Leakage de target aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Leakage de partición aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Split compatible aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Baseline aunque la métrica global fuera buena?
