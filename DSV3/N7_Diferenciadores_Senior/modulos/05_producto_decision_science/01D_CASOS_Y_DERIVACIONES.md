# Casos resueltos y derivaciones — Producto y Decision Science

## Caso 1. Resolución guiada del problema central

**Contexto:** Un modelo de churn debe decidir a quién contactar bajo costo y capacidad limitada.

**Pregunta:** ¿Cómo conectar una predicción con una intervención, una métrica y valor económico?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se calcula techo de clientes salvados y valor neto; después se obtiene probabilidad break-even y se documenta árbol de métricas.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Metric tree, Opportunity sizing, Prediction vs decision. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con uplift modeling. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Valor esperado simplificado.

$$
EV(action\mid x)=p(event\mid x)\times effect\times benefit-cost
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Política con restricción.

$$
Valor\ total=\sum_i\max(0,EV_i)\quad sujeto\ a\ capacidad
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define north-star metric, drivers, guardrails y métricas diagnósticas en un árbol.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Mapea dónde una predicción cambia una decisión humana o automática.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Calcula economía unitaria: beneficio por acción correcta, costos de error, contacto y operación.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Estima valor esperado bajo varios thresholds/capacidad y compara contra no usar modelo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Prioriza cinco iniciativas con impacto, confianza, esfuerzo, riesgo y dependencia.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Diseña experimento o rollout que pruebe valor incremental del sistema, no solo accuracy.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Metric tree aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Opportunity sizing aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Prediction vs decision aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Expected value aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Threshold policy aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Guardrails aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de North star aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Feedback loop aunque la métrica global fuera buena?
