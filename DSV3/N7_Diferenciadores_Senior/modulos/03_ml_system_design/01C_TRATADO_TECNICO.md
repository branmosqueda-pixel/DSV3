# Tratado técnico V3 — Diseño de sistemas de Machine Learning

## Mecanismo profundo

Un modelo útil forma parte de un sistema con fuentes, features, servicio, política y feedback. Los requisitos de latencia, disponibilidad y volumen determinan batch u online. El diseño debe incluir fallos, capacidad, consistencia train-serving, rollback y observabilidad.

## Supuestos y estructura del problema

### Requirements

Funcionales y no funcionales: calidad, latencia, throughput, disponibilidad, costo, privacidad y frescura.

**Supuesto operativo.** La información que alimenta Requirements debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa load test. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Batch vs online

Batch favorece eficiencia y consistencia; online reduce demora y aumenta dependencias.

**Supuesto operativo.** La información que alimenta Batch vs online debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa dependency chaos. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Feature architecture

Features online/offline deben compartir definiciones point-in-time para evitar skew.

**Supuesto operativo.** La información que alimenta Feature architecture debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa stale features. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Serving

Modelo embebido, microservicio o managed endpoint cambian escalamiento y acoplamiento.

**Supuesto operativo.** La información que alimenta Serving debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa schema change. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Decision layer

El modelo produce score; reglas, restricciones y capacidad producen acción.

**Supuesto operativo.** La información que alimenta Decision layer debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa fallback quality. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Reliability

Timeouts, retries, circuit breakers, fallbacks y idempotency limitan cascadas.

**Supuesto operativo.** La información que alimenta Reliability debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa cost model. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Capacity

RPS, latencia y utilización determinan concurrencia e instancias; se valida con load tests.

**Supuesto operativo.** La información que alimenta Capacity debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa load test. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### FMEA

Severidad, probabilidad y detectabilidad priorizan modos de falla y controles.

**Supuesto operativo.** La información que alimenta FMEA debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa dependency chaos. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Observability

Trazas conectan solicitud, features, versión, decisión y resultado sin exponer PII.

**Supuesto operativo.** La información que alimenta Observability debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa stale features. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### Dimensionamiento simple.

$$
N\ge\left\lceil\frac{RPS}{capacidad_{instancia}\times utilizacion_{objetivo}}\right\rceil
$$

Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Prioridad FMEA, usada como heurística.

$$
RPN=Severidad\times Probabilidad\times Detectabilidad
$$

Comprueba que el resultado permanezca entre 0 y 1 y que los eventos condicionantes tengan probabilidad positiva. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

Un endpoint recibe 120 solicitudes/s en pico y cada réplica procesa de forma sostenible 35 solicitudes/s al 60% de CPU. La capacidad mínima teórica es $\lceil120/35\rceil=4$ réplicas; para tolerar la pérdida de una réplica y conservar margen se requieren al menos cinco o seis. Este cálculo debe combinarse con p95, cold starts, límites de memoria y política de autoscaling.

## Alternativas y trade-offs

- **streaming:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **feature stores:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **Kubernetes:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **multi-model serving:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **edge ML:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **event-driven systems:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### load test
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### dependency chaos
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### stale features
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### schema change
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### fallback quality
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### cost model
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

## De modelo a sistema

El modelo es un componente. El sistema incluye captura de evento, validación, features, modelo, política, integración, feedback y monitoreo. Un diseño empieza por SLO: p95, disponibilidad, frescura y calidad. Sin SLO no puedes elegir batch, online ni capacidad.

## Cálculo de capacidad

Si una instancia procesa 18 RPS a saturación y quieres 60% de utilización para absorber picos, capacidad segura es 10.8 RPS. Para 40 RPS necesitas ceil(40/10.8)=4 instancias. Este cálculo ignora distribución de latencia, colas y autoscaling delay; se valida con load test.

La ley de Little $L=\lambda W$ relaciona número promedio en sistema, tasa y tiempo. Con 40 RPS y 0.1 s, concurrencia media es 4. Picos y p95 requieren margen. La suma de p95 de componentes no es exactamente p95 total si variables se correlacionan, pero sirve para presupuesto inicial.

## Consistencia de features

Training-serving skew ocurre cuando definición, datos o tiempo difieren. Una feature store no lo elimina si las consultas no son point-in-time. Conserva timestamp de evento, timestamp de disponibilidad y versión de transformación. Para fallback, define si usar valor cacheado, default o rechazar; cada opción cambia calidad.

## Patrones de resiliencia

Timeout limita recursos; retry con backoff atiende fallas transitorias; circuit breaker deja de llamar dependencia enferma; bulkhead aísla pools; fallback preserva servicio degradado. Cada patrón puede ocultar problemas si no se monitorea. Un fallback debe tener métrica de uso y calidad.

## Despliegues

Shadow ejecuta nueva versión sin afectar decisión. Canary afecta pequeña fracción y requiere comparación online. Blue-green mantiene dos entornos y cambia tráfico. Rollback debe incluir modelo, features, esquema y policy; retroceder solo modelo puede ser incompatible.

## FMEA y seguridad

FMEA prioriza, pero RPN puede ocultar riesgos de severidad extrema con baja probabilidad. Añade riesgos no tolerables. Threat model considera spoofing, tampering, repudiation, disclosure, denial y elevation. El diagrama debe marcar fronteras de confianza y datos sensibles.

