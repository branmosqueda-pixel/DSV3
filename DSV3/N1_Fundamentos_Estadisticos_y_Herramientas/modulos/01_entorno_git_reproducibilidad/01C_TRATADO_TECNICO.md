# Tratado técnico V3 — Entorno, terminal, Git y reproducibilidad

## Mecanismo profundo

La reproducibilidad se demuestra con evidencia, no con intención. El análisis debe poder reconstruirse desde una terminal limpia, con versiones identificadas, rutas portables, entradas verificadas por hash y una secuencia de comandos documentada. Git resuelve trazabilidad del código, pero no versiona automáticamente bases externas ni garantiza determinismo numérico.

## Supuestos y estructura del problema

### Entorno de ejecución

Es la combinación de intérprete, sistema operativo, paquetes, versiones, variables y configuración que determina cómo se interpreta el código. Dos máquinas con el mismo archivo .py pueden producir errores o resultados distintos cuando sus entornos difieren.

**Supuesto operativo.** La información que alimenta Entorno de ejecución debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa cambiar la carpeta raíz y comprobar que el script sigue funcionando. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Proyecto

Es la unidad organizada de trabajo: código, datos o referencias a datos, configuración, pruebas, documentación y salidas. Una carpeta llena de notebooks sin contrato de ejecución no constituye todavía un proyecto reproducible.

**Supuesto operativo.** La información que alimenta Proyecto debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa eliminar una dependencia para verificar que la instalación documentada la restaura. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Ejecución

Es un intento concreto, con fecha, parámetros, versión de código y entradas identificables. Registrar una ejecución permite distinguir un cambio del modelo de un cambio de datos o de entorno.

**Supuesto operativo.** La información que alimenta Ejecución debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa modificar una fila del CSV y confirmar que cambia el hash. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Rutas portables

Una ruta relativa o resuelta desde la raíz del proyecto expresa una relación entre archivos; una ruta absoluta expresa la estructura particular de una computadora. pathlib permite manipular rutas sin concatenar separadores manualmente.

**Supuesto operativo.** La información que alimenta Rutas portables debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa clonar en otra carpeta y ejecutar solo con el README. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Git y commit

Git mantiene un grafo de versiones. Un commit debe representar un cambio lógico revisable; el staging area permite seleccionar exactamente qué cambios integran ese commit.

**Supuesto operativo.** La información que alimenta Git y commit debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa cambiar la carpeta raíz y comprobar que el script sigue funcionando. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Hash y manifiesto

Un hash criptográfico identifica el contenido de un archivo. Un manifiesto combina hashes, versiones, parámetros y rutas para dejar evidencia de qué se ejecutó.

**Supuesto operativo.** La información que alimenta Hash y manifiesto debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa eliminar una dependencia para verificar que la instalación documentada la restaura. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### El hash cambia si cambia un solo byte; no garantiza que los datos sean correctos, pero sí permite detectar que no son los mismos.

$$
h=\operatorname{SHA256}(bytes)
$$

Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

Se calcula un resumen de transacciones y se guarda junto con un manifiesto de Python, pandas y SHA-256 del CSV. Al repetir el proceso, los mismos datos y código deben producir el mismo resumen; si el hash cambia, la comparación deja de ser válida. Convierte el caso en una tabla pequeña y calcula manualmente el baseline antes de ejecutar la implementación completa.

## Alternativas y trade-offs

- **locks de dependencias:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **contenedores:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **data versioning:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **semillas y determinismo parcial:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **provenance de artefactos:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### cambiar la carpeta raíz y comprobar que el script sigue funcionando
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### eliminar una dependencia para verificar que la instalación documentada la restaura
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### modificar una fila del CSV y confirmar que cambia el hash
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### clonar en otra carpeta y ejecutar solo con el README
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.
