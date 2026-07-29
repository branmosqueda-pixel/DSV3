# Casos resueltos y derivaciones — Matemáticas esenciales para Data Science

## Caso 1. Resolución guiada del problema central

**Contexto:** Se quiere entender por qué una regresión lineal puede escribirse con matrices y por qué el gradiente reduce una función de pérdida.

**Pregunta:** ¿Qué significan geométricamente los modelos y cómo se optimizan?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Con cuatro puntos se calcula β mediante ecuaciones normales y por descenso de gradiente. Las soluciones deben aproximarse; después se examina el número de condición para discutir estabilidad.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Vectores, Matrices, Derivada y gradiente. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con autovalores. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Predicción lineal matricial.

$$
\hat{y}=X\beta
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Error cuadrático medio como norma.

$$
J(\beta)=\frac{1}{n}\lVert X\beta-y\rVert_2^2
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

### Gradiente usado por descenso.

$$
\nabla J(\beta)=\frac{2}{n}X^T(X\beta-y)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

### Actualización iterativa con tasa η.

$$
\beta_{t+1}=\beta_t-\eta\nabla J(\beta_t)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Representa una observación como vector y el dataset como matriz.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Implementa predicción lineal y MSE con NumPy sin scikit-learn.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Deriva en papel o Markdown el gradiente del MSE y compruébalo con diferencias finitas.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Implementa descenso de gradiente.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Estandariza variables y compara convergencia, coeficientes y predicciones.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Compara tu resultado con `LinearRegression` y establece una tolerancia numérica explícita.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Vectores aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Matrices aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Derivada y gradiente aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Optimización aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Condicionamiento aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Probabilidad como medida aunque la métrica global fuera buena?
