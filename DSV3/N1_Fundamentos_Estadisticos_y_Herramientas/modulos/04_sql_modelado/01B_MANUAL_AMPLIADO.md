# Manual ampliado V3 — SQL analítico y modelado relacional

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Ventas, clientes, productos y tiendas deben combinarse para responder rankings mensuales sin inflar importes. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Definir grano

**Propósito.** Esta etapa existe para que definir grano sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **COUNT(*) frente a COUNT(DISTINCT clave)**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo consultar datos al grano correcto sin duplicar métricas ni crear joins ambiguos?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Revisar claves

**Propósito.** Esta etapa existe para que revisar claves sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **sumas antes y después de joins**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo consultar datos al grano correcto sin duplicar métricas ni crear joins ambiguos?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Crear consultas por capas

**Propósito.** Esta etapa existe para que crear consultas por capas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **filas sin match**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo consultar datos al grano correcto sin duplicar métricas ni crear joins ambiguos?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Validar joins

**Propósito.** Esta etapa existe para que validar joins sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **EXPLAIN QUERY PLAN**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo consultar datos al grano correcto sin duplicar métricas ni crear joins ambiguos?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Usar ventanas

**Propósito.** Esta etapa existe para que usar ventanas sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **COUNT(*) frente a COUNT(DISTINCT clave)**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo consultar datos al grano correcto sin duplicar métricas ni crear joins ambiguos?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Revisar plan y tiempos

**Propósito.** Esta etapa existe para que revisar plan y tiempos sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **sumas antes y después de joins**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo consultar datos al grano correcto sin duplicar métricas ni crear joins ambiguos?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| COUNT(*) frente a COUNT(DISTINCT clave) | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar definir grano; comparar con baseline y registrar la causa |

| sumas antes y después de joins | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar revisar claves; comparar con baseline y registrar la causa |

| filas sin match | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar crear consultas por capas; comparar con baseline y registrar la causa |

| EXPLAIN QUERY PLAN | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar validar joins; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,588 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: sql_query_plan.csv, sql_top_stores_month.csv. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Modelo relacional: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Cardinalidad de joins: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Agregación: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica CTE y subconsultas: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Funciones de ventana: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Plan de ejecución: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **índices compuestos:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **particionamiento:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **SCD:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **modelos estrella:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **transacciones y aislamiento:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
