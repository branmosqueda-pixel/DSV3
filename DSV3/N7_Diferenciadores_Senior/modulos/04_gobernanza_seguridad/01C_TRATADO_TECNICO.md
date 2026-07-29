# Tratado técnico V3 — Gobernanza, seguridad y riesgo de modelos

## Mecanismo profundo

Gobernanza asigna responsabilidades, evidencia y controles según riesgo. Clasificación de datos, mínimo privilegio, linaje, model cards y registro de riesgos permiten auditoría. Seguridad de ML añade poisoning, extracción, inversión y abuso de endpoints.

## Supuestos y estructura del problema

### Data classification

Clasifica identificadores, sensibles, proxies y operativos para aplicar controles proporcionales.

**Supuesto operativo.** La información que alimenta Data classification debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa PII in logs. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Least privilege

Usuarios y servicios reciben solo permisos necesarios, con separación de funciones.

**Supuesto operativo.** La información que alimenta Least privilege debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa overbroad roles. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Threat modeling

Activos, adversarios, superficies y controles se documentan antes de incidentes.

**Supuesto operativo.** La información que alimenta Threat modeling debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa unowned risk. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Model card

Describe uso, datos, desempeño, limitaciones, grupos, monitoreo y aprobación.

**Supuesto operativo.** La información que alimenta Model card debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa stale approval. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Risk register

Cada riesgo tiene impacto, probabilidad, owner, control, evidencia y residual.

**Supuesto operativo.** La información que alimenta Risk register debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa missing lineage. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Lineage y audit trail

Permite reconstruir quién entrenó/aprobó/desplegó y con qué artefactos.

**Supuesto operativo.** La información que alimenta Lineage y audit trail debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa incident drills. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Security ML

Poisoning, extraction, inversion y adversarial examples requieren controles específicos.

**Supuesto operativo.** La información que alimenta Security ML debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa PII in logs. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Governance process

Riesgo determina nivel de revisión, human oversight, reevaluación y retiro.

**Supuesto operativo.** La información que alimenta Governance process debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa overbroad roles. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### Matriz simple antes de controles.

$$
Riesgo\ inherente=Impacto\times Probabilidad
$$

Comprueba que el resultado permanezca entre 0 y 1 y que los eventos condicionantes tengan probabilidad positiva. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

### Aproximación de priorización.

$$
Riesgo\ residual=Riesgo\ inherente\times(1-Eficacia\ del\ control)
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

Se clasifican columnas, se construye registro de cuatro riesgos y una model card que prohíbe rechazo automático. Convierte el caso en una tabla pequeña y calcula manualmente el baseline antes de ejecutar la implementación completa.

## Alternativas y trade-offs

- **NIST AI RMF:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **ISO 27001/42001:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **privacy engineering:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **red teaming:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **supply chain security:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### PII in logs
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### overbroad roles
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### unowned risk
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### stale approval
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### missing lineage
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### incident drills
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

## Gobierno por riesgo

No todos los modelos requieren el mismo control. Clasifica impacto: recomendación de contenido, priorización comercial o decisión crediticia tienen consecuencias distintas. El nivel determina aprobación, documentación, supervisión humana, pruebas y frecuencia de revisión.

## Ciclo de vida

Inventario registra owner, propósito, versión, datos, dependencias y estado. Antes de desarrollo se hace evaluación de impacto. Antes de despliegue, validación independiente revisa desempeño, fairness, seguridad y uso. En operación se monitorea; al retirar se conserva evidencia y se deshabilitan accesos.

## Seguridad específica de ML

Poisoning altera entrenamiento; controles: fuentes autorizadas, hashes, validación y separación de funciones. Model extraction usa consultas para aproximar el modelo; rate limiting, monitoring y reducción de detalle ayudan. Membership inference intenta saber si un registro estuvo en train; regularización y privacidad reducen riesgo. Supply chain incluye paquetes, modelos preentrenados e imágenes de contenedor.

## Model card como contrato

Debe declarar intended use, out-of-scope, datos, splits, métricas globales y por grupos, umbrales, limitaciones, monitoreo y owner. “Solo para fines informativos” no compensa una integración que automatiza decisiones. Los usos prohibidos deben mapearse a controles técnicos y proceso.

## Riesgo residual

Un control tiene diseño y eficacia operativa. RBAC configurado pero no revisado pierde eficacia. Cada riesgo debe tener evidencia: logs, test, aprobación, simulacro. Riesgo residual se acepta por autoridad identificada, no por el autor del modelo de forma implícita.

