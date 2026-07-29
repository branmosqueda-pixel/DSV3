# Casos resueltos y derivaciones — Análisis de supervivencia y modelos Cox

## Caso 1. Resolución guiada del problema central

**Contexto:** Al final del estudio muchos clientes siguen activos; etiquetarlos como no churn ignora que podrían abandonar después.

**Pregunta:** ¿Cómo modelar tiempo hasta un evento cuando algunas unidades aún no lo han experimentado?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se valida duración/evento, se estima KM general y por contrato, se ejecuta log-rank, se ajusta Cox con dummies y se exportan HR con intervalos. check_assumptions examina PH y dos perfiles reciben S(3), S(6) y S(12).

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Duración, Censura derecha, Función de supervivencia. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con time-varying covariates. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Kaplan–Meier.

$$
\hat S(t)=\prod_{t_i\le t}\left(1-\frac{d_i}{n_i}\right)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

### Modelo Cox.

$$
h(t\mid x)=h_0(t)\exp(x^T\beta)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Hazard ratio por unidad de covariable.

$$
HR_j=\exp(\beta_j)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Supervivencia individual bajo Cox.

$$
S(t\mid x)=S_0(t)^{\exp(x^T\beta)}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Explica duración, evento y censura y valida que cada fila tenga definición temporal coherente.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Estima Kaplan–Meier general y por contrato.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Usa log-rank con cautela y acompaña con curvas e intervalos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Ajusta CoxPH e interpreta hazard ratios con intervalos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Prueba proporcionalidad y propone estratificación o efectos temporales ante violaciones.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Crea perfiles de riesgo a 3, 6 y 12 meses sin convertir hazard directamente en probabilidad.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Duración aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Censura derecha aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Función de supervivencia aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Hazard aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Kaplan–Meier aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Log-rank aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Cox PH aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Proporcionalidad aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Predicción temporal aunque la métrica global fuera buena?
