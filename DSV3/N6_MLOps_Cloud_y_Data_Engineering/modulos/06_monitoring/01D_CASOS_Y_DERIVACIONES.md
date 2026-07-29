# Casos resueltos y derivaciones — Monitoreo de datos, modelos y decisiones

## Caso 1. Resolución guiada del problema central

**Contexto:** La distribución de solicitudes de crédito cambia respecto al entrenamiento.

**Pregunta:** ¿Cómo detectar degradación y asociar cada alerta con una acción?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se comparan base y shifted con PSI y KS para cinco variables; se clasifica severidad y se genera una acción.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Service monitoring, Data quality, Data drift. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con Evidently. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Population Stability Index.

$$
PSI=\sum_b(a_b-e_b)\ln\frac{a_b}{e_b}
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Revisa qué índices se suman, qué cantidad se promedia y cómo cambia la escala al duplicar el tamaño de muestra.

### Distancia KS.

$$
D_{KS}=\sup_x|F_1(x)-F_2(x)|
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Define SLIs/SLOs de disponibilidad, latencia, errores, calidad y desempeño del modelo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Compara distribución original y shifted con PSI/KS u otras métricas apropiadas.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Monitorea schema, nulos, rangos, categorías nuevas y volumen antes de drift estadístico.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Distingue data drift, concept drift y performance drift con ejemplos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Diseña alertas con severidad, ventana, propietario y acción.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Escribe runbook para investigar, mitigar, revertir y reentrenar sin automatización ciega.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Service monitoring aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Data quality aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Data drift aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Concept drift aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Performance monitoring aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de PSI aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Alert design aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Retraining aunque la métrica global fuera buena?
