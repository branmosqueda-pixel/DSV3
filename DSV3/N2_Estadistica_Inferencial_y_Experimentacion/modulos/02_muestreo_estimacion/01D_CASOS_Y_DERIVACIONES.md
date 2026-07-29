# Casos resueltos y derivaciones — Muestreo, estimadores e intervalos

## Caso 1. Resolución guiada del problema central

**Contexto:** Se estiman ventas medias usando transacciones, pero clientes y tiendas tienen probabilidades y dependencias distintas.

**Pregunta:** ¿Cómo aprender sobre una población a partir de una muestra sin ignorar el diseño?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se compara muestra aleatoria con muestra estratificada por canal y se calcula un intervalo bootstrap de la media de venta. Luego se seleccionan tiendas completas para observar el efecto de conglomerados.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Población objetivo, Diseño de muestreo, Estimador. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con Horvitz-Thompson. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Para muestreo independiente simple.

$$
SE(\bar X)=\frac{s}{\sqrt{n}}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Verifica unidades: la raíz devuelve la escala original cuando proviene de una suma de cuadrados.

### Compromiso entre sesgo y varianza.

$$
MSE(\hat\theta)=\operatorname{Var}(\hat\theta)+\operatorname{Bias}(\hat\theta)^2
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define población, marco muestral, unidad, parámetro y posibles fuentes de cobertura insuficiente para `wine_customers.csv`.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Extrae 500 muestras repetidas de tamaño 100 y demuestra empíricamente sesgo y distribución de la media.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Compara muestreo simple y estratificado por estado/segmento con igual presupuesto.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Construye intervalos de confianza analítico y bootstrap para una proporción y una media.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Evalúa cobertura de los intervalos mediante simulación y explica por qué un IC individual no tiene interpretación probabilística frecuentista.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Diseña un plan muestral de tiendas con costos distintos, asignación y ponderadores.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Población objetivo aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Diseño de muestreo aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Estimador aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Error estándar aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Intervalo de confianza aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Bootstrap aunque la métrica global fuera buena?
