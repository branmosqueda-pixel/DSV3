# Manual ampliado V3 — Portafolio técnico e entrevistas

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Un proyecto debe ser comprensible por recruiter, hiring manager y revisor técnico. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Seleccionar proyectos

**Propósito.** Esta etapa existe para que seleccionar proyectos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **cannot reproduce**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo demostrar criterio, impacto y profundidad en lugar de exhibir notebooks aislados?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Sanitizar datos

**Propósito.** Esta etapa existe para que sanitizar datos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **no baseline**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo demostrar criterio, impacto y profundidad en lugar de exhibir notebooks aislados?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Readme

**Propósito.** Esta etapa existe para que README sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **metric without decision**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo demostrar criterio, impacto y profundidad en lugar de exhibir notebooks aislados?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Arquitectura

**Propósito.** Esta etapa existe para que arquitectura sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **leaked data**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo demostrar criterio, impacto y profundidad en lugar de exhibir notebooks aislados?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Tests

**Propósito.** Esta etapa existe para que tests sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **inflated claims**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo demostrar criterio, impacto y profundidad en lugar de exhibir notebooks aislados?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Results

**Propósito.** Esta etapa existe para que results sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **no failure story**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo demostrar criterio, impacto y profundidad en lugar de exhibir notebooks aislados?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Star

**Propósito.** Esta etapa existe para que STAR sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **cannot reproduce**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo demostrar criterio, impacto y profundidad en lugar de exhibir notebooks aislados?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Mock interview

**Propósito.** Esta etapa existe para que mock interview sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **no baseline**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo demostrar criterio, impacto y profundidad en lugar de exhibir notebooks aislados?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| cannot reproduce | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar seleccionar proyectos; comparar con baseline y registrar la causa |

| no baseline | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar sanitizar datos; comparar con baseline y registrar la causa |

| metric without decision | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar README; comparar con baseline y registrar la causa |

| leaked data | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar arquitectura; comparar con baseline y registrar la causa |

| inflated claims | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar tests; comparar con baseline y registrar la causa |

| no failure story | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar results; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,724 caracteres de código ejecutable. Los métodos visibles son: pytest. Los archivos producidos incluyen: portfolio_star_story.json. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Evidence hierarchy: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Narrativa: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica README: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica STAR: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Deep dive: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Trade-offs: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Impact evidence: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Repository hygiene: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **system design interviews:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **causal case studies:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **executive presentation:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **open source contribution:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **negotiation evidence:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
