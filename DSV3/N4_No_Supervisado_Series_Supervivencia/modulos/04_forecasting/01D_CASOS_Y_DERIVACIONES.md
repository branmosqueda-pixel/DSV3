# Casos resueltos y derivaciones — Forecasting y backtesting

## Caso 1. Resolución guiada del problema central

**Contexto:** Se pronostican 28 días de ventas y se comparan último valor, estacional ingenuo y SARIMAX.

**Pregunta:** ¿Cómo estimar demanda futura con evaluación temporal y baselines difíciles de vencer?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se reserva el último bloque de 28 días. SARIMAX(1,1,1)(1,0,1,7) se compara con dos baselines y el estacional se evalúa en tres cortes.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Horizonte, Baseline naïve, Backtesting. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con Prophet. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### ARMA simplificado.

$$
y_t=c+\sum_{i=1}^{p}\phi_i y_{t-i}+\varepsilon_t+\sum_{j=1}^{q}\theta_j\varepsilon_{t-j}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra.

### Escala relativa al naïve.

$$
MASE=\frac{MAE_{modelo}}{MAE_{naive\ in-sample}}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define horizonte, frecuencia, nivel de agregación, momento de emisión y costo de sobre/subpronóstico.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Compara naïve, seasonal naïve, ETS, SARIMAX y Prophet bajo los mismos cortes.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Reporta MAE, RMSE, sMAPE y sesgo por horizonte/tienda.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Diagnostica residuos y cobertura de intervalos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Evalúa pronóstico recursivo y directo cuando aplique y registra costo computacional.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Convierte el forecast en una regla simple de inventario y simula stockouts/exceso.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Horizonte aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Baseline naïve aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Backtesting aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de ARIMA aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de SARIMAX aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Intervalos aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Métricas aunque la métrica global fuera buena?
