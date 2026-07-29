# Ejercicios paso a paso — Pruebas de hipótesis y tamaño de efecto

## Cómo trabajar

1. Lee `01_TEORIA_COMPLETA.md`, `01B_MANUAL_AMPLIADO.md` y `01C_TRATADO_TECNICO.md`.
2. Ejecuta `02_EJEMPLOS_RESUELTOS.ipynb` y modifica los ejemplos.
3. Resuelve estos ejercicios en orden.
4. Usa `ejercicios/PISTAS.md` después de un intento real.
5. Compara con `SOLUCIONES_V3/` únicamente al terminar.

**Pregunta central:** ¿Cómo evaluar evidencia sin confundir significancia con impacto?  
**Dataset/artefacto:** `DATOS/clean/marketing_ab_test.csv`  
**Entrega final del módulo:** Informe estadístico con tamaño de efecto y limitaciones.


## Ejercicio 1 — Comprensión de conceptos

Responde con tus propias palabras, sin copiar definiciones:

1. ¿Qué problema resuelve este módulo?
2. Define **t-test, chi-cuadrada, Mann-Whitney, efecto, múltiples pruebas**.
3. Para cada concepto, escribe un ejemplo correcto y un uso incorrecto.
4. Explica cómo sabrías que una implementación está funcionando.
5. Señala qué conclusión no podrías obtener únicamente con este método.

**Entrega:** `respuestas/01_conceptos.md`, entre 600 y 1,200 palabras.  
**Criterio:** cada definición debe incluir significado, propósito, supuesto y ejemplo.

## Ejercicio 2 — Reconocimiento del caso y los datos

**Situación:** Una promoción parece mejorar conversión, pero debe determinarse si la diferencia es compatible con azar y si vale económicamente.

1. Localiza `DATOS/clean/marketing_ab_test.csv`.
2. Define la unidad de observación y una clave candidata.
3. Enumera las variables necesarias para la tarea y las que podrían introducir fuga, sesgo o ambigüedad.
4. Registra forma, tipos, nulos, duplicados y rangos o, si no hay dataset, inventario de componentes y contratos.
5. Escribe cinco validaciones que deben pasar antes de continuar.

**Entrega:** `respuestas/02_reconocimiento.md` y, cuando aplique, `salidas/profile.csv`.  
**Criterio:** las validaciones deben ser comprobables, no frases vagas como “los datos deben estar bien”.

## Ejercicio 3 — Escribe H0, H1, unidad experimental, métrica primaria y dirección del efecto antes de observar resultados

Escribe H0, H1, unidad experimental, métrica primaria y dirección del efecto antes de observar resultados.

**Instrucciones de evidencia:**

- conserva el código o comandos usados;
- muestra la salida necesaria para verificar el resultado;
- responde qué observaste y por qué importa;
- registra un error encontrado y cómo lo corregiste;
- no uses la solución hasta haber guardado un intento.

**Entrega:** `respuestas/03_ejercicio.md` más el código o artefacto correspondiente.  
**Criterio:** la respuesta debe poder reproducirse desde la raíz del proyecto.

## Ejercicio 4 — Compara conversión entre variantes con prueba de proporciones y reporta diferencia absoluta, relativa e intervalo

Compara conversión entre variantes con prueba de proporciones y reporta diferencia absoluta, relativa e intervalo.

**Instrucciones de evidencia:**

- conserva el código o comandos usados;
- muestra la salida necesaria para verificar el resultado;
- responde qué observaste y por qué importa;
- registra un error encontrado y cómo lo corregiste;
- no uses la solución hasta haber guardado un intento.

**Entrega:** `respuestas/04_ejercicio.md` más el código o artefacto correspondiente.  
**Criterio:** la respuesta debe poder reproducirse desde la raíz del proyecto.

## Ejercicio 5 — Compara ingresos con Welch t y Mann–Whitney

Compara ingresos con Welch t y Mann–Whitney; explica qué pregunta responde cada prueba.

**Instrucciones de evidencia:**

- conserva el código o comandos usados;
- muestra la salida necesaria para verificar el resultado;
- responde qué observaste y por qué importa;
- registra un error encontrado y cómo lo corregiste;
- no uses la solución hasta haber guardado un intento.

**Entrega:** `respuestas/05_ejercicio.md` más el código o artefacto correspondiente.  
**Criterio:** la respuesta debe poder reproducirse desde la raíz del proyecto.

## Ejercicio 6 — Calcula tamaño de efecto y tradúcelo a ingreso esperado por 10,000 usuarios

Calcula tamaño de efecto y tradúcelo a ingreso esperado por 10,000 usuarios.

**Instrucciones de evidencia:**

- conserva el código o comandos usados;
- muestra la salida necesaria para verificar el resultado;
- responde qué observaste y por qué importa;
- registra un error encontrado y cómo lo corregiste;
- no uses la solución hasta haber guardado un intento.

**Entrega:** `respuestas/06_ejercicio.md` más el código o artefacto correspondiente.  
**Criterio:** la respuesta debe poder reproducirse desde la raíz del proyecto.

## Ejercicio 7 — Simula 20 métricas nulas para observar falsos positivos y aplica Holm o Benjamini–Hochberg

Simula 20 métricas nulas para observar falsos positivos y aplica Holm o Benjamini–Hochberg.

**Instrucciones de evidencia:**

- conserva el código o comandos usados;
- muestra la salida necesaria para verificar el resultado;
- responde qué observaste y por qué importa;
- registra un error encontrado y cómo lo corregiste;
- no uses la solución hasta haber guardado un intento.

**Entrega:** `respuestas/07_ejercicio.md` más el código o artefacto correspondiente.  
**Criterio:** la respuesta debe poder reproducirse desde la raíz del proyecto.

## Ejercicio 8 — Audita un análisis con exclusiones post hoc, múltiples cortes y parada temprana

Audita un análisis con exclusiones post hoc, múltiples cortes y parada temprana; enumera correcciones.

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
