# Casos resueltos y derivaciones — Python profesional para análisis

## Caso 1. Resolución guiada del problema central

**Contexto:** Un notebook mezcla lectura, limpieza, cálculos y exportación en una sola celda; un cambio pequeño rompe todo y nadie sabe qué parte probar.

**Pregunta:** ¿Cómo pasar de un script que funciona una vez a código legible, comprobable y mantenible?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se implementa una función top_products que recibe un DataFrame y una configuración inmutable. La lectura valida columnas, el cálculo no escribe archivos y una prueba con tres filas verifica el orden esperado.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Responsabilidad única, Contratos, Estado y efectos secundarios. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con protocols y generics. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

Este módulo no depende de una fórmula única. Sustituye la derivación algebraica por una derivación de contrato: entrada → validación → estado → salida → fallo. Dibuja el flujo y señala dónde puede existir información futura, estado compartido o un cambio de versión.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Carga `wine_products.csv` y define con ejemplos las reglas de margen bruto, IVA simulado y validación de precio que implementará el paquete.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Separa el código en funciones puras: `calculate_margin`, `calculate_tax`, `validate_product` y `summarize_catalog`.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Crea excepciones específicas para costo negativo, precio menor al costo y capacidad inválida.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Añade logging para contar registros válidos, advertencias y errores sin imprimir datos sensibles.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Escribe pruebas parametrizadas para límites: cero, valores faltantes, precio igual al costo, capacidad 750 ml y alcohol fuera de rango.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Crea una CLI que reciba archivo de entrada y ruta de salida y genere `catalog_quality_report.csv` sin depender del directorio actual.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Responsabilidad única aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Contratos aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Estado y efectos secundarios aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Excepciones aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Logging aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Pruebas aunque la métrica global fuera buena?
