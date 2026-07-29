# Manual ampliado V3 — Ingeniería de software para Data Science

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Una métrica usada en producción necesita paquete, contratos, tests y CI. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Layout src

**Propósito.** Esta etapa existe para que layout src sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **mutation of inputs**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo convertir lógica analítica en software confiable que otros puedan cambiar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Pyproject

**Propósito.** Esta etapa existe para que pyproject sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **flaky tests**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo convertir lógica analítica en software confiable que otros puedan cambiar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Tipos

**Propósito.** Esta etapa existe para que tipos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **hidden globals**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo convertir lógica analítica en software confiable que otros puedan cambiar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Tests

**Propósito.** Esta etapa existe para que tests sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **slow imports**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo convertir lógica analítica en software confiable que otros puedan cambiar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Logging

**Propósito.** Esta etapa existe para que logging sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **unhandled exceptions**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo convertir lógica analítica en software confiable que otros puedan cambiar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Lint

**Propósito.** Esta etapa existe para que lint sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **mutation of inputs**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo convertir lógica analítica en software confiable que otros puedan cambiar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Ci

**Propósito.** Esta etapa existe para que CI sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **flaky tests**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo convertir lógica analítica en software confiable que otros puedan cambiar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Versionado semántico

**Propósito.** Esta etapa existe para que versionado semántico sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **hidden globals**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo convertir lógica analítica en software confiable que otros puedan cambiar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| mutation of inputs | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar layout src; comparar con baseline y registrar la causa |

| flaky tests | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar pyproject; comparar con baseline y registrar la causa |

| hidden globals | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar tipos; comparar con baseline y registrar la causa |

| slow imports | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar tests; comparar con baseline y registrar la causa |

| unhandled exceptions | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar logging; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,804 caracteres de código ejecutable. Los métodos visibles son: pytest. Los archivos producidos incluyen: software_example. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Arquitectura por capas: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica API interna: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Testing pyramid: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Lint y formato: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Type checking: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Observabilidad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Dependency inversion: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **hexagonal architecture:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **property tests:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **contract tests:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **profiling:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **release automation:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
