# Manual ampliado V3 — Gobernanza, seguridad y riesgo de modelos

## Preparación del trabajo

Lee la pregunta central y escribe un contrato de una página. Usa el dataset o artefacto indicado por el módulo. El caso conductor es: Un modelo usa datos de clientes y puede influir en decisiones sensibles. Define rutas relativas, semilla, versión de dependencias, nombre de salida y criterio de éxito antes de ejecutar.

## Procedimiento operativo

### Paso 1. Inventario

**Propósito.** Esta etapa existe para que inventario sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **PII in logs**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo asignar responsabilidad, controlar acceso y limitar usos dañinos durante el ciclo de vida?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 2. Clasificación

**Propósito.** Esta etapa existe para que clasificación sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **overbroad roles**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo asignar responsabilidad, controlar acceso y limitar usos dañinos durante el ciclo de vida?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 3. Dpia/impact

**Propósito.** Esta etapa existe para que DPIA/impact sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **unowned risk**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo asignar responsabilidad, controlar acceso y limitar usos dañinos durante el ciclo de vida?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 4. Threat model

**Propósito.** Esta etapa existe para que threat model sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **stale approval**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo asignar responsabilidad, controlar acceso y limitar usos dañinos durante el ciclo de vida?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 5. Controls

**Propósito.** Esta etapa existe para que controls sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **missing lineage**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo asignar responsabilidad, controlar acceso y limitar usos dañinos durante el ciclo de vida?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 6. Model card

**Propósito.** Esta etapa existe para que model card sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **incident drills**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo asignar responsabilidad, controlar acceso y limitar usos dañinos durante el ciclo de vida?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 7. Approval

**Propósito.** Esta etapa existe para que approval sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **PII in logs**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo asignar responsabilidad, controlar acceso y limitar usos dañinos durante el ciclo de vida?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 8. Audit

**Propósito.** Esta etapa existe para que audit sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **overbroad roles**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo asignar responsabilidad, controlar acceso y limitar usos dañinos durante el ciclo de vida?”. Si no cambia la decisión, considera si la complejidad aporta valor.

### Paso 9. Retirement

**Propósito.** Esta etapa existe para que retirement sea revisable y no quede implícito dentro de una celda extensa. Describe la entrada, la transformación o decisión y la salida esperada.

**Evidencia.** Conserva código, parámetros, conteos y el resultado de **unowned risk**. Añade una aserción o prueba que falle cuando el contrato se viola.

**Interpretación.** Explica cómo este paso cambia la respuesta a “¿Cómo asignar responsabilidad, controlar acceso y limitar usos dañinos durante el ciclo de vida?”. Si no cambia la decisión, considera si la complejidad aporta valor.

## Matriz de diagnóstico

| Diagnóstico | Qué comprobar | Señal de alerta | Acción |
|---|---|---|---|

| PII in logs | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar inventario; comparar con baseline y registrar la causa |

| overbroad roles | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar clasificación; comparar con baseline y registrar la causa |

| unowned risk | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar DPIA/impact; comparar con baseline y registrar la causa |

| stale approval | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar threat model; comparar con baseline y registrar la causa |

| missing lineage | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar controls; comparar con baseline y registrar la causa |

| incident drills | Valor, distribución o prueba reproducible | Resultado imposible, inestable o fuera del contrato | Revisar model card; comparar con baseline y registrar la causa |

## Revisión de código y resultados

El ejemplo contiene aproximadamente 1,887 caracteres de código ejecutable. Los métodos visibles son: lógica explícita sin una librería central. Los archivos producidos incluyen: governance_model_card.json, governance_risk_register.csv. Verifica que la solución oficial produzca la misma clase de evidencia, no necesariamente los mismos últimos decimales.

## Preguntas para revisión oral

- Explica Data classification: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Least privilege: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Threat modeling: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Model card: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Risk register: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Lineage y audit trail: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Security ML: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

- Explica Governance process: mecanismo, supuesto más frágil, diagnóstico y una situación donde no lo usarías.

## Extensiones posteriores

- **NIST AI RMF:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **ISO 27001/42001:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **privacy engineering:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **red teaming:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.

- **supply chain security:** estúdiala después de dominar el baseline; define qué hipótesis justificaría introducirla y qué costo añade.
