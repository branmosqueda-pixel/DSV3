# Casos resueltos y derivaciones — Azure Machine Learning y operación cloud

## Caso 1. Resolución guiada del problema central

**Contexto:** El entrenamiento se define como command job y el modelo se publicará en managed online endpoint.

**Pregunta:** ¿Cómo traducir un experimento local a recursos, jobs y endpoints gobernados en Azure?

1. Define una fila y una clave. 2. Fija fecha de corte y población. 3. Especifica baseline. 4. Aplica el método. 5. Ejecuta diagnósticos. 6. Traduce el resultado a decisión. 7. Declara qué dato podría cambiarla.

**Resolución esperada:** Se crean job.yml y endpoint.yml con schemas oficiales y un submit_job.py usando MLClient. La validación local es ejecutable; el envío requiere credenciales reales.

## Caso 2. Caso frontera

Modifica una condición central: reduce la muestra, introduce una categoría nueva, cambia el periodo, altera la prevalencia o viola un supuesto. Anticipa cómo se comportarán Workspace, Data asset, Environment. Ejecuta después y compara con la predicción. El objetivo es aprender el mecanismo, no encontrar una cifra favorable.

## Caso 3. Decisión bajo restricción

Impón una restricción realista de latencia, capacidad, presupuesto, explicabilidad o riesgo. Compara el método principal con pipelines. Construye una tabla con desempeño, incertidumbre, costo, operación y riesgo. Elige una alternativa y escribe qué cambio de restricción alteraría tu elección.

## Derivaciones y comprobaciones manuales

### Estimación que debe validarse con precios de la región elegida.

$$
costo\ mensual\approx horas\ de\ compute\times tarifa+storage+requests
$$

Escribe el significado de cada símbolo, sustituye valores pequeños, verifica unidades y reproduce el cálculo con una celda de Python. Identifica las unidades de cada símbolo, calcula un caso pequeño a mano y estudia el comportamiento cuando un parámetro toma valores extremos.

## Relación con los ejercicios

- **Ejercicio 1: Comprensión de conceptos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 2: Reconocimiento del caso y los datos.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 3: Mapea entorno local a workspace, data assets, environments, compute, jobs, registry y endpoints.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 4: Dibuja arquitectura con identidad administrada, Key Vault, Storage, ACR y monitoreo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 5: Escribe pseudocódigo o YAML conceptual de un command job y un pipeline train→evaluate→register.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 6: Compara endpoint online, batch endpoint y ejecución programada para el caso.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 7: Estima costos por cómputo, almacenamiento, endpoint ocioso y operación.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 8: Crea tabla Azure/AWS/GCP por servicios equivalentes, integración, gobierno y portabilidad.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

- **Ejercicio 9: Síntesis del módulo.** Identifica qué concepto demuestra, qué archivo entrega y qué evidencia permitiría a otra persona corregirlo.

## Preguntas de defensa

- ¿Qué resultado te haría desconfiar de Workspace aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Data asset aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Environment aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Compute aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Command job aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Managed endpoint aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Identity y RBAC aunque la métrica global fuera buena?

- ¿Qué resultado te haría desconfiar de Cost governance aunque la métrica global fuera buena?
