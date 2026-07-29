# Tratado técnico V3 — APIs de inferencia con FastAPI y Docker

## Mecanismo profundo

Una API de inferencia es un contrato de red. Debe validar inputs, cargar el modelo una vez, distinguir liveness de readiness y versionar respuesta. Docker empaqueta runtime, pero no elimina secretos, observabilidad, límites de recursos ni estrategia de despliegue.

## Supuestos y estructura del problema

### Contrato HTTP

Método, ruta, esquema, status y errores forman API. Cambiar nombres puede romper clientes.

**Supuesto operativo.** La información que alimenta Contrato HTTP debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa model load count. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Pydantic

Valida tipos y rangos antes de inferencia; la validación semántica puede requerir reglas adicionales.

**Supuesto operativo.** La información que alimenta Pydantic debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa invalid payload. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Lifespan

Carga recursos una vez al iniciar y libera al cerrar. Reduce latencia y memoria repetida.

**Supuesto operativo.** La información que alimenta Lifespan debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa missing artifact. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Health vs readiness

Health indica proceso vivo; readiness confirma dependencias y modelo disponibles.

**Supuesto operativo.** La información que alimenta Health vs readiness debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa concurrent requests. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Idempotencia y request ID

Predicciones no deberían alterar estado; request ID permite rastreo sin registrar payload sensible.

**Supuesto operativo.** La información que alimenta Idempotencia y request ID debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa large batch. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Docker image

Empaqueta runtime y aplicación. Usuario no root, imagen pequeña y dependencias fijadas reducen riesgo.

**Supuesto operativo.** La información que alimenta Docker image debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa timeout. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Latencia

Se analiza distribución p50/p95/p99 y throughput, no solo promedio.

**Supuesto operativo.** La información que alimenta Latencia debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa container scan. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Fallos

Timeout, modelo faltante, entrada inválida y lote grande deben tener respuesta explícita.

**Supuesto operativo.** La información que alimenta Fallos debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa model load count. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### Descomposición de latencia.

$$
L_{total}=L_{red}+L_{validacion}+L_{features}+L_{modelo}+L_{serializacion}
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Ley de Little aproximada con unidades consistentes.

$$
concurrency\approx throughput\times latency
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

Con 50 solicitudes por segundo y latencia promedio de 80 ms, la concurrencia media aproximada por la ley de Little es $L=\lambda W=50\times0.08=4$ solicitudes. Diseñar para solo cuatro workers sería frágil porque p95, ráfagas y tiempo de serialización elevan la cola. Si el SLA exige p95 menor a 200 ms, mide separadamente validación, preprocesamiento, inferencia y respuesta; optimizar únicamente `.predict_proba()` no garantiza el SLA HTTP.

## Alternativas y trade-offs

- **async I/O:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **batching:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **gRPC:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **Kubernetes probes:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **canary deployment:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **auth and rate limiting:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### model load count
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### invalid payload
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### missing artifact
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### concurrent requests
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### large batch
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### timeout
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### container scan
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

## Ciclo de vida de una solicitud

Una solicitud atraviesa red, servidor ASGI, middleware, validación Pydantic, transformación, inferencia, política y serialización. Cada etapa puede fallar y debe devolver un status coherente. `422` representa payload que no cumple esquema; `503` indica servicio vivo pero no listo; `500` debe reservarse para fallas no manejadas y disparar telemetría.

El modelo se carga en lifespan, no en `/predict`. Cargar por request añade I/O, multiplica memoria y crea latencia variable. El estado debe ser de solo lectura durante inferencia o protegerse ante concurrencia. Si el pipeline usa objetos no thread-safe, se prueba bajo carga o se aísla por worker.

## Contratos y compatibilidad

El esquema Pydantic expresa tipos, rangos y campos obligatorios. Añadir un campo opcional suele ser compatible; renombrar o cambiar significado rompe clientes aunque el endpoint siga respondiendo. Versiona la API cuando cambie el contrato semántico. La versión del modelo puede cambiar sin cambiar API, pero debe aparecer en respuesta o headers de trazabilidad.

No registres el payload completo por comodidad. Loggea request ID, versión, latencia, status y campos permitidos. Las features sensibles pueden requerir hashing o no registrarse. Un request ID aceptado del cliente debe validarse para evitar inyección en logs.

## Docker por capas

Dockerfile crea capas. Copiar requirements antes de código permite reutilizar cache de dependencias. `python:3.11-slim` reduce superficie, pero librerías nativas pueden requerir compiladores durante build. Puedes usar multi-stage: compilar wheels en una etapa y copiar solo runtime.

`USER appuser` limita daño si el proceso es comprometido. La imagen no debe contener credenciales, datos de entrenamiento ni archivos Git. `.dockerignore` evita contexto innecesario. Fijar versiones exactas mejora repetibilidad, pero exige proceso de actualización de seguridad.

## Pruebas

TestClient cubre contrato sin abrir puerto: health, ready, version, predict válido, rangos inválidos y modelo ausente. Además prueba consistencia con predicción offline: el mismo payload debe producir la misma probabilidad dentro de tolerancia. Una prueba de carga mide warm-up por separado y reporta p50/p95/p99. El promedio oculta colas.

Para lote, limita número de filas y tamaño de cuerpo. Timeout y cancelación deben propagarse. Retrys automáticos solo son seguros para operaciones idempotentes; predicción suele ser idempotente, pero registrar una decisión en el mismo endpoint puede no serlo.

## Despliegue seguro

Health no debe depender de recursos caros; readiness sí verifica modelo y dependencias. En orquestadores, liveness reinicia procesos bloqueados y readiness retira tráfico. Usa graceful shutdown para terminar solicitudes activas. Canary envía una fracción a nueva versión y compara errores, latencia y distribución antes de ampliar.

La autenticación, TLS, rate limiting y límites de recursos no aparecen en el ejemplo mínimo, pero son obligatorios según exposición. El model server debe aplicar validación de esquema y también validación de dominio para valores técnicamente válidos pero implausibles.

