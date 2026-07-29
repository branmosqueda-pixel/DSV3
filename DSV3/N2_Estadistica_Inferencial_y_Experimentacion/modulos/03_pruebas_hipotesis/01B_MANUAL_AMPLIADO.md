# Manual ampliado V3 — Pruebas de hipótesis y tamaño de efecto

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Dos variantes de campaña presentan medias distintas; se debe separar magnitud, ruido, supuestos y multiplicidad. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Definir estimando

**Propósito.** Esta etapa existe para que definir estimando sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **gráficos de distribución**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar evidencia contra una hipótesis sin reducir la decisión a p < 0.05?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Fijar α antes

**Propósito.** Esta etapa existe para que fijar α antes sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **outliers**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar evidencia contra una hipótesis sin reducir la decisión a p < 0.05?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Inspeccionar supuestos

**Propósito.** Esta etapa existe para que inspeccionar supuestos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **dependencia por usuario**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar evidencia contra una hipótesis sin reducir la decisión a p < 0.05?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Calcular efecto e intervalo

**Propósito.** Esta etapa existe para que calcular efecto e intervalo sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **prueba de sensibilidad**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar evidencia contra una hipótesis sin reducir la decisión a p < 0.05?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Hacer prueba robusta

**Propósito.** Esta etapa existe para que hacer prueba robusta sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **intervalos**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar evidencia contra una hipótesis sin reducir la decisión a p < 0.05?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Ajustar multiplicidad

**Propósito.** Esta etapa existe para que ajustar multiplicidad sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **subgrupos preespecificados**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar evidencia contra una hipótesis sin reducir la decisión a p < 0.05?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Decidir con costo

**Propósito.** Esta etapa existe para que decidir con costo sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **gráficos de distribución**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo evaluar evidencia contra una hipótesis sin reducir la decisión a p < 0.05?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| gráficos de distribución | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar definir estimando; comparar con baseline y registrar la causa |

| outliers | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar fijar α antes; comparar con baseline y registrar la causa |

| dependencia por usuario | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar inspeccionar supuestos; comparar con baseline y registrar la causa |

| prueba de sensibilidad | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar calcular efecto e intervalo; comparar con baseline y registrar la causa |

| intervalos | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar hacer prueba robusta; comparar con baseline y registrar la causa |

| subgrupos preespecificados | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar ajustar multiplicidad; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,701 caracteres de código ejecutable. Los métodos visibles son: statsmodels. Los archivos producidos incluyen: salidas mostradas o artefactos creados por el notebook. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Hipótesis nula: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica p-valor: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Errores I y II: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Welch: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Pruebas no paramétricas: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Tamaño de efecto: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Múltiples pruebas: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **permutation tests:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **equivalence tests:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **Bayesian testing:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **false sign rate:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **selective inference:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
