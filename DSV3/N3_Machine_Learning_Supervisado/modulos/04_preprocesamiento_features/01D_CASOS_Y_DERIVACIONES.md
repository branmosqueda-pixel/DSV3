# Casos resueltos y derivaciones — Preprocesamiento y feature engineering

## Caso 1. Resolución guiada del problema central

**Contexto:** Variables numéricas, propósito y región requieren imputación, escalamiento y codificación coherentes.

**Pregunta:** ¿Cómo aprender transformaciones solo con entrenamiento y reproducirlas en inferencia?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** ColumnTransformer aplica imputación+escala a numéricas y one-hot a categóricas dentro de cross-validation. Se verifica que el número de nombres coincida con coeficientes.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Pipeline, Imputación, Escalamiento. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con target encoding out-of-fold. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Escalamiento usando solo parámetros de entrenamiento.

$$
z=\frac{x-\mu_{train}}{\sigma_{train}}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define una fecha de corte por cliente y construye features usando solo eventos anteriores.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Crea Pipeline/ColumnTransformer con imputación, escalado y one-hot.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Construye RFM, diversidad de categorías, descuento promedio y recencia evitando información futura.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Escribe pruebas para garantizar que mover la fecha de corte cambia features de forma coherente.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Compara pipeline con y sin features creadas usando la misma validación.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Documenta cada feature: definición, origen, disponibilidad, riesgo y propietario.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Pipeline aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Imputación aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Escalamiento aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Codificación aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Cardinalidad aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Features temporales aunque la métrica global fuera buena?
