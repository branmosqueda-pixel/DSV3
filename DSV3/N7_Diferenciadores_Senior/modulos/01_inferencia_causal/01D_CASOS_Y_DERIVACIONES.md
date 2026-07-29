# Casos resueltos y derivaciones — Inferencia causal aplicada

## Caso 1. Resolución guiada del problema central

**Contexto:** Clientes con mayor engagement reciben campaña con más frecuencia; una comparación cruda confunde selección con efecto.

**Pregunta:** ¿Qué habría ocurrido con las mismas unidades si la intervención hubiera sido diferente?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se compara efecto crudo y OLS ajustado. IPTW reduce SMD de engagement/ingreso y estima efecto ponderado. Un confundidor simulado muestra sensibilidad y un panel simulado estima DiD.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Resultados potenciales, Estimando, Confounding. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con doubly robust. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Efecto promedio.

$$
ATE=E[Y(1)-Y(0)]
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Propensity score.

$$
e(X)=P(T=1\mid X)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Pesos IPTW no estabilizados.

$$
w_i=\frac{T_i}{e(X_i)}+\frac{1-T_i}{1-e(X_i)}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

### Diferencias en diferencias.

$$
\hat\tau_{DiD}=(\bar Y_{T,post}-\bar Y_{T,pre})-(\bar Y_{C,post}-\bar Y_{C,pre})
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define tratamiento, resultado, población, horizonte y estimando causal.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Dibuja DAG con engagement, ingreso, campaña y gasto.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Estima asociación cruda y ajustada y explica por qué difieren.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Aplica propensity score/matching o weighting con diagnósticos de balance.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Simula un confundidor no observado y realiza sensibilidad cualitativa/cuantitativa.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Compara con un diseño DiD hipotético y enumera supuestos falsificables.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Resultados potenciales aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Estimando aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Confounding aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de DAG aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Ignorabilidad aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Positividad aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Propensity score aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de IPTW aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de DiD aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Sensibilidad aunque la métrica global fuera buena?
