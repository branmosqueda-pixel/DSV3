# Teoría completa V3 profesional — Python profesional para análisis

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo pasar de un script que funciona una vez a código legible, comprobable y mantenible?**

El cambio decisivo consiste en separar lógica pura de efectos de entrada/salida. Una función de transformación debe poder recibir un DataFrame pequeño creado en una prueba; la lectura de archivos, el logging y la escritura pertenecen a bordes explícitos. Esta separación reduce el costo de modificar, revisar y depurar.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Responsabilidad única; Contratos; Estado y efectos secundarios. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Un notebook mezcla lectura, limpieza, cálculos y exportación en una sola celda; un cambio pequeño rompe todo y nadie sabe qué parte probar.

**Pregunta:** ¿Cómo pasar de un script que funciona una vez a código legible, comprobable y mantenible?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Responsabilidad única

Una función debe tener una razón principal para cambiar. Separar carga, validación, transformación y presentación permite probar cada etapa con entradas pequeñas.

En el caso conductor —Un notebook mezcla lectura, limpieza, cálculos y exportación en una sola celda; un cambio pequeño rompe todo y nadie sabe qué parte probar.— este concepto afecta directamente **crear funciones pequeñas**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **pasar un DataFrame sin columnas requeridas**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

### Contratos

El contrato especifica tipos, columnas requeridas, rangos y errores esperados. Los type hints ayudan a herramientas y lectores, pero no sustituyen validaciones en tiempo de ejecución.

En el caso conductor —Un notebook mezcla lectura, limpieza, cálculos y exportación en una sola celda; un cambio pequeño rompe todo y nadie sabe qué parte probar.— este concepto afecta directamente **usar dataclass para configuración**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **usar una lista vacía**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

### Estado y efectos secundarios

Una función pura depende de sus argumentos y devuelve un resultado; una función con efectos lee, escribe o modifica estado externo. Aislar efectos reduce pruebas frágiles.

En el caso conductor —Un notebook mezcla lectura, limpieza, cálculos y exportación en una sola celda; un cambio pequeño rompe todo y nadie sabe qué parte probar.— este concepto afecta directamente **separar I/O de lógica**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **comprobar que la función no modifica el argumento**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

### Excepciones

Las excepciones deben señalar causas accionables. Atrapar Exception indiscriminadamente puede ocultar fallas de datos y producir salidas aparentemente válidas.

En el caso conductor —Un notebook mezcla lectura, limpieza, cálculos y exportación en una sola celda; un cambio pequeño rompe todo y nadie sabe qué parte probar.— este concepto afecta directamente **documentar entradas y salidas**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **ejecutar pytest desde la raíz**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

### Logging

Los logs registran eventos operativos con nivel y contexto. No deben convertirse en print desordenados ni contener información sensible.

En el caso conductor —Un notebook mezcla lectura, limpieza, cálculos y exportación en una sola celda; un cambio pequeño rompe todo y nadie sabe qué parte probar.— este concepto afecta directamente **usar logging**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **pasar un DataFrame sin columnas requeridas**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

### Pruebas

Una prueba cubre comportamiento: caso normal, límite y error. El objetivo no es elevar cobertura por sí misma, sino detectar cambios que violen contratos.

En el caso conductor —Un notebook mezcla lectura, limpieza, cálculos y exportación en una sola celda; un cambio pequeño rompe todo y nadie sabe qué parte probar.— este concepto afecta directamente **probar casos normales y adversos**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **usar una lista vacía**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

## Ejemplo trabajado que conecta teoría y código

Se implementa una función top_products que recibe un DataFrame y una configuración inmutable. La lectura valida columnas, el cálculo no escribe archivos y una prueba con tres filas verifica el orden esperado.

El notebook utiliza operaciones explícitas de Python. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
