# Casos resueltos y derivaciones — Pruebas de hipótesis y tamaño de efecto

## Caso 1. Resolución guiada del problema central

**Contexto:** Dos variantes de campaña presentan medias distintas; se debe separar magnitud, ruido, supuestos y multiplicidad.

**Pregunta:** ¿Cómo evaluar evidencia contra una hipótesis sin reducir la decisión a p < 0.05?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se ejecutan Welch y Mann–Whitney para revenue, se calcula Cohen d y se repiten pruebas por tienda con ajuste Benjamini–Hochberg.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Hipótesis nula, p-valor, Errores I y II. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con permutation tests. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Estadístico de Welch.

$$
t=\frac{\bar X_1-\bar X_2}{\sqrt{s_1^2/n_1+s_2^2/n_2}}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Verifica unidades: la raíz devuelve la escala original cuando proviene de una suma de cuadrados.

### Cohen d, sensible a la escala y distribución.

$$
d=\frac{\bar X_2-\bar X_1}{s_p}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica numerador, denominador y casos en que el denominador puede ser cero o muy pequeño.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Escribe H0, H1, unidad experimental, métrica primaria y dirección del efecto antes de observar resultados.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Compara conversión entre variantes con prueba de proporciones y reporta diferencia absoluta, relativa e intervalo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Compara ingresos con Welch t y Mann–Whitney.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Calcula tamaño de efecto y tradúcelo a ingreso esperado por 10,000 usuarios.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Simula 20 métricas nulas para observar falsos positivos y aplica Holm o Benjamini–Hochberg.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Audita un análisis con exclusiones post hoc, múltiples cortes y parada temprana.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Hipótesis nula aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de p-valor aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Errores I y II aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Welch aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Pruebas no paramétricas aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Tamaño de efecto aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Múltiples pruebas aunque la métrica global fuera buena?
