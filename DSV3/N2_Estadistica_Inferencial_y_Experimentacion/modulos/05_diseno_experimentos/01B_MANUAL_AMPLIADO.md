# Manual ampliado V3 — Diseño y análisis de experimentos

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Una campaña A/B se asigna por usuario, pero tiendas, exposición y gasto previo afectan precisión. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Hipótesis y mde

**Propósito.** Esta etapa existe para que hipótesis y MDE sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **balance previo**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo atribuir cambios a una intervención mediante asignación y medición válidas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Unidad

**Propósito.** Esta etapa existe para que unidad sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **sample ratio mismatch**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo atribuir cambios a una intervención mediante asignación y medición válidas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Asignación

**Propósito.** Esta etapa existe para que asignación sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **exposición**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo atribuir cambios a una intervención mediante asignación y medición válidas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Instrumentación

**Propósito.** Esta etapa existe para que instrumentación sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **attrition**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo atribuir cambios a una intervención mediante asignación y medición válidas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Plan de análisis

**Propósito.** Esta etapa existe para que plan de análisis sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **interferencia**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo atribuir cambios a una intervención mediante asignación y medición válidas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Qa de balance

**Propósito.** Esta etapa existe para que QA de balance sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **peeking**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo atribuir cambios a una intervención mediante asignación y medición válidas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Estimación itt

**Propósito.** Esta etapa existe para que estimación ITT sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **balance previo**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo atribuir cambios a una intervención mediante asignación y medición válidas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Guardrails

**Propósito.** Esta etapa existe para que guardrails sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **sample ratio mismatch**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo atribuir cambios a una intervención mediante asignación y medición válidas?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| balance previo | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar hipótesis y MDE; comparar con baseline y registrar la causa |

| sample ratio mismatch | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar unidad; comparar con baseline y registrar la causa |

| exposición | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar asignación; comparar con baseline y registrar la causa |

| attrition | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar instrumentación; comparar con baseline y registrar la causa |

| interferencia | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar plan de análisis; comparar con baseline y registrar la causa |

| peeking | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar QA de balance; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,553 caracteres de código ejecutable. Los métodos visibles son: statsmodels. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Unidad de aleatorización: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Unidad de análisis: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica SUTVA e interferencia: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Potencia y MDE: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Intention-to-treat: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica CUPED: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Guardrails: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **cluster experiments:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **switchback:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **factorial:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **sequential designs:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **heterogeneous effects:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
