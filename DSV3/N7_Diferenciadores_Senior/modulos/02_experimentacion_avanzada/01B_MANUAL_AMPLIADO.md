# Manual ampliado V3 — Experimentación avanzada

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Una campaña se analiza por tienda, se monitorea varias veces y usa covariable preperiodo. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Unidad/interferencia

**Propósito.** Esta etapa existe para que unidad/interferencia sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **SRM**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar pruebas cuando hay métricas ruidosas, clusters, múltiples miradas o interferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Mde

**Propósito.** Esta etapa existe para que MDE sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **ICC**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar pruebas cuando hay métricas ruidosas, clusters, múltiples miradas o interferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Randomization

**Propósito.** Esta etapa existe para que randomization sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **carryover**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar pruebas cuando hay métricas ruidosas, clusters, múltiples miradas o interferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Variance reduction

**Propósito.** Esta etapa existe para que variance reduction sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **novelty**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar pruebas cuando hay métricas ruidosas, clusters, múltiples miradas o interferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Sequential plan

**Propósito.** Esta etapa existe para que sequential plan sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **peeking**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar pruebas cuando hay métricas ruidosas, clusters, múltiples miradas o interferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Cluster se

**Propósito.** Esta etapa existe para que cluster SE sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **multiple arms**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar pruebas cuando hay métricas ruidosas, clusters, múltiples miradas o interferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Guardrails

**Propósito.** Esta etapa existe para que guardrails sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **subgroup multiplicity**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar pruebas cuando hay métricas ruidosas, clusters, múltiples miradas o interferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Decision

**Propósito.** Esta etapa existe para que decision sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **SRM**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo diseñar pruebas cuando hay métricas ruidosas, clusters, múltiples miradas o interferencia?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| SRM | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar unidad/interferencia; comparar con baseline y registrar la causa |

| ICC | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar MDE; comparar con baseline y registrar la causa |

| carryover | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar randomization; comparar con baseline y registrar la causa |

| novelty | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar variance reduction; comparar con baseline y registrar la causa |

| peeking | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar sequential plan; comparar con baseline y registrar la causa |

| multiple arms | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar cluster SE; comparar con baseline y registrar la causa |

| subgroup multiplicity | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar guardrails; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,867 caracteres de código ejecutable. Los métodos visibles son: statsmodels. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Sequential testing: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Cluster randomization: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica CUPED: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica MDE: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Multiple variants: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Heterogeneous effects: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Interference: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Switchback: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **always-valid p-values:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **Bayesian experiments:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **bandits vs experiments:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **network experiments:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **geo experiments:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
