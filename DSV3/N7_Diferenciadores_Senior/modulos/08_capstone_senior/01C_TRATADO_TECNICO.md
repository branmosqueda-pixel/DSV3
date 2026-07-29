# Tratado técnico V3 — Capstone senior: producto de datos end-to-end

## Mecanismo profundo

El capstone integra discovery, contrato, baseline, modelado, política, artefacto, monitoreo y gobierno. Su estándar no es la métrica máxima, sino una defensa coherente bajo preguntas adversariales. Debe mostrar qué se decidió, qué evidencia lo respalda y cómo se operaría de forma segura.

## Supuestos y estructura del problema

### Discovery

Define usuario, decisión, proceso actual, restricciones, riesgos y si ML es necesario.

**Supuesto operativo.** La información que alimenta Discovery debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa reproducibility audit. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Data contract

Grano, tiempo, keys, schema, calidad, lineage y acceso.

**Supuesto operativo.** La información que alimenta Data contract debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa red team. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Modeling protocol

Baseline, split, métricas, leakage audit, tuning y test congelado.

**Supuesto operativo.** La información que alimenta Modeling protocol debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa load test. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Decision policy

Transforma score en acción con costos, capacidad y human oversight.

**Supuesto operativo.** La información que alimenta Decision policy debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa drift simulation. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Production artifact

Pipeline serializado, API/batch, versionado y pruebas.

**Supuesto operativo.** La información que alimenta Production artifact debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa fairness segments. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Monitoring baseline

Distribuciones, calidad y métricas de referencia con thresholds y runbooks.

**Supuesto operativo.** La información que alimenta Monitoring baseline debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa rollback drill. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Governance

Model card, riesgos, usos prohibidos, aprobación y retiro.

**Supuesto operativo.** La información que alimenta Governance debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa executive challenge. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Communication

Documento ejecutivo, técnico y demo reproducible para audiencias distintas.

**Supuesto operativo.** La información que alimenta Communication debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa reproducibility audit. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Defense

Capacidad de explicar fallos, alternativas, incertidumbre y próximos experimentos.

**Supuesto operativo.** La información que alimenta Defense debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa red team. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Caso numérico o computacional

La referencia entrena un pipeline, calcula ROC/PR/Brier, serializa model.joblib, guarda predicciones, baseline de monitoreo y model card. El capstone del estudiante debe extenderlo con política, API, CI y evaluación de impacto. Convierte el caso en una tabla pequeña y calcula manualmente el baseline antes de ejecutar la implementación completa.

## Alternativas y trade-offs

- **multi-team delivery:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **economic evaluation:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **causal impact:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **SLOs:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **post-launch iteration:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### reproducibility audit
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### red team
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### load test
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### drift simulation
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### fairness segments
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### rollback drill
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### executive challenge
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

## Estándar de aprobación

El capstone no se aprueba por notebook. Debe existir especificación, repositorio reproducible, calidad de datos, baseline, evaluación válida, análisis de errores, política, artefacto de ejecución, tests, monitoreo, riesgos y defensa.

## Paquetes de evidencia

1. **Ejecutivo:** problema, oportunidad, resultado, riesgos y decisión en una página.
2. **Técnico:** arquitectura, datos, protocolo, métricas, experimentos y límites.
3. **Operativo:** runbook, SLO, alertas, rollback y ownership.
4. **Gobernanza:** model/data cards, riesgos, usos prohibidos y aprobación.
5. **Reproducibilidad:** entorno, comandos, hashes, tests y artefactos.

## Defensa adversarial

Un revisor debe intentar romper: leakage temporal, split incorrecto, métrica desconectada, grupo perjudicado, costo subestimado, endpoint frágil y retraining sin control. Documenta hallazgos y cambios. Una defensa senior reconoce qué no sabe y propone experimento.

## Rollout

Empieza shadow, luego canary o piloto. Define éxito, guardrails y stop conditions. Monitorea proceso además del modelo: cobertura de acción, overrides humanos, latencia, drift y outcomes. Compara con control para medir impacto; métricas offline no prueban valor.

## Criterio de seniority

Debes justificar por qué ML, por qué ese método, por qué esa métrica, por qué esa arquitectura y por qué desplegar ahora. También debes defender una alternativa de no desplegar. El capstone muestra autonomía técnica; seniority profesional se consolida con impacto real repetido y liderazgo.

