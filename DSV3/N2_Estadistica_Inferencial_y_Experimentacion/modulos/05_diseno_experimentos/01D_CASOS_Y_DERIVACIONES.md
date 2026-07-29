# Casos resueltos y derivaciones — Diseño y análisis de experimentos

## Caso 1. Resolución guiada del problema central

**Contexto:** Una campaña A/B se asigna por usuario, pero tiendas, exposición y gasto previo afectan precisión.

**Pregunta:** ¿Cómo atribuir cambios a una intervención mediante asignación y medición válidas?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se prueba diferencia de conversión, se calcula tamaño por brazo para un aumento de 2 puntos y se mide reducción de varianza al ajustar revenue con gasto previo.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Unidad de aleatorización, Unidad de análisis, SUTVA e interferencia. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con cluster experiments. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Diferencia de medias bajo asignación válida.

$$
\hat\tau=\bar Y_T-\bar Y_C
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Ajuste CUPED con covariable previa.

$$
Y_{cuped}=Y-\theta(X-\bar X)
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define hipótesis, unidad de asignación, unidad de análisis, métrica primaria, guardrails y horizonte.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Calcula tamaño de muestra para dos MDE y dos niveles de potencia.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Diseña randomización por tienda y estratificación por región/formato.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Simula contaminación entre tiendas y cuantifica cómo diluye el efecto.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Escribe reglas de exclusión, detención y análisis antes de mirar resultados.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Crea un preregistro de una página y un plan para datos faltantes y no cumplimiento.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Unidad de aleatorización aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Unidad de análisis aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de SUTVA e interferencia aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Potencia y MDE aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Intention-to-treat aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de CUPED aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Guardrails aunque la métrica global fuera buena?
