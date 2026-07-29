# Manual ampliado V3 — Regresión predictiva

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Se predice una variable continua con relaciones lineales y no lineales, comparando mediana, Ridge y bosque. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Baseline

**Propósito.** Esta etapa existe para que baseline sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **predicho vs real**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo predecir un resultado continuo y analizar errores relevantes para la decisión?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Split

**Propósito.** Esta etapa existe para que split sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **residual por rango**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo predecir un resultado continuo y analizar errores relevantes para la decisión?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Pipeline

**Propósito.** Esta etapa existe para que pipeline sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **estabilidad de semillas**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo predecir un resultado continuo y analizar errores relevantes para la decisión?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Métricas complementarias

**Propósito.** Esta etapa existe para que métricas complementarias sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **extrapolación**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo predecir un resultado continuo y analizar errores relevantes para la decisión?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Residuales

**Propósito.** Esta etapa existe para que residuales sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **error por segmento**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo predecir un resultado continuo y analizar errores relevantes para la decisión?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Segmentos

**Propósito.** Esta etapa existe para que segmentos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **predicho vs real**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo predecir un resultado continuo y analizar errores relevantes para la decisión?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Intervalos o cuantiles

**Propósito.** Esta etapa existe para que intervalos o cuantiles sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **residual por rango**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo predecir un resultado continuo y analizar errores relevantes para la decisión?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| predicho vs real | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar baseline; comparar con baseline y registrar la causa |

| residual por rango | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar split; comparar con baseline y registrar la causa |

| estabilidad de semillas | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar pipeline; comparar con baseline y registrar la causa |

| extrapolación | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar métricas complementarias; comparar con baseline y registrar la causa |

| error por segmento | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar residuales; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,662 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Pérdidas: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Baseline de mediana: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Sesgo-varianza: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Regularización: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica No linealidad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Análisis de residuales: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **quantile regression:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **prediction intervals:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **Tweedie:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **monotonic constraints:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **conformal prediction:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
