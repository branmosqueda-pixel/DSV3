# Manual ampliado V3 — Inferencia causal aplicada

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Clientes con mayor engagement reciben campaña con más frecuencia; una comparación cruda confunde selección con efecto. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Pregunta causal

**Propósito.** Esta etapa existe para que pregunta causal sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **love plot**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué habría ocurrido con las mismas unidades si la intervención hubiera sido diferente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Estimando

**Propósito.** Esta etapa existe para que estimando sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **propensity overlap**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué habría ocurrido con las mismas unidades si la intervención hubiera sido diferente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Dag

**Propósito.** Esta etapa existe para que DAG sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **effective sample size**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué habría ocurrido con las mismas unidades si la intervención hubiera sido diferente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Datos temporales

**Propósito.** Esta etapa existe para que datos temporales sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **placebo outcomes**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué habría ocurrido con las mismas unidades si la intervención hubiera sido diferente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Overlap

**Propósito.** Esta etapa existe para que overlap sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **negative controls**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué habría ocurrido con las mismas unidades si la intervención hubiera sido diferente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Balance

**Propósito.** Esta etapa existe para que balance sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **pretrends**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué habría ocurrido con las mismas unidades si la intervención hubiera sido diferente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Estimación

**Propósito.** Esta etapa existe para que estimación sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **love plot**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué habría ocurrido con las mismas unidades si la intervención hubiera sido diferente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Falsificación

**Propósito.** Esta etapa existe para que falsificación sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **propensity overlap**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué habría ocurrido con las mismas unidades si la intervención hubiera sido diferente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 9. Sensibilidad

**Propósito.** Esta etapa existe para que sensibilidad sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **effective sample size**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Qué habría ocurrido con las mismas unidades si la intervención hubiera sido diferente?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| love plot | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar pregunta causal; comparar con baseline y registrar la causa |

| propensity overlap | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar estimando; comparar con baseline y registrar la causa |

| effective sample size | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar DAG; comparar con baseline y registrar la causa |

| placebo outcomes | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar datos temporales; comparar con baseline y registrar la causa |

| negative controls | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar overlap; comparar con baseline y registrar la causa |

| pretrends | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar balance; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 2,996 caracteres de código ejecutable. Los métodos visibles son: LogisticRegression, statsmodels, WLS, OLS. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Resultados potenciales: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Estimando: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Confounding: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica DAG: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Ignorabilidad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Positividad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Propensity score: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica IPTW: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica DiD: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Sensibilidad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **doubly robust:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **TMLE:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **IV:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **RDD:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **synthetic controls:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **causal forests:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
