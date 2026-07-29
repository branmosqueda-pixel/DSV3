# Tratado técnico V3 — Portafolio técnico e entrevistas

## Mecanismo profundo

Un portafolio senior demuestra problema, razonamiento, evidencia y límites; no una colección de notebooks. Cada proyecto debe ser reproducible, tener README, arquitectura, métricas, decisiones y preguntas adversariales. La entrevista evalúa explicación y trade-offs además de código.

## Supuestos y estructura del problema

### Evidence hierarchy

Código ejecutable, tests, decisiones, métricas e impacto pesan más que lista de tecnologías.

**Supuesto operativo.** La información que alimenta Evidence hierarchy debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa cannot reproduce. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Narrativa

Problema, restricciones, alternativas, resultado, límites y aprendizaje forman una historia técnica.

**Supuesto operativo.** La información que alimenta Narrativa debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa no baseline. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### README

Debe permitir comprender y reproducir. Capturas sin comandos ni contratos son insuficientes.

**Supuesto operativo.** La información que alimenta README debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa metric without decision. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### STAR

Situation, Task, Action, Result estructura experiencias; Reflection añade aprendizaje senior.

**Supuesto operativo.** La información que alimenta STAR debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa leaked data. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Deep dive

El entrevistador puede cuestionar split, leakage, métrica, fallos, costo y producción.

**Supuesto operativo.** La información que alimenta Deep dive debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa inflated claims. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Trade-offs

Una respuesta senior compara opciones y contexto; evita afirmar una herramienta universal.

**Supuesto operativo.** La información que alimenta Trade-offs debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa no failure story. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Impact evidence

Ahorro, tiempo, calidad o adopción con baseline y periodo; si es sintético, se declara.

**Supuesto operativo.** La información que alimenta Impact evidence debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa cannot reproduce. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Repository hygiene

Licencia, datos no confidenciales, dependencias, tests y commits claros.

**Supuesto operativo.** La información que alimenta Repository hygiene debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa no baseline. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Caso numérico o computacional

Se audita el repositorio, se crea historia STAR sobre reproducibilidad y se marca ausencia de evidencia real de impacto. Convierte el caso en una tabla pequeña y calcula manualmente el baseline antes de ejecutar la implementación completa.

## Alternativas y trade-offs

- **system design interviews:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **causal case studies:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **executive presentation:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **open source contribution:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **negotiation evidence:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### cannot reproduce
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### no baseline
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### metric without decision
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### leaked data
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### inflated claims
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### no failure story
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.
