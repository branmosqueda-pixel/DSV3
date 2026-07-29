# Tratado técnico V3 — Python profesional para análisis

## Mecanismo profundo

El cambio decisivo consiste en separar lógica pura de efectos de entrada/salida. Una función de transformación debe poder recibir un DataFrame pequeño creado en una prueba; la lectura de archivos, el logging y la escritura pertenecen a bordes explícitos. Esta separación reduce el costo de modificar, revisar y depurar.

## Supuestos y estructura del problema

### Responsabilidad única

Una función debe tener una razón principal para cambiar. Separar carga, validación, transformación y presentación permite probar cada etapa con entradas pequeñas.

**Supuesto operativo.** La información que alimenta Responsabilidad única debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa pasar un DataFrame sin columnas requeridas. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Contratos

El contrato especifica tipos, columnas requeridas, rangos y errores esperados. Los type hints ayudan a herramientas y lectores, pero no sustituyen validaciones en tiempo de ejecución.

**Supuesto operativo.** La información que alimenta Contratos debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa usar una lista vacía. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Estado y efectos secundarios

Una función pura depende de sus argumentos y devuelve un resultado; una función con efectos lee, escribe o modifica estado externo. Aislar efectos reduce pruebas frágiles.

**Supuesto operativo.** La información que alimenta Estado y efectos secundarios debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa comprobar que la función no modifica el argumento. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Excepciones

Las excepciones deben señalar causas accionables. Atrapar Exception indiscriminadamente puede ocultar fallas de datos y producir salidas aparentemente válidas.

**Supuesto operativo.** La información que alimenta Excepciones debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa ejecutar pytest desde la raíz. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Logging

Los logs registran eventos operativos con nivel y contexto. No deben convertirse en print desordenados ni contener información sensible.

**Supuesto operativo.** La información que alimenta Logging debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa pasar un DataFrame sin columnas requeridas. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Pruebas

Una prueba cubre comportamiento: caso normal, límite y error. El objetivo no es elevar cobertura por sí misma, sino detectar cambios que violen contratos.

**Supuesto operativo.** La información que alimenta Pruebas debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa usar una lista vacía. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Caso numérico o computacional

Se implementa una función top_products que recibe un DataFrame y una configuración inmutable. La lectura valida columnas, el cálculo no escribe archivos y una prueba con tres filas verifica el orden esperado. Convierte el caso en una tabla pequeña y calcula manualmente el baseline antes de ejecutar la implementación completa.

## Alternativas y trade-offs

- **protocols y generics:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **property-based testing:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **profiling:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **gestión de configuración:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **arquitectura de paquetes:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### pasar un DataFrame sin columnas requeridas
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### usar una lista vacía
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### comprobar que la función no modifica el argumento
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### ejecutar pytest desde la raíz
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.
