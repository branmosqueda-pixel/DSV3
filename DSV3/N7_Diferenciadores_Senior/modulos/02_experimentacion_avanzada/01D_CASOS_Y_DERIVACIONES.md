# Casos resueltos y derivaciones — Experimentación avanzada

## Caso 1. Resolución guiada del problema central

**Contexto:** Una campaña se analiza por tienda, se monitorea varias veces y usa covariable preperiodo.

**Pregunta:** ¿Cómo diseñar pruebas cuando hay métricas ruidosas, clusters, múltiples miradas o interferencia?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se aplica CUPED, errores cluster por tienda, cuatro looks con límite conservador y simulación de potencia para distintos deltas.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Sequential testing, Cluster randomization, CUPED. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con always-valid p-values. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Design effect aproximado por cluster de tamaño m e ICC ρ.

$$
DE=1+(m-1)\rho
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Tamaño efectivo aproximado.

$$
n_{efectivo}=\frac{n}{DE}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Calcula correlación intraclúster y efecto de diseño para asignación por tienda.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Aplica CUPED usando `pre_period_spend` y cuantifica reducción de varianza.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Define métrica primaria, guardrails y política de múltiples comparaciones.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Analiza heterogeneidad solo en subgrupos predefinidos y reporta incertidumbre.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Diseña análisis secuencial o regla fija de madurez y simula falsa parada.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Redacta decisión considerando efecto global, guardrails y capacidad operativa.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Sequential testing aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Cluster randomization aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de CUPED aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de MDE aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Multiple variants aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Heterogeneous effects aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Interference aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Switchback aunque la métrica global fuera buena?
