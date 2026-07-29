# Manual ampliado V3 — PCA y detección de anomalías

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Sensores correlacionados de manufactura producen miles de lecturas y algunas preceden fallas. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Calidad temporal

**Propósito.** Esta etapa existe para que calidad temporal sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **loadings**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo resumir variación multivariable y priorizar observaciones inusuales?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Escala

**Propósito.** Esta etapa existe para que escala sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **scree plot**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo resumir variación multivariable y priorizar observaciones inusuales?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Pca

**Propósito.** Esta etapa existe para que PCA sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **reconstruction error**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo resumir variación multivariable y priorizar observaciones inusuales?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Selección k

**Propósito.** Esta etapa existe para que selección k sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **contamination sensitivity**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo resumir variación multivariable y priorizar observaciones inusuales?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Anomaly score

**Propósito.** Esta etapa existe para que anomaly score sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **false alerts by machine**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo resumir variación multivariable y priorizar observaciones inusuales?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Validación externa

**Propósito.** Esta etapa existe para que validación externa sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **loadings**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo resumir variación multivariable y priorizar observaciones inusuales?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Capacidad de alertas

**Propósito.** Esta etapa existe para que capacidad de alertas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **scree plot**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo resumir variación multivariable y priorizar observaciones inusuales?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| loadings | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar calidad temporal; comparar con baseline y registrar la causa |

| scree plot | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar escala; comparar con baseline y registrar la causa |

| reconstruction error | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar PCA; comparar con baseline y registrar la causa |

| contamination sensitivity | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar selección k; comparar con baseline y registrar la causa |

| false alerts by machine | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar anomaly score; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,392 caracteres de código ejecutable. Los métodos visibles son: PCA, IsolationForest. Los archivos producidos incluyen: top_sensor_anomalies.csv. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Covarianza: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Componentes principales: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Varianza explicada: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Reconstrucción: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Isolation Forest: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Validación de anomalías: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **robust PCA:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **autoencoders:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **change point detection:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **multivariate control charts:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **online anomaly detection:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
