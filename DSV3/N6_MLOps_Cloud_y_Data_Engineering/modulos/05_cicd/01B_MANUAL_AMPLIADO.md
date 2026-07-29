# Manual ampliado V3 — CI/CD para código y modelos

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Cada pull request debe pasar tests, lint, cobertura, seguridad y umbral mínimo de modelo. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Trigger

**Propósito.** Esta etapa existe para que trigger sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **non-reproducible builds**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo impedir que cambios defectuosos lleguen a producción y automatizar entregas auditables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Setup

**Propósito.** Esta etapa existe para que setup sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **flaky tests**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo impedir que cambios defectuosos lleguen a producción y automatizar entregas auditables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Cache

**Propósito.** Esta etapa existe para que cache sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **secret leakage**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo impedir que cambios defectuosos lleguen a producción y automatizar entregas auditables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Install

**Propósito.** Esta etapa existe para que install sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **latest tags**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo impedir que cambios defectuosos lleguen a producción y automatizar entregas auditables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Lint/types

**Propósito.** Esta etapa existe para que lint/types sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **environment drift**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo impedir que cambios defectuosos lleguen a producción y automatizar entregas auditables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Tests

**Propósito.** Esta etapa existe para que tests sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **non-reproducible builds**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo impedir que cambios defectuosos lleguen a producción y automatizar entregas auditables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Model checks

**Propósito.** Esta etapa existe para que model checks sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **flaky tests**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo impedir que cambios defectuosos lleguen a producción y automatizar entregas auditables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Build artifact

**Propósito.** Esta etapa existe para que build artifact sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **secret leakage**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo impedir que cambios defectuosos lleguen a producción y automatizar entregas auditables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 9. Scan

**Propósito.** Esta etapa existe para que scan sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **latest tags**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo impedir que cambios defectuosos lleguen a producción y automatizar entregas auditables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 10. Promote

**Propósito.** Esta etapa existe para que promote sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **environment drift**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo impedir que cambios defectuosos lleguen a producción y automatizar entregas auditables?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| non-reproducible builds | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar trigger; comparar con baseline y registrar la causa |

| flaky tests | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar setup; comparar con baseline y registrar la causa |

| secret leakage | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar cache; comparar con baseline y registrar la causa |

| latest tags | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar install; comparar con baseline y registrar la causa |

| environment drift | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar lint/types; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,573 caracteres de código ejecutable. Los métodos visibles son: pytest. Los archivos producidos incluyen: ci_demo. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Continuous integration: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Continuous delivery: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Workflow: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Gates: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Artifact promotion: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Secrets: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Rollback: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **SBOM:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **SLSA:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **progressive delivery:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **policy as code:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **retraining pipelines:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
