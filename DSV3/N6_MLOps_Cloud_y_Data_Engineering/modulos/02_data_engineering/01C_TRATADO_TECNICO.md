# Tratado técnico V3 — Data engineering para productos analíticos

## Mecanismo profundo

Un pipeline de datos debe ser idempotente, observable y capaz de reanudar. Esquema, particionamiento, claves y watermark definen el contrato. Parquet mejora almacenamiento columnar; no corrige duplicación, llegadas tardías ni cambios semánticos.

## Supuestos y estructura del problema

### Batch e incremental

Batch reprocesa ventanas; incremental procesa cambios. Ambos necesitan watermark y política de backfill.

**Supuesto operativo.** La información que alimenta Batch e incremental debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa duplicate keys. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Idempotencia

Repetir una ejecución produce el mismo estado, evitando duplicación.

**Supuesto operativo.** La información que alimenta Idempotencia debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa late data. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Particionamiento

Organiza archivos por columnas de filtro; demasiadas particiones pequeñas degradan rendimiento.

**Supuesto operativo.** La información que alimenta Particionamiento debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa small files. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Parquet

Formato columnar con tipos y compresión; favorece lectura selectiva.

**Supuesto operativo.** La información que alimenta Parquet debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa partial writes. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Schema evolution

Añadir, eliminar o cambiar tipos requiere compatibilidad y contratos.

**Supuesto operativo.** La información que alimenta Schema evolution debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa schema drift. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Reconciliación

Conteos, sumas y claves comparan origen/destino; una carga “exitosa” puede estar incompleta.

**Supuesto operativo.** La información que alimenta Reconciliación debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa rerun. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

### Lineage

Registra entradas, transformaciones y salidas para impacto y auditoría.

**Supuesto operativo.** La información que alimenta Lineage debe existir en el momento definido y conservar el grano del análisis. Si se estima un parámetro, su población de referencia y su estabilidad deben declararse.

**Diagnóstico asociado.** Usa duplicate keys. Formula por escrito el patrón esperado bajo un sistema sano, el patrón que señalaría mala especificación y el que señalaría un problema de datos.

**Consecuencia de diseño.** Decide dónde vive este estado en entrenamiento e inferencia, cómo se versiona y qué prueba impide usarlo fuera de contrato.

## Derivaciones, límites y unidades

### Control de reconciliación monetaria.

$$
\Delta_{monto}=\sum origen-\sum destino
$$

Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra. Deriva la expresión desde la definición cuando sea posible; después calcula un ejemplo de dos o tres observaciones y verifica el resultado con Python.

## Caso numérico o computacional

La tabla se escribe por partición reemplazable y se vuelve a leer. Conteos y suma neta deben coincidir exactamente. Convierte el caso en una tabla pequeña y calcula manualmente el baseline antes de ejecutar la implementación completa.

## Alternativas y trade-offs

- **DuckDB/Polars:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **Spark:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **Delta/Iceberg:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **CDC:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

- **orchestration:** puede mejorar una dimensión concreta, pero cambia supuestos, costo o mantenibilidad. Define un experimento de comparación y un criterio de abandono.

## Fallos que una solución senior debe anticipar

### duplicate keys
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### late data
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### small files
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### partial writes
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### schema drift
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.

### rerun
Describe el síntoma observable, confirma la causa con una prueba aislada, cuantifica su impacto y elige entre corregir datos, cambiar especificación, simplificar el método o detener el despliegue. Conserva la evidencia en el repositorio.
