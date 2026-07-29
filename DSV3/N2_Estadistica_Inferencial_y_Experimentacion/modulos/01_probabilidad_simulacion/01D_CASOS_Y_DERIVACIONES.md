# Casos resueltos y derivaciones — Probabilidad y simulación

## Caso 1. Resolución guiada del problema central

**Contexto:** Una tasa de conversión baja produce resultados variables; se necesita distinguir variación esperable de una señal real.

**Pregunta:** ¿Cómo cuantificar incertidumbre y eventos aleatorios mediante modelos y simulaciones?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se simulan 20,000 periodos de 100 visitas con p=0.08. La distribución de conversiones muestra que observar 5 o 11 conversiones puede ser compatible con el mismo proceso.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Espacio muestral, Probabilidad condicional, Independencia. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con Markov. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Probabilidad condicional.

$$
P(A\mid B)=\frac{P(A\cap B)}{P(B)}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

### Teorema de Bayes.

$$
P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

### Variabilidad respecto a la esperanza.

$$
\operatorname{Var}(X)=E[(X-E[X])^2]
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Identifica variables aleatorias de conversión, ticket e ingreso y propone distribuciones plausibles con parámetros estimados del dataset.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Simula 10,000 campañas y calcula distribución de conversiones, ingreso y margen.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Calcula probabilidades de no cubrir costo, superar una meta y agotar inventario.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Realiza sensibilidad variando conversión, ticket y costo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Actualiza una probabilidad previa de conversión con evidencia binomial usando un ejemplo Beta-Binomial.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Redacta una recomendación de compra basada en percentiles y tolerancia de riesgo, no solo en el promedio.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Espacio muestral aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Probabilidad condicional aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Independencia aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Variables aleatorias aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Monte Carlo aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Ley de los grandes números aunque la métrica global fuera buena?
