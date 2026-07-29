# Casos resueltos y derivaciones — Fundamentos de series de tiempo

## Caso 1. Resolución guiada del problema central

**Contexto:** Ventas diarias contienen tendencia, patrón semanal, festivos y ruido.

**Pregunta:** ¿Cómo describir dependencia temporal antes de pronosticar?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** La serie agregada se regulariza a frecuencia diaria, se descompone con periodo 7 y se calculan ADF y ACF hasta 7.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Índice temporal, Tendencia, Estacionalidad. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con STL. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Descomposición aditiva.

$$
y_t=T_t+S_t+R_t
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Autocorrelación de rezago k.

$$
\rho_k=Corr(y_t,y_{t-k})
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

### Primera diferencia.

$$
\Delta y_t=y_t-y_{t-1}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Verifica frecuencia, fechas faltantes, duplicadas y zonas horarias.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Grafica serie, tendencia, estacionalidad semanal/anual y autocorrelación.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Crea baselines naïve, seasonal naïve y media móvil.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Diseña backtesting rolling con horizonte y ventana compatibles con la decisión.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Construye lags y features calendario sin usar información futura.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Identifica un cambio estructural y evalúa cómo afecta el entrenamiento histórico.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Índice temporal aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Tendencia aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Estacionalidad aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Autocorrelación aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Estacionariedad aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Descomposición aunque la métrica global fuera buena?
