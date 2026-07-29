# Ejercicios paso a paso — Azure Machine Learning y comparación cloud

## Cómo trabajar

1. Lee `01_TEORIA_COMPLETA.md`, `01B_MANUAL_AMPLIADO.md` y `01C_TRATADO_TECNICO.md`.
2. Ejecuta `02_EJEMPLOS_RESUELTOS.ipynb` y modifica los ejemplos.
3. Resuelve estos ejercicios en orden.
4. Usa `ejercicios/PISTAS.md` después de un intento real.
5. Compara con `SOLUCIONES_V3/` únicamente al terminar.

**Pregunta central:** ¿Cómo mapear el ciclo de ML a servicios cloud con costos y gobierno?  
**Dataset/artefacto:** el artefacto indicado: **Capstone local**  
**Entrega final del módulo:** Arquitectura, IaC conceptual y plan de costos.


## Ejercicio 1 — Comprensión de conceptos

Responde con tus propias palabras, sin copiar definiciones:

1. ¿Qué problema resuelve este módulo?
2. Define **workspace, jobs, endpoints, costs**.
3. Para cada concepto, escribe un ejemplo correcto y un uso incorrecto.
4. Explica cómo sabrías que una implementación está funcionando.
5. Señala qué conclusión no podrías obtener únicamente con este método.

**Entrega:** `respuestas/01_conceptos.md`, entre 600 y 1,200 palabras.  
**Criterio:** cada definición debe incluir significado, propósito, supuesto y ejemplo.

## Ejercicio 2 — Reconocimiento del caso y los datos

**Situación:** Se diseña una arquitectura Azure y se compara con opciones locales y otros proveedores.

1. Localiza el artefacto indicado: **Capstone local**.
2. Define la unidad de observación y una clave candidata.
3. Enumera las variables necesarias para la tarea y las que podrían introducir fuga, sesgo o ambigüedad.
4. Registra forma, tipos, nulos, duplicados y rangos o, si no hay dataset, inventario de componentes y contratos.
5. Escribe cinco validaciones que deben pasar antes de continuar.

**Entrega:** `respuestas/02_reconocimiento.md` y, cuando aplique, `salidas/profile.csv`.  
**Criterio:** las validaciones deben ser comprobables, no frases vagas como “los datos deben estar bien”.

## Ejercicio 3 — Mapea entorno local a workspace, data assets, environments, compute, jobs, registry y endpoints

Mapea entorno local a workspace, data assets, environments, compute, jobs, registry y endpoints.

**Instrucciones de evidencia:**

- conserva el código o comandos usados;
- muestra la salida necesaria para verificar el resultado;
- responde qué observaste y por qué importa;
- registra un error encontrado y cómo lo corregiste;
- no uses la solución hasta haber guardado un intento.

**Entrega:** `respuestas/03_ejercicio.md` más el código o artefacto correspondiente.  
**Criterio:** la respuesta debe poder reproducirse desde la raíz del proyecto.

## Ejercicio 4 — Dibuja arquitectura con identidad administrada, Key Vault, Storage, ACR y monitoreo

Dibuja arquitectura con identidad administrada, Key Vault, Storage, ACR y monitoreo.

**Instrucciones de evidencia:**

- conserva el código o comandos usados;
- muestra la salida necesaria para verificar el resultado;
- responde qué observaste y por qué importa;
- registra un error encontrado y cómo lo corregiste;
- no uses la solución hasta haber guardado un intento.

**Entrega:** `respuestas/04_ejercicio.md` más el código o artefacto correspondiente.  
**Criterio:** la respuesta debe poder reproducirse desde la raíz del proyecto.

## Ejercicio 5 — Escribe pseudocódigo o YAML conceptual de un command job y un pipeline train→evaluate→register

Escribe pseudocódigo o YAML conceptual de un command job y un pipeline train→evaluate→register.

**Instrucciones de evidencia:**

- conserva el código o comandos usados;
- muestra la salida necesaria para verificar el resultado;
- responde qué observaste y por qué importa;
- registra un error encontrado y cómo lo corregiste;
- no uses la solución hasta haber guardado un intento.

**Entrega:** `respuestas/05_ejercicio.md` más el código o artefacto correspondiente.  
**Criterio:** la respuesta debe poder reproducirse desde la raíz del proyecto.

## Ejercicio 6 — Compara endpoint online, batch endpoint y ejecución programada para el caso

Compara endpoint online, batch endpoint y ejecución programada para el caso.

**Instrucciones de evidencia:**

- conserva el código o comandos usados;
- muestra la salida necesaria para verificar el resultado;
- responde qué observaste y por qué importa;
- registra un error encontrado y cómo lo corregiste;
- no uses la solución hasta haber guardado un intento.

**Entrega:** `respuestas/06_ejercicio.md` más el código o artefacto correspondiente.  
**Criterio:** la respuesta debe poder reproducirse desde la raíz del proyecto.

## Ejercicio 7 — Estima costos por cómputo, almacenamiento, endpoint ocioso y operación

Estima costos por cómputo, almacenamiento, endpoint ocioso y operación; incluye apagado automático.

**Instrucciones de evidencia:**

- conserva el código o comandos usados;
- muestra la salida necesaria para verificar el resultado;
- responde qué observaste y por qué importa;
- registra un error encontrado y cómo lo corregiste;
- no uses la solución hasta haber guardado un intento.

**Entrega:** `respuestas/07_ejercicio.md` más el código o artefacto correspondiente.  
**Criterio:** la respuesta debe poder reproducirse desde la raíz del proyecto.

## Ejercicio 8 — Crea tabla Azure/AWS/GCP por servicios equivalentes, integración, gobierno y portabilidad

Crea tabla Azure/AWS/GCP por servicios equivalentes, integración, gobierno y portabilidad.

**Instrucciones de evidencia:**

- conserva el código o comandos usados;
- muestra la salida necesaria para verificar el resultado;
- responde qué observaste y por qué importa;
- registra un error encontrado y cómo lo corregiste;
- no uses la solución hasta haber guardado un intento.

**Entrega:** `respuestas/08_ejercicio.md` más el código o artefacto correspondiente.  
**Criterio:** la respuesta debe poder reproducirse desde la raíz del proyecto.

## Ejercicio 9 — Síntesis del módulo

Responde:

1. ¿Qué baseline utilizaste?
2. ¿Qué evidencia demuestra que el método principal es mejor o más útil?
3. ¿Dónde falla o es inestable?
4. ¿Qué supuesto es más difícil de defender?
5. ¿Qué decisión tomarías y qué dato adicional podría cambiarla?

**Entrega:** `respuestas/SINTESIS.md`, máximo 500 palabras.  
**Criterio:** separa resultado técnico, interpretación y recomendación.
