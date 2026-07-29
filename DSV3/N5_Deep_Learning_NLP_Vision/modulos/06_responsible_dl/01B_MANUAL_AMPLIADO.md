# Manual ampliado V3 — Deep Learning responsable

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Un modelo de riesgo puede comportarse distinto por región y cambiar ante pequeñas perturbaciones. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Impact assessment

**Propósito.** Esta etapa existe para que impact assessment sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **small n**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar daños, inequidades, robustez y uso indebido además de accuracy?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Grupos

**Propósito.** Esta etapa existe para que grupos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **proxy features**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar daños, inequidades, robustez y uso indebido además de accuracy?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Métricas

**Propósito.** Esta etapa existe para que métricas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **calibration by group**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar daños, inequidades, robustez y uso indebido además de accuracy?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Robustez

**Propósito.** Esta etapa existe para que robustez sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **OOD**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar daños, inequidades, robustez y uso indebido además de accuracy?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Documentación

**Propósito.** Esta etapa existe para que documentación sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **counterfactual tests**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar daños, inequidades, robustez y uso indebido además de accuracy?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Guardrails

**Propósito.** Esta etapa existe para que guardrails sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **appeals**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar daños, inequidades, robustez y uso indebido además de accuracy?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Monitoring

**Propósito.** Esta etapa existe para que monitoring sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **small n**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar daños, inequidades, robustez y uso indebido además de accuracy?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| small n | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar impact assessment; comparar con baseline y registrar la causa |

| proxy features | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar grupos; comparar con baseline y registrar la causa |

| calibration by group | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar métricas; comparar con baseline y registrar la causa |

| OOD | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar robustez; comparar con baseline y registrar la causa |

| counterfactual tests | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar documentación; comparar con baseline y registrar la causa |

| appeals | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar guardrails; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,979 caracteres de código ejecutable. Los métodos visibles son: RandomForestClassifier. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Intended use: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Subgroup performance: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Fairness criteria: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Robustez: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Explicabilidad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Privacy: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Human oversight: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **differential privacy:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **adversarial robustness:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **model unlearning:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **red teaming:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **algorithmic impact assessments:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
