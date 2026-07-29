# Casos resueltos y derivaciones — Regresión para inferencia

## Caso 1. Resolución guiada del problema central

**Contexto:** El gasto posterior se relaciona con campaña, engagement e ingreso; los grupos no son aleatorios.

**Pregunta:** ¿Cómo estimar asociaciones ajustadas y cuantificar su incertidumbre sin confundirlas con causalidad?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se ajusta gasto a campaña, engagement e ingreso con OLS-HC3. Se reporta intervalo de campaña, Breusch–Pagan y Cook; se aclara que el ajuste observacional no identifica causalidad automáticamente.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Especificación, Coeficiente, Residuos. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con GLM. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Modelo lineal.

$$
Y=X\beta+\varepsilon
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Mínimos cuadrados si la matriz es invertible.

$$
\hat\beta=(X^TX)^{-1}X^Ty
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Proporción descriptiva de variabilidad explicada en la muestra.

$$
R^2=1-\frac{SS_{res}}{SS_{tot}}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define una variable respuesta de ticket y predictores disponibles antes de la compra.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Ajusta OLS con variables numéricas y categóricas y explica cinco coeficientes en unidades del negocio.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Diagnostica linealidad, heterocedasticidad, normalidad aproximada, influencia y colinealidad.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Compara errores estándar clásicos y robustos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Incluye una interacción descuento×canal y grafica predicciones marginales.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Evita lenguaje causal y redacta qué asociación puede y no puede inferirse.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Especificación aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Coeficiente aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Residuos aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Errores robustos aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Multicolinealidad aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Influencia aunque la métrica global fuera buena?
