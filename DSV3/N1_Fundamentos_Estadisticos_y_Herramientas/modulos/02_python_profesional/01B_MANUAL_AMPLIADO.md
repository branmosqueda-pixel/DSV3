# Manual ampliado V3 — Python profesional para análisis

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Un notebook mezcla lectura, limpieza, cálculos y exportación en una sola celda; un cambio pequeño rompe todo y nadie sabe qué parte probar. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Crear funciones pequeñas

**Propósito.** Esta etapa existe para que crear funciones pequeñas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **pasar un DataFrame sin columnas requeridas**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo pasar de un script que funciona una vez a código legible, comprobable y mantenible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Usar dataclass para configuración

**Propósito.** Esta etapa existe para que usar dataclass para configuración sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **usar una lista vacía**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo pasar de un script que funciona una vez a código legible, comprobable y mantenible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Separar i/o de lógica

**Propósito.** Esta etapa existe para que separar I/O de lógica sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **comprobar que la función no modifica el argumento**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo pasar de un script que funciona una vez a código legible, comprobable y mantenible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Documentar entradas y salidas

**Propósito.** Esta etapa existe para que documentar entradas y salidas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **ejecutar pytest desde la raíz**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo pasar de un script que funciona una vez a código legible, comprobable y mantenible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Usar logging

**Propósito.** Esta etapa existe para que usar logging sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **pasar un DataFrame sin columnas requeridas**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo pasar de un script que funciona una vez a código legible, comprobable y mantenible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Probar casos normales y adversos

**Propósito.** Esta etapa existe para que probar casos normales y adversos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **usar una lista vacía**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo pasar de un script que funciona una vez a código legible, comprobable y mantenible?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| pasar un DataFrame sin columnas requeridas | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar crear funciones pequeñas; comparar con baseline y registrar la causa |

| usar una lista vacía | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar usar dataclass para configuración; comparar con baseline y registrar la causa |

| comprobar que la función no modifica el argumento | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar separar I/O de lógica; comparar con baseline y registrar la causa |

| ejecutar pytest desde la raíz | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar documentar entradas y salidas; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 2,251 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: python_professional_top_products.csv. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Responsabilidad única: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Contratos: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Estado y efectos secundarios: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Excepciones: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Logging: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Pruebas: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **protocols y generics:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **property-based testing:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **profiling:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **gestión de configuración:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **arquitectura de paquetes:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
