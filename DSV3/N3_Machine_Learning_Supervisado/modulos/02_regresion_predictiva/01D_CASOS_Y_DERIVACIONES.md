# Casos resueltos y derivaciones — Regresión predictiva

## Caso 1. Resolución guiada del problema central

**Contexto:** Se predice una variable continua con relaciones lineales y no lineales, comparando mediana, Ridge y bosque.

**Pregunta:** ¿Cómo predecir un resultado continuo y analizar errores relevantes para la decisión?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se comparan tres modelos con el mismo split. Después se ordenan los diez errores absolutos mayores para identificar regiones donde el promedio oculta fallas.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Pérdidas, Baseline de mediana, Sesgo-varianza. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con quantile regression. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Error absoluto medio.

$$
MAE=\frac{1}{n}\sum_i|y_i-\hat y_i|
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra.

### Mayor peso a errores grandes.

$$
RMSE=\sqrt{\frac{1}{n}\sum_i(y_i-\hat y_i)^2}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra.

### Objetivo Ridge.

$$
\min_\beta \lVert y-X\beta\rVert_2^2+\lambda\lVert\beta\rVert_2^2
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Separa train/test y crea baseline de media/mediana.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Entrena LinearRegression, Ridge, Lasso y RandomForest con el mismo protocolo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Compara MAE, RMSE y error por quintil del objetivo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Analiza residuos y los diez errores absolutos mayores.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Formula una función de costo asimétrico y selecciona modelo según ese costo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Evalúa estabilidad entre cinco semillas y explica si la mejora es material.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Pérdidas aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Baseline de mediana aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Sesgo-varianza aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Regularización aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de No linealidad aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Análisis de residuales aunque la métrica global fuera buena?
