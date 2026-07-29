# Tratado técnico V3 — Liderazgo técnico y ejecución de equipos

## Mecanismo profundo

La seniority se vuelve multiplicativa al mejorar decisiones y calidad de otros. Priorización, RFC, review, mentoría y postmortems reducen riesgo organizacional. Liderar no significa escribir todo: significa clarificar estándares, delegar con contexto y cerrar ciclos de aprendizaje.

## Supuestos y estructura del problema

### Prioritización

Impacto, alcance, confianza, esfuerzo, riesgo y dependencia se hacen explícitos; una fórmula no reemplaza juicio.

**Supuesto operativo.** La información que alimenta Prioritización debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa WIP overload. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### RFC

Documento antes de implementar: contexto, opciones, trade-offs, decisión, rollout y rollback.

**Supuesto operativo.** La información que alimenta RFC debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa unowned decisions. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Code review

Busca corrección, contratos, tests, seguridad, claridad y operación; evita debates de estilo automatizable.

**Supuesto operativo.** La información que alimenta Code review debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa review bottleneck. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Delegación

Transfiere resultado y autoridad con checkpoints; no es repartir tareas sin contexto.

**Supuesto operativo.** La información que alimenta Delegación debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa vanity roadmaps. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Mentoría

Hace visible el razonamiento y ajusta desafío. La solución inmediata puede impedir aprendizaje.

**Supuesto operativo.** La información que alimenta Mentoría debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa recurring incidents. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Incident response

Prioriza mitigación, comunica impacto y después investiga causas sistémicas.

**Supuesto operativo.** La información que alimenta Incident response debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa bus factor. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Blameless postmortem

Evita culpa individual y analiza condiciones que permitieron la falla, con acciones verificables.

**Supuesto operativo.** La información que alimenta Blameless postmortem debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa WIP overload. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Technical strategy

Conecta capacidades actuales, apuestas, secuencia y criterios de salida.

**Supuesto operativo.** La información que alimenta Technical strategy debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa unowned decisions. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### Heurística; se complementa con riesgo y dependencias.

$$
prioridad\approx\frac{impacto\times alcance\times confianza}{esfuerzo}
$$

Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

Se ordenan iniciativas con score, se evalúa una propuesta con rúbrica y se genera postmortem con impacto, timeline, causa y acciones. Convierte el caso en una tabla pequeña y calcula manualmente el baseline antes de ejecutar la implementación completa.

## Alternativas y trade-offs

- **org design:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **platform teams:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **technical ladders:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **portfolio governance:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **strategy narratives:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### WIP overload
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### unowned decisions
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### review bottleneck
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### vanity roadmaps
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### recurring incidents
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### bus factor
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

## El trabajo senior es multiplicativo

Un senior no se mide por cantidad de código, sino por reducir incertidumbre, elevar estándares y desbloquear al equipo. Diseña mecanismos que funcionan sin su presencia: plantillas, revisiones, métricas, ownership y decisiones registradas.

## Priorización sin falsa precisión

Scores hacen explícitos supuestos, pero no ordenan automáticamente. Revisa dependencias, riesgo, reversibilidad y opción de aprendizaje. Una iniciativa de feature store puede puntuar bajo por impacto inmediato y ser habilitadora. Documenta por qué se ajusta el ranking.

## RFC efectivo

Incluye contexto, objetivos/no objetivos, restricciones, opciones, decisión, seguridad, migración, observabilidad y rollback. Las alternativas deben ser viables, no una opción absurda para justificar la preferida. Define fecha y owner de revisión de decisión si cambian supuestos.

## Review y mentoría

Code review se centra primero en corrección y riesgos. Preguntas enseñan razonamiento: “¿qué ocurre con categoría nueva?” en vez de “usa handle_unknown”. Se automatiza formato. Para cambios grandes, diseño se revisa antes del pull request.

## Incidentes

Durante incidente: declarar commander, mitigar, comunicar y registrar timeline. Después, separar trigger de causas contribuyentes. “El analista olvidó” no es raíz; pregunta por qué un olvido podía desplegar sin test. Acciones deben tener owner, fecha y criterio verificable.

## Gestión de capacidad

Limita WIP y protege tiempo de deuda. Comunica riesgos temprano con impacto y opciones. Delegar incluye contexto, límites, autoridad y checkpoints; microgestión centraliza decisiones y reduce crecimiento.

