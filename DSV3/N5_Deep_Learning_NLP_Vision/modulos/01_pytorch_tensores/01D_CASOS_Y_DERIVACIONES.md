# Casos resueltos y derivaciones — PyTorch, tensores y autograd

## Caso 1. Resolución guiada del problema central

**Contexto:** Una regresión mínima permite observar forward, loss, backward y actualización.

**Pregunta:** ¿Cómo representa PyTorch cálculos diferenciables y parámetros entrenables?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se construye un tensor con requires_grad, se calcula una pérdida y se inspeccionan gradientes. Después nn.Linear aprende pendiente cercana a 3 e intercepto 1.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Tensor, Grafo dinámico, Autograd. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con custom autograd. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Regla de la cadena.

$$
\frac{\partial L}{\partial w}=\frac{\partial L}{\partial y}\frac{\partial y}{\partial w}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Interpreta la derivada como sensibilidad local; su signo indica dirección, no tamaño causal.

### Actualización SGD.

$$
w\leftarrow w-\eta\nabla_w L
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Crea tensores de distintas formas/dtypes, practica indexing, broadcasting y movimiento CPU/CUDA.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Construye Dataset y DataLoader para `synthetic_regression.csv`.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Define una MLP mínima y verifica dimensiones con un lote.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Entrena con MSE y Adam/SGD.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Inspecciona gradientes y demuestra el efecto de olvidar `zero_grad()`.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Fija semillas y compara reproducibilidad y tiempo CPU/GPU con lotes distintos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Tensor aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Grafo dinámico aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Autograd aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Parámetro aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Device aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Determinismo aunque la métrica global fuera buena?
