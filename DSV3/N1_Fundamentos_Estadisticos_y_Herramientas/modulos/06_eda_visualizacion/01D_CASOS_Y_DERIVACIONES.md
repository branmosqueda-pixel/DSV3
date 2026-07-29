# Casos resueltos y derivaciones — Análisis exploratorio y visualización

## Caso 1. Resolución guiada del problema central

**Contexto:** Las ventas agregadas parecen estables, pero canales y fechas esconden colas, promociones y valores extremos.

**Pregunta:** ¿Qué estructura, anomalías y segmentos existen antes de modelar?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se construye un resumen con percentiles 1 y 99, una serie diaria y una tabla por canal. Los extremos se separan para inspección y se evita declarar fraude o error sin evidencia.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Distribución, Segmentación, Temporalidad. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con ECDF. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Dispersión robusta.

$$
IQR=Q_{0.75}-Q_{0.25}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Regla descriptiva para banderas; no criterio automático de borrado.

$$
[Q_1-1.5IQR,\ Q_3+1.5IQR]
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Formula cinco preguntas de negocio sobre ventas, producto, tienda, canal y cliente antes de crear gráficos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Crea una tabla de calidad y estadísticas robustas: mediana, IQR, percentiles y proporción de ceros/nulos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Construye gráficos univariados, bivariados y temporales.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Investiga tres aparentes outliers y decide conservar, corregir o excluir con evidencia.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Crea una segmentación por región/canal y evita promedios agregados que oculten composiciones distintas.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Diseña una página de Power BI y un informe Python que comuniquen la misma conclusión, incluyendo incertidumbre y limitaciones.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Distribución aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Segmentación aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Temporalidad aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Valores extremos aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Gramática visual aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de EDA y confirmación aunque la métrica global fuera buena?
