# Casos resueltos y derivaciones — Validación, métricas y estabilidad

## Caso 1. Resolución guiada del problema central

**Contexto:** Un solo split produce una cifra atractiva, pero folds y semillas muestran variación.

**Pregunta:** ¿Qué evidencia permite esperar que el desempeño se mantenga fuera de la muestra observada?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Un bosque se evalúa con cinco folds y dos métricas. Se reportan promedio, desviación y brecha train-test en lugar de una sola cifra.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Cross-validation, Estratificación, GroupKFold. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con nested CV. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Media de métrica por folds.

$$
\bar m=\frac{1}{K}\sum_{k=1}^K m_k
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra.

### Dispersión descriptiva entre folds.

$$
s_m=\sqrt{\frac{1}{K-1}\sum_k(m_k-\bar m)^2}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Compara split aleatorio, temporal y GroupKFold y explica cuál se aproxima al uso real.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Calcula intervalos o dispersión de métricas entre folds, no solo promedio.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Compara class_weight y re-muestreo aplicado dentro de cada fold.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Elige métrica primaria y guardrails según prevalencia y costo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Realiza análisis de learning curve para distinguir falta de datos y limitación del modelo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Crea una tabla de selección que combine desempeño, estabilidad, latencia y explicabilidad.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Cross-validation aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Estratificación aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de GroupKFold aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Time split aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Generalization gap aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Incertidumbre de métrica aunque la métrica global fuera buena?
