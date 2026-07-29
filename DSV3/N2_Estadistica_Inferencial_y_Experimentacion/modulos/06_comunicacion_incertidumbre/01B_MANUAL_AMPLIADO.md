# Manual ampliado V3 — Comunicación de incertidumbre y decisión

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: El equipo quiere una respuesta binaria sobre una campaña, aunque el intervalo incluye escenarios con impacto diferente. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Audiencia y decisión

**Propósito.** Esta etapa existe para que audiencia y decisión sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **comparar visual con tabla**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo presentar resultados de forma que una decisión incorpore magnitud, incertidumbre y límites?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Magnitud

**Propósito.** Esta etapa existe para que magnitud sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **escenarios pesimista/base/optimista**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo presentar resultados de forma que una decisión incorpore magnitud, incertidumbre y límites?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Incertidumbre

**Propósito.** Esta etapa existe para que incertidumbre sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **sensibilidad a costo**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo presentar resultados de forma que una decisión incorpore magnitud, incertidumbre y límites?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Escenarios

**Propósito.** Esta etapa existe para que escenarios sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **revisión por audiencia no técnica**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo presentar resultados de forma que una decisión incorpore magnitud, incertidumbre y límites?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Limitación

**Propósito.** Esta etapa existe para que limitación sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **no ocultar denominadores**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo presentar resultados de forma que una decisión incorpore magnitud, incertidumbre y límites?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Acción y trigger

**Propósito.** Esta etapa existe para que acción y trigger sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **comparar visual con tabla**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo presentar resultados de forma que una decisión incorpore magnitud, incertidumbre y límites?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| comparar visual con tabla | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar audiencia y decisión; comparar con baseline y registrar la causa |

| escenarios pesimista/base/optimista | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar magnitud; comparar con baseline y registrar la causa |

| sensibilidad a costo | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar incertidumbre; comparar con baseline y registrar la causa |

| revisión por audiencia no técnica | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar escenarios; comparar con baseline y registrar la causa |

| no ocultar denominadores | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar limitación; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,880 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: decision_uncertainty.json, uncertainty_effect.png. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Estimación puntual: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Intervalo: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Distribución predictiva: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Calibración verbal: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Decisión bajo pérdida: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Visualización honesta: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **value of information:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **fan charts:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **calibrated forecasts:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **risk communication:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **decision curves:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
