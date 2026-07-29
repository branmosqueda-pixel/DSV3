# Tratado técnico V3 — CI/CD para código y modelos

## Mecanismo profundo

CI verifica cada cambio en un entorno limpio; CD automatiza promoción bajo controles. Tests, lint, seguridad y build deben fallar rápido. Una pipeline verde solo demuestra las verificaciones codificadas, por lo que los checks deben representar riesgos reales.

## Supuestos y estructura del problema

### Continuous integration

Integra cambios frecuentemente y ejecuta validaciones en entorno limpio.

**Supuesto operativo.** La información que alimenta Continuous integration debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa non-reproducible builds. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Continuous delivery

Mantiene artefacto desplegable; deployment puede requerir aprobación.

**Supuesto operativo.** La información que alimenta Continuous delivery debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa flaky tests. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Workflow

Triggers, jobs y steps definen ejecución. Matrices prueban varias versiones.

**Supuesto operativo.** La información que alimenta Workflow debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa secret leakage. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Gates

Condiciones bloqueantes: tests, schema, métrica, seguridad, costo o fairness.

**Supuesto operativo.** La información que alimenta Gates debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa latest tags. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Artifact promotion

El mismo artefacto validado se promueve; reconstruir en cada ambiente rompe trazabilidad.

**Supuesto operativo.** La información que alimenta Artifact promotion debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa environment drift. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Secrets

Nunca se incluyen en repositorio/logs; se inyectan con almacenes y permisos mínimos.

**Supuesto operativo.** La información que alimenta Secrets debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa non-reproducible builds. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Rollback

Debe ser más rápido que reparar; conserva versión anterior y migraciones compatibles.

**Supuesto operativo.** La información que alimenta Rollback debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa flaky tests. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Caso numérico o computacional

Se genera un workflow YAML de GitHub Actions y se valida con PyYAML. Una política local combina cobertura, tests y métrica para decidir release. Convierte el caso en una tabla pequeña y calcula manualmente el baseline antes de ejecutar la implementación completa.

## Alternativas y trade-offs

- **SBOM:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **SLSA:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **progressive delivery:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **policy as code:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **retraining pipelines:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### non-reproducible builds
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### flaky tests
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### secret leakage
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### latest tags
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### environment drift
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.
