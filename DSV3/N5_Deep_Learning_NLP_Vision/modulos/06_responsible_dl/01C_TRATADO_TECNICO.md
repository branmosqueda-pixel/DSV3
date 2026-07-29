# Tratado técnico V3 — Deep Learning responsable

## Mecanismo profundo

Responsabilidad técnica combina desempeño, calibración, robustez, equidad, privacidad y seguridad. Una métrica agregada puede ocultar daño en subgrupos. Las pruebas de perturbación y segmentación son diagnósticos, no certificados universales; la política debe incluir límites y escalamiento humano.

## Supuestos y estructura del problema

### Intended use

Especifica población, decisión y supervisión. Un modelo validado para priorizar no está validado para rechazo automático.

**Supuesto operativo.** La información que alimenta Intended use debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa small n. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Subgroup performance

Métricas agregadas pueden ocultar TPR/FPR distintos. Intervalos importan con grupos pequeños.

**Supuesto operativo.** La información que alimenta Subgroup performance debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa proxy features. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Fairness criteria

Demographic parity, equalized odds y calibration pueden ser incompatibles según prevalencias.

**Supuesto operativo.** La información que alimenta Fairness criteria debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa calibration by group. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Robustez

Mide sensibilidad a ruido, shift y entradas adversarias plausibles.

**Supuesto operativo.** La información que alimenta Robustez debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa OOD. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Explicabilidad

Saliency o atribuciones pueden ser inestables; se usan para auditoría, no como garantía.

**Supuesto operativo.** La información que alimenta Explicabilidad debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa counterfactual tests. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Privacy

Datos y modelos pueden memorizar información; minimización, acceso y pruebas de fuga son controles.

**Supuesto operativo.** La información que alimenta Privacy debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa appeals. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Human oversight

La revisión humana necesita autoridad, información y registro; no basta con añadir un botón.

**Supuesto operativo.** La información que alimenta Human oversight debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa small n. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### Recall por grupo.

$$
TPR_g=P(\hat Y=1\mid Y=1,G=g)
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Falsos positivos por grupo.

$$
FPR_g=P(\hat Y=1\mid Y=0,G=g)
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

Se calcula AUC, TPR y FPR por región, Brier global y cambio de probabilidad ante ruido numérico. Convierte el caso en una tabla pequeña y calcula manualmente el baseline antes de ejecutar la implementación completa.

## Alternativas y trade-offs

- **differential privacy:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **adversarial robustness:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **model unlearning:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **red teaming:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **algorithmic impact assessments:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### small n
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### proxy features
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### calibration by group
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### OOD
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### counterfactual tests
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### appeals
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.
