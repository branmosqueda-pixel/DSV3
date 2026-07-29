# Casos resueltos y derivaciones — Sistemas de recomendación

## Caso 1. Resolución guiada del problema central

**Contexto:** Se generan recomendaciones de vinos a partir de historial implícito de compra.

**Pregunta:** ¿Cómo ordenar productos relevantes equilibrando precisión, cobertura y novedad?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se crea matriz cliente-producto, similitud coseno y recomendaciones item-item. Leave-one-out calcula hit-rate@10 y se reporta cobertura.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Feedback implícito, Popularidad, Similitud item-item. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con matrix factorization. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Similitud coseno.

$$
cos(a,b)=\frac{a\cdot b}{\lVert a\rVert\lVert b\rVert}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

### Relevantes entre k recomendaciones.

$$
Precision@k=\frac{|R_k\cap G|}{k}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Construye matriz usuario–producto con una ventana temporal y separa la última interacción para test.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Implementa baselines de popularidad global y por segmento.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Construye similitud item–item y genera top-10 excluyendo artículos ya comprados cuando corresponda.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Evalúa precision@k, recall@k, coverage, novelty y popularidad media.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Analiza cold start para usuario y producto y propone fallback.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Crea reglas de negocio para disponibilidad, alcohol y diversidad sin invalidar la evaluación offline.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Feedback implícito aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Popularidad aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Similitud item-item aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Matriz dispersa aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Evaluación temporal aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Ranking metrics aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Cold start aunque la métrica global fuera buena?
