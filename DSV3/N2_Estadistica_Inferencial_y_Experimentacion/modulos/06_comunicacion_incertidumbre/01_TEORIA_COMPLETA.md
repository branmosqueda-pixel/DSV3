# Teoría completa V3 profesional — Comunicación de incertidumbre y decisión

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo presentar resultados de forma que una decisión incorpore magnitud, incertidumbre y límites?**

Comunicar incertidumbre exige conectar distribución de estimación con una decisión. Un intervalo ancho puede ser suficiente si todas las consecuencias llevan a la misma acción; uno estrecho puede ser inútil si la métrica no representa valor. La recomendación debe declarar umbral, riesgo y evidencia faltante.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Estimación puntual; Intervalo; Distribución predictiva. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** El equipo quiere una respuesta binaria sobre una campaña, aunque el intervalo incluye escenarios con impacto diferente.

**Pregunta:** ¿Cómo presentar resultados de forma que una decisión incorpore magnitud, incertidumbre y límites?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Estimación puntual

Resume una distribución pero no comunica precisión ni sensibilidad.

En el caso conductor —El equipo quiere una respuesta binaria sobre una campaña, aunque el intervalo incluye escenarios con impacto diferente.— este concepto afecta directamente **audiencia y decisión**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **comparar visual con tabla**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Estimación puntual** con **value of information**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Intervalo

Expresa un rango compatible con procedimiento y supuestos; debe traducirse a consecuencias de negocio.

En el caso conductor —El equipo quiere una respuesta binaria sobre una campaña, aunque el intervalo incluye escenarios con impacto diferente.— este concepto afecta directamente **magnitud**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **escenarios pesimista/base/optimista**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Intervalo** con **fan charts**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Distribución predictiva

Para decisiones futuras importa la incertidumbre de resultados individuales y agregados, no solo parámetros.

En el caso conductor —El equipo quiere una respuesta binaria sobre una campaña, aunque el intervalo incluye escenarios con impacto diferente.— este concepto afecta directamente **incertidumbre**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **sensibilidad a costo**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Distribución predictiva** con **calibrated forecasts**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Calibración verbal

Palabras como probable o significativo son ambiguas. Se acompañan con números, horizonte y referencia.

En el caso conductor —El equipo quiere una respuesta binaria sobre una campaña, aunque el intervalo incluye escenarios con impacto diferente.— este concepto afecta directamente **escenarios**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **revisión por audiencia no técnica**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Calibración verbal** con **risk communication**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Decisión bajo pérdida

La acción depende de costos de falsos positivos, falsos negativos, espera e información adicional.

En el caso conductor —El equipo quiere una respuesta binaria sobre una campaña, aunque el intervalo incluye escenarios con impacto diferente.— este concepto afecta directamente **limitación**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **no ocultar denominadores**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Decisión bajo pérdida** con **decision curves**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Visualización honesta

Ejes, escalas y selección de periodos pueden exagerar. Mostrar intervalos y baselines reduce falsas certezas.

En el caso conductor —El equipo quiere una respuesta binaria sobre una campaña, aunque el intervalo incluye escenarios con impacto diferente.— este concepto afecta directamente **acción y trigger**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **comparar visual con tabla**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Visualización honesta** con **value of information**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

## Formulación matemática y lectura crítica

### Una decisión óptima minimiza pérdida esperada, no necesariamente maximiza una métrica técnica.

$$
a^*=\arg\min_a E[L(a,\theta)\mid datos]
$$

Una decisión óptima minimiza pérdida esperada, no necesariamente maximiza una métrica técnica. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Una distribución bootstrap del efecto B-A se resume con media, intervalo y probabilidad de efecto positivo. La recomendación cambia si el límite inferior supera el costo mínimo relevante.

El notebook utiliza operaciones explícitas de Python. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
