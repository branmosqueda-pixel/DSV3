# Teoría completa V3 profesional — Entorno, terminal, Git y reproducibilidad

## Alcance y resultado de aprendizaje

Este módulo responde: **¿Cómo demostrar que un análisis puede repetirse fuera de la computadora donde fue creado?**

La reproducibilidad se demuestra con evidencia, no con intención. El análisis debe poder reconstruirse desde una terminal limpia, con versiones identificadas, rutas portables, entradas verificadas por hash y una secuencia de comandos documentada. Git resuelve trazabilidad del código, pero no versiona automáticamente bases externas ni garantiza determinismo numérico.

Al terminar debes poder formular el problema, explicar el mecanismo sin código, ejecutar el ejemplo, detectar fallos y defender una decisión. El capítulo es autocontenido para el núcleo conceptual; la documentación externa queda para cambios de API y ampliación.

## Prerrequisitos que debes activar

Repasa Entorno de ejecución; Proyecto; Ejecución. No necesitas dominar extensiones avanzadas antes de comenzar, pero sí debes reconocer la unidad de análisis, el periodo de observación, la variable objetivo o artefacto producido y la información disponible al tomar la decisión.

## Caso conductor y contrato analítico

**Situación:** Un proceso de ventas funciona únicamente en la sesión del autor: usa rutas absolutas, dependencias no registradas y archivos modificados manualmente.

**Pregunta:** ¿Cómo demostrar que un análisis puede repetirse fuera de la computadora donde fue creado?

Antes de elegir método, completa: unidad de observación; población; fecha de corte; entrada disponible; resultado técnico; decisión; costo de errores; y evidencia que haría cambiar la recomendación.

## Conceptos fundamentales

### Entorno de ejecución

Es la combinación de intérprete, sistema operativo, paquetes, versiones, variables y configuración que determina cómo se interpreta el código. Dos máquinas con el mismo archivo .py pueden producir errores o resultados distintos cuando sus entornos difieren.

En el caso conductor —Un proceso de ventas funciona únicamente en la sesión del autor: usa rutas absolutas, dependencias no registradas y archivos modificados manualmente.— este concepto afecta directamente **detectar la raíz buscando archivos marcadores**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **cambiar la carpeta raíz y comprobar que el script sigue funcionando**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

### Proyecto

Es la unidad organizada de trabajo: código, datos o referencias a datos, configuración, pruebas, documentación y salidas. Una carpeta llena de notebooks sin contrato de ejecución no constituye todavía un proyecto reproducible.

En el caso conductor —Un proceso de ventas funciona únicamente en la sesión del autor: usa rutas absolutas, dependencias no registradas y archivos modificados manualmente.— este concepto afecta directamente **usar pathlib para entradas y salidas**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **eliminar una dependencia para verificar que la instalación documentada la restaura**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

### Ejecución

Es un intento concreto, con fecha, parámetros, versión de código y entradas identificables. Registrar una ejecución permite distinguir un cambio del modelo de un cambio de datos o de entorno.

En el caso conductor —Un proceso de ventas funciona únicamente en la sesión del autor: usa rutas absolutas, dependencias no registradas y archivos modificados manualmente.— este concepto afecta directamente **capturar versiones y parámetros**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **modificar una fila del CSV y confirmar que cambia el hash**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

### Rutas portables

Una ruta relativa o resuelta desde la raíz del proyecto expresa una relación entre archivos; una ruta absoluta expresa la estructura particular de una computadora. pathlib permite manipular rutas sin concatenar separadores manualmente.

En el caso conductor —Un proceso de ventas funciona únicamente en la sesión del autor: usa rutas absolutas, dependencias no registradas y archivos modificados manualmente.— este concepto afecta directamente **crear pruebas de humo y de contrato**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **clonar en otra carpeta y ejecutar solo con el README**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

### Git y commit

Git mantiene un grafo de versiones. Un commit debe representar un cambio lógico revisable; el staging area permite seleccionar exactamente qué cambios integran ese commit.

En el caso conductor —Un proceso de ventas funciona únicamente en la sesión del autor: usa rutas absolutas, dependencias no registradas y archivos modificados manualmente.— este concepto afecta directamente **inicializar Git y hacer commits pequeños**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **cambiar la carpeta raíz y comprobar que el script sigue funcionando**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

### Hash y manifiesto

Un hash criptográfico identifica el contenido de un archivo. Un manifiesto combina hashes, versiones, parámetros y rutas para dejar evidencia de qué se ejecutó.

En el caso conductor —Un proceso de ventas funciona únicamente en la sesión del autor: usa rutas absolutas, dependencias no registradas y archivos modificados manualmente.— este concepto afecta directamente **reproducir desde una terminal nueva**. Antes de programar, escribe qué entrada utiliza, qué estado aprende o conserva y qué salida cambia. Esa especificación permite distinguir un resultado del método de un efecto accidental del dataset o de la implementación.

La evidencia mínima debe incluir **eliminar una dependencia para verificar que la instalación documentada la restaura**. No basta con que la llamada termine: el diagnóstico debe tener un criterio de aceptación y una acción cuando falla. Si el resultado cambia al modificar grano, periodo, población o semilla, documenta cuál de esas dependencias es esperada y cuál invalida la conclusión.

## Formulación matemática y lectura crítica

### El hash cambia si cambia un solo byte; no garantiza que los datos sean correctos, pero sí permite detectar que no son los mismos.

$$
h=\operatorname{SHA256}(bytes)
$$

El hash cambia si cambia un solo byte; no garantiza que los datos sean correctos, pero sí permite detectar que no son los mismos. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Explica qué permanece fijo, qué varía y qué supuesto conecta la expresión con los datos.

## Ejemplo trabajado que conecta teoría y código

Se calcula un resumen de transacciones y se guarda junto con un manifiesto de Python, pandas y SHA-256 del CSV. Al repetir el proceso, los mismos datos y código deben producir el mismo resumen; si el hash cambia, la comparación deja de ser válida.

El notebook utiliza operaciones explícitas de Python. Lee cada celda como una cadena de evidencia: carga y validación; baseline; método; diagnóstico; artefacto; interpretación. No aceptes una salida sin reconciliar filas, rangos y métricas.

## Qué puede concluirse y qué no

El módulo permite responder su pregunta bajo el contrato y los supuestos descritos. No autoriza automáticamente causalidad, extrapolación a otra población, estabilidad futura o despliegue. Para afirmar cualquiera de esas propiedades necesitas evidencia adicional: diseño experimental, validación temporal, prueba externa, monitoreo o revisión de seguridad según el caso.

## Criterio de dominio

Puedes considerar aprendido el núcleo cuando: explicas cada concepto sin leer; reproduces el notebook desde la raíz; modificas un supuesto y anticipas el efecto; detectas al menos un fallo; justificas el baseline; y escribes una recomendación que separa resultado, incertidumbre, limitación y decisión.
