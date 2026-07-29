# Manual ampliado V3 — Sistemas de recomendación

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Se generan recomendaciones de vinos a partir de historial implícito de compra. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Evento y tiempo

**Propósito.** Esta etapa existe para que evento y tiempo sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **leakage temporal**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo ordenar productos relevantes equilibrando precisión, cobertura y novedad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Baseline popularidad

**Propósito.** Esta etapa existe para que baseline popularidad sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **popularity bias**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo ordenar productos relevantes equilibrando precisión, cobertura y novedad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Candidate generation

**Propósito.** Esta etapa existe para que candidate generation sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **coverage**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo ordenar productos relevantes equilibrando precisión, cobertura y novedad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Ranking

**Propósito.** Esta etapa existe para que ranking sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **new users**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo ordenar productos relevantes equilibrando precisión, cobertura y novedad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Offline temporal

**Propósito.** Esta etapa existe para que offline temporal sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **feedback loops**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo ordenar productos relevantes equilibrando precisión, cobertura y novedad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Diversidad

**Propósito.** Esta etapa existe para que diversidad sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **inventory constraints**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo ordenar productos relevantes equilibrando precisión, cobertura y novedad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Experimento online

**Propósito.** Esta etapa existe para que experimento online sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **leakage temporal**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo ordenar productos relevantes equilibrando precisión, cobertura y novedad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| leakage temporal | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar evento y tiempo; comparar con baseline y registrar la causa |

| popularity bias | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar baseline popularidad; comparar con baseline y registrar la causa |

| coverage | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar candidate generation; comparar con baseline y registrar la causa |

| new users | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar ranking; comparar con baseline y registrar la causa |

| feedback loops | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar offline temporal; comparar con baseline y registrar la causa |

| inventory constraints | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar diversidad; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,623 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Feedback implícito: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Popularidad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Similitud item-item: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Matriz dispersa: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Evaluación temporal: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Ranking metrics: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Cold start: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **matrix factorization:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **two-tower:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **bandits:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **session-based:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **counterfactual evaluation:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
