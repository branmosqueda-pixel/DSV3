# Casos resueltos y derivaciones — PCA y detección de anomalías

## Caso 1. Resolución guiada del problema central

**Contexto:** Sensores correlacionados de manufactura producen miles de lecturas y algunas preceden fallas.

**Pregunta:** ¿Cómo resumir variación multivariable y priorizar observaciones inusuales?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se estandarizan tres sensores, se ajusta PCA y luego IsolationForest. La tasa de fallas posteriores se compara entre anomalías y normales.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Covarianza, Componentes principales, Varianza explicada. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con robust PCA. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Proyección en k eigenvectores.

$$
Z=XW_k
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Error de reconstrucción.

$$
\text{error}_i=\lVert x_i-\hat x_i\rVert^2
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Estandariza sensores y justifica por qué las escalas importan.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Ajusta PCA y reporta varianza explicada, loadings y reconstrucción.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Visualiza observaciones en dos componentes sin asumir que la separación prueba clases reales.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Compara IsolationForest, LocalOutlierFactor y error de reconstrucción PCA.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Evalúa precision/recall respecto de `failure_next_24h` y analiza falsos positivos por máquina.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Define un umbral operativo según capacidad de inspección diaria.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Covarianza aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Componentes principales aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Varianza explicada aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Reconstrucción aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Isolation Forest aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Validación de anomalías aunque la métrica global fuera buena?
