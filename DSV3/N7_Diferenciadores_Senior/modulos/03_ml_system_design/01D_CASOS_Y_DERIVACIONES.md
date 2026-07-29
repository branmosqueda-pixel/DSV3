# Casos resueltos y derivaciones — Diseño de sistemas de Machine Learning

## Caso 1. Resolución guiada del problema central

**Contexto:** Una API debe procesar 40 RPS con p95 menor a 150 ms y tolerar fallas de features o modelo.

**Pregunta:** ¿Cómo diseñar el sistema completo que entrega una decisión dentro de restricciones de latencia, costo y confiabilidad?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se calcula p95 end-to-end, instancias necesarias, una matriz FMEA y un diagrama Mermaid. La arquitectura tiene validación, feature service, model server, policy y monitoring.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Requirements, Batch vs online, Feature architecture. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con streaming. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Dimensionamiento simple.

$$
N\ge\left\lceil\frac{RPS}{capacidad_{instancia}\times utilizacion_{objetivo}}\right\rceil
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

### Prioridad FMEA, usada como heurística.

$$
RPN=Severidad\times Probabilidad\times Detectabilidad
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Comprueba que el resultado permanezca entre 0 y 1 y que los eventos condicionantes tengan probabilidad positiva.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Recopila requisitos de volumen, latencia, frescura, disponibilidad, costo, privacidad y explicabilidad.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Diseña flujo batch de forecasting desde ingestión hasta consumo y backfill.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Diseña scoring online con feature retrieval, modelo, fallback, logging y límites.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Estima capacidad y cuellos de botella con supuestos numéricos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Realiza FMEA: al menos diez fallos, detección, impacto y mitigación.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Compara build vs buy y redacta ADR para tres decisiones arquitectónicas.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Requirements aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Batch vs online aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Feature architecture aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Serving aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Decision layer aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Reliability aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Capacity aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de FMEA aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Observability aunque la métrica global fuera buena?
