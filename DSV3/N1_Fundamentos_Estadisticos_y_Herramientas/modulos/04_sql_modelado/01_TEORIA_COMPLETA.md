# Teoría completa V3 profesional — SQL analítico y modelado relacional

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo consultar datos al grano correcto sin duplicar métricas ni crear joins ambiguos?**

El error más costoso en SQL analítico suele ser semántico: un join cambia el grano y multiplica importes. Antes de optimizar índices, hay que demostrar cardinalidades, reconciliar conteos y decidir en qué etapa agregar. Las funciones de ventana permiten cálculos relativos sin perder el detalle original.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Modelo relacional; Cardinalidad de joins; Agregación. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Ventas, clientes, productos y tiendas deben combinarse para responder rankings mensuales sin inflar importes.

**Pregunta:** ¿Cómo consultar datos al grano correcto sin duplicar métricas ni crear joins ambiguos?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Modelo relacional

Las tablas representan entidades o hechos y se conectan mediante claves. La normalización reduce redundancia; los modelos analíticos priorizan consultas claras mediante hechos y dimensiones.

En el caso conductor —Ventas, clientes, productos y tiendas deben combinarse para responder rankings mensuales sin inflar importes.— este concepto afecta directamente **definir grano**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **COUNT(*) frente a COUNT(DISTINCT clave)**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Modelo relacional** con **índices compuestos**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Cardinalidad de joins

Un join uno-a-muchos multiplica filas deliberadamente; un muchos-a-muchos puede inflar sumas. Antes y después del join se comparan conteos, claves y totales.

En el caso conductor —Ventas, clientes, productos y tiendas deben combinarse para responder rankings mensuales sin inflar importes.— este concepto afecta directamente **revisar claves**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **sumas antes y después de joins**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Cardinalidad de joins** con **particionamiento**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Agregación

GROUP BY cambia el grano. Toda columna seleccionada debe agregarse o pertenecer al grupo; agregar antes o después del join produce resultados distintos.

En el caso conductor —Ventas, clientes, productos y tiendas deben combinarse para responder rankings mensuales sin inflar importes.— este concepto afecta directamente **crear consultas por capas**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **filas sin match**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Agregación** con **SCD**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### CTE y subconsultas

Las CTE expresan etapas lógicas y facilitan revisión. No garantizan materialización ni mejor rendimiento por sí mismas.

En el caso conductor —Ventas, clientes, productos y tiendas deben combinarse para responder rankings mensuales sin inflar importes.— este concepto afecta directamente **validar joins**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **EXPLAIN QUERY PLAN**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **CTE y subconsultas** con **modelos estrella**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Funciones de ventana

Calculan rankings, acumulados y rezagos sin colapsar filas. PARTITION BY define el grupo lógico y ORDER BY define el orden dentro del grupo.

En el caso conductor —Ventas, clientes, productos y tiendas deben combinarse para responder rankings mensuales sin inflar importes.— este concepto afecta directamente **usar ventanas**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **COUNT(*) frente a COUNT(DISTINCT clave)**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Funciones de ventana** con **transacciones y aislamiento**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

### Plan de ejecución

El optimizador decide accesos, joins y orden. EXPLAIN permite detectar scans, índices ausentes y operaciones costosas.

En el caso conductor —Ventas, clientes, productos y tiendas deben combinarse para responder rankings mensuales sin inflar importes.— este concepto afecta directamente **revisar plan y tiempos**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **sumas antes y después de joins**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

Contrasta **Plan de ejecución** con **índices compuestos**. La comparación debe mantener constante la pregunta y el conjunto de evaluación. Una alternativa más compleja se justifica por mejora relevante, reducción de riesgo o capacidad nueva; una diferencia marginal sin impacto no compensa mantenimiento adicional.

## Formulación matemática y lectura crítica

### Este cociente no es malo por sí mismo; debe coincidir con la cardinalidad esperada.

$$
\text{multiplicación}=\frac{n_{después\ del\ join}}{n_{tabla\ base}}
$$

Este cociente no es malo por sí mismo; debe coincidir con la cardinalidad esperada. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Una CTE agrega ventas por tienda y mes. Otra CTE calcula DENSE_RANK y LAG; así se obtienen las tres tiendas principales y el cambio mensual sin reescribir la agregación.

El notebook utiliza operaciones explícitas de Python. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
