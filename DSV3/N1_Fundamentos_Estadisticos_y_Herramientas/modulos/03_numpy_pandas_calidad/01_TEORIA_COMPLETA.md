# Teoría completa V3 profesional — NumPy, pandas y calidad de datos

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo transformar datos sin ocultar pérdida, coerciones o duplicados?**

La limpieza profesional conserva un balance de masas: filas recibidas, aceptadas, rechazadas y motivos. Una coerción a NaN es una decisión que debe medirse. Eliminar duplicados exige definir primero el grano; de otro modo se pueden borrar eventos legítimos o conservar duplicaciones contables.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Vectorización; Tipos y coerción; Grano y clave. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** El archivo transaccional contiene fechas imposibles, precios no numéricos, identificadores repetidos y descuentos fuera de rango.

**Pregunta:** ¿Cómo transformar datos sin ocultar pérdida, coerciones o duplicados?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Vectorización

NumPy y pandas operan sobre arreglos completos. La vectorización suele ser más rápida y más declarativa que iterar filas, pero requiere comprender alineación e índices.

En el caso conductor —El archivo transaccional contiene fechas imposibles, precios no numéricos, identificadores repetidos y descuentos fuera de rango.— este concepto afecta directamente **perfil inicial**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **verificar unicidad de ID**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Vectorización** con **nullable dtypes**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Tipos y coerción

Un dtype object puede mezclar números, texto y nulos. La conversión con errors="coerce" debe ir acompañada de conteo y destino de los valores convertidos a NaN.

En el caso conductor —El archivo transaccional contiene fechas imposibles, precios no numéricos, identificadores repetidos y descuentos fuera de rango.— este concepto afecta directamente **contrato por columna**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **comparar suma monetaria antes y después**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Tipos y coerción** con **Arrow**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Grano y clave

Antes de eliminar duplicados hay que definir qué representa una fila y qué columnas identifican un evento. Dos filas iguales pueden ser transacciones legítimas; dos IDs iguales pueden ser una duplicación crítica.

En el caso conductor —El archivo transaccional contiene fechas imposibles, precios no numéricos, identificadores repetidos y descuentos fuera de rango.— este concepto afecta directamente **conversión explícita**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **inspeccionar coerciones a nulo**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Grano y clave** con **pandera o Great Expectations**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Validez, completitud y consistencia

La calidad no es una única puntuación. Una columna puede estar completa y ser inválida; dos tablas pueden ser válidas por separado e inconsistentes al relacionarlas.

En el caso conductor —El archivo transaccional contiene fechas imposibles, precios no numéricos, identificadores repetidos y descuentos fuera de rango.— este concepto afecta directamente **validaciones vectorizadas**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **probar valores frontera 0 y 1 en descuentos**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Validez, completitud y consistencia** con **procesamiento por chunks**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Rechazados

Eliminar filas silenciosamente destruye trazabilidad. Un pipeline profesional conserva aceptados, rechazados y motivo de rechazo.

En el caso conductor —El archivo transaccional contiene fechas imposibles, precios no numéricos, identificadores repetidos y descuentos fuera de rango.— este concepto afecta directamente **tabla de rechazados**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **verificar unicidad de ID**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Rechazados** con **optimización de memoria**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Alineación

pandas alinea Series por índice. Esto es útil, pero puede generar NaN o resultados inesperados cuando se asume posición en lugar de etiqueta.

En el caso conductor —El archivo transaccional contiene fechas imposibles, precios no numéricos, identificadores repetidos y descuentos fuera de rango.— este concepto afecta directamente **reconciliación de conteos y sumas**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **comparar suma monetaria antes y después**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Alineación** con **nullable dtypes**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

## Formulación matemática y lectura crítica

### La tasa debe acompañarse con motivos; un porcentaje bajo puede esconder errores concentrados en un segmento importante.

$$
\text{tasa de rechazo}=\frac{n_{rechazadas}}{n_{entrada}}
$$

La tasa debe acompañarse con motivos; un porcentaje bajo puede esconder errores concentrados en un segmento importante. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Se perfilan tipos, cardinalidad y nulos del archivo crudo. Después se convierten fechas y números, se deduplican IDs bajo una regla explícita y se separan filas inválidas sin borrarlas.

El notebook utiliza operaciones explícitas de Python. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
