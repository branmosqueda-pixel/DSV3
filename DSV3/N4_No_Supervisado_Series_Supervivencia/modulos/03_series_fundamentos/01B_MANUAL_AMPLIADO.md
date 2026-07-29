# Manual ampliado V3 — Fundamentos de series de tiempo

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Ventas diarias contienen tendencia, patrón semanal, festivos y ruido. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Frecuencia

**Propósito.** Esta etapa existe para que frecuencia sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **huecos**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo describir dependencia temporal antes de pronosticar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Huecos

**Propósito.** Esta etapa existe para que huecos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **cambio de zona**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo describir dependencia temporal antes de pronosticar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Gráfica

**Propósito.** Esta etapa existe para que gráfica sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **outliers temporales**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo describir dependencia temporal antes de pronosticar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Descomposición

**Propósito.** Esta etapa existe para que descomposición sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **estacionalidad variable**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo describir dependencia temporal antes de pronosticar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Acf/pacf

**Propósito.** Esta etapa existe para que ACF/PACF sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **breaks estructurales**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo describir dependencia temporal antes de pronosticar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Transformaciones

**Propósito.** Esta etapa existe para que transformaciones sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **huecos**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo describir dependencia temporal antes de pronosticar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Eventos de calendario

**Propósito.** Esta etapa existe para que eventos de calendario sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **cambio de zona**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo describir dependencia temporal antes de pronosticar?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| huecos | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar frecuencia; comparar con baseline y registrar la causa |

| cambio de zona | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar huecos; comparar con baseline y registrar la causa |

| outliers temporales | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar gráfica; comparar con baseline y registrar la causa |

| estacionalidad variable | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar descomposición; comparar con baseline y registrar la causa |

| breaks estructurales | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar ACF/PACF; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,343 caracteres de código ejecutable. Los métodos visibles son: statsmodels. Los archivos producidos incluyen: series_decomposition.png. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Índice temporal: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Tendencia: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Estacionalidad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Autocorrelación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Estacionariedad: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Descomposición: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **STL:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **Box-Cox:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **spectral analysis:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **state space:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **multiple seasonalities:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
