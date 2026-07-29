# Manual ampliado V3 — NumPy, pandas y calidad de datos

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: El archivo transaccional contiene fechas imposibles, precios no numéricos, identificadores repetidos y descuentos fuera de rango. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Perfil inicial

**Propósito.** Esta etapa existe para que perfil inicial sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **verificar unicidad de ID**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo transformar datos sin ocultar pérdida, coerciones o duplicados?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Contrato por columna

**Propósito.** Esta etapa existe para que contrato por columna sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **comparar suma monetaria antes y después**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo transformar datos sin ocultar pérdida, coerciones o duplicados?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Conversión explícita

**Propósito.** Esta etapa existe para que conversión explícita sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **inspeccionar coerciones a nulo**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo transformar datos sin ocultar pérdida, coerciones o duplicados?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Validaciones vectorizadas

**Propósito.** Esta etapa existe para que validaciones vectorizadas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **probar valores frontera 0 y 1 en descuentos**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo transformar datos sin ocultar pérdida, coerciones o duplicados?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Tabla de rechazados

**Propósito.** Esta etapa existe para que tabla de rechazados sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **verificar unicidad de ID**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo transformar datos sin ocultar pérdida, coerciones o duplicados?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Reconciliación de conteos y sumas

**Propósito.** Esta etapa existe para que reconciliación de conteos y sumas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **comparar suma monetaria antes y después**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo transformar datos sin ocultar pérdida, coerciones o duplicados?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| verificar unicidad de ID | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar perfil inicial; comparar con baseline y registrar la causa |

| comparar suma monetaria antes y después | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar contrato por columna; comparar con baseline y registrar la causa |

| inspeccionar coerciones a nulo | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar conversión explícita; comparar con baseline y registrar la causa |

| probar valores frontera 0 y 1 en descuentos | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar validaciones vectorizadas; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,928 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: transactions_accepted.csv, transactions_profile.csv, transactions_rejected.csv. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Vectorización: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Tipos y coerción: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Grano y clave: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Validez, completitud y consistencia: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Rechazados: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Alineación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **nullable dtypes:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **Arrow:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **pandera o Great Expectations:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **procesamiento por chunks:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **optimización de memoria:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
