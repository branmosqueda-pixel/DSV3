# Manual ampliado V3 — Regresión para inferencia

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: El gasto posterior se relaciona con campaña, engagement e ingreso; los grupos no son aleatorios. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Dag o lógica de variables

**Propósito.** Esta etapa existe para que DAG o lógica de variables sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **residual vs fitted**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo estimar asociaciones ajustadas y cuantificar su incertidumbre sin confundirlas con causalidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Forma funcional

**Propósito.** Esta etapa existe para que forma funcional sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **QQ plot**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo estimar asociaciones ajustadas y cuantificar su incertidumbre sin confundirlas con causalidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Ajuste

**Propósito.** Esta etapa existe para que ajuste sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **Breusch-Pagan**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo estimar asociaciones ajustadas y cuantificar su incertidumbre sin confundirlas con causalidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Intervalos

**Propósito.** Esta etapa existe para que intervalos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **VIF**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo estimar asociaciones ajustadas y cuantificar su incertidumbre sin confundirlas con causalidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Residuales

**Propósito.** Esta etapa existe para que residuales sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **Cook**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo estimar asociaciones ajustadas y cuantificar su incertidumbre sin confundirlas con causalidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Influencia

**Propósito.** Esta etapa existe para que influencia sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **errores por clusters**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo estimar asociaciones ajustadas y cuantificar su incertidumbre sin confundirlas con causalidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Sensibilidad

**Propósito.** Esta etapa existe para que sensibilidad sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **residual vs fitted**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo estimar asociaciones ajustadas y cuantificar su incertidumbre sin confundirlas con causalidad?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| residual vs fitted | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar DAG o lógica de variables; comparar con baseline y registrar la causa |

| QQ plot | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar forma funcional; comparar con baseline y registrar la causa |

| Breusch-Pagan | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar ajuste; comparar con baseline y registrar la causa |

| VIF | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar intervalos; comparar con baseline y registrar la causa |

| Cook | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar residuales; comparar con baseline y registrar la causa |

| errores por clusters | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar influencia; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,471 caracteres de código ejecutable. Los métodos visibles son: statsmodels, OLS. Los archivos producidos incluyen: regression_diagnostics.csv. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Especificación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Coeficiente: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Residuos: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Errores robustos: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Multicolinealidad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Influencia: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **GLM:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **splines:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **regularización inferencial:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **mixed models:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **quantile regression:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
