# Cambios de la V3 profesional

## 1. Eliminación de notebooks stub

Se sustituyeron los 46 ejemplos y las 46 soluciones oficiales por notebooks con código sustantivo. La auditoría rechaza notebooks cuyo contenido real sea insuficiente o que se limiten a imprimir instrucciones.

Correcciones destacadas:

- `06_ensembles_boosting`: entrenamiento, evaluación, serialización y benchmark de Random Forest, XGBoost y LightGBM.
- `05_supervivencia`: Kaplan–Meier, log-rank, Cox PH, intervalos de hazard ratios, diagnóstico de riesgos proporcionales y supervivencia a 3/6/12 meses.
- `04_api_docker`: FastAPI, Pydantic, lifespan, endpoints de salud/disponibilidad/versión/predicción, TestClient, latencia y Dockerfile no root.
- N7: causalidad, experimentación avanzada, diseño de sistemas, gobernanza, producto, liderazgo, portafolio y capstone con artefactos reales.

## 2. Soluciones oficiales trazables

Cada módulo incluye en `SOLUCIONES_V3`:

- notebook ejecutable;
- respuestas y criterios de corrección;
- archivo JSON de evidencia;
- proyecto o script adicional cuando el tema lo requiere.

Cada módulo contiene `08_MAPA_EJERCICIOS_SOLUCION.md`, que vincula ejercicios, entregables y evidencia.

## 3. Teoría reconstruida

La teoría ya no tiene una longitud artificialmente uniforme. Cada módulo posee cuatro capas:

1. teoría completa;
2. manual ampliado;
3. tratado técnico;
4. casos y derivaciones.

La cobertura total supera 226,000 palabras. Los módulos complejos reciben más desarrollo que los introductorios. Boosting, supervivencia, causalidad, API, diseño de sistemas y diferenciadores senior incluyen derivaciones y casos adicionales.

## 4. Fórmulas corregidas

Se eliminaron dobles escapes de comandos LaTeX y se incorporó una validación automática para evitar regresiones.

## 5. Correcciones encontradas durante ejecución

Además de la revisión original, las pruebas detectaron y corrigieron:

- una referencia incorrecta a una tabla SQLite;
- etiquetas de variantes A/B que no coincidían con los datos reales;
- un diagnóstico de influencia innecesariamente lento;
- un muestreo estratificado que perdía la columna de grupo;
- un error de comparación NumPy en anomalías;
- un corte vacío en backtesting;
- una llamada incorrecta a `numpy.random.normal`;
- tuning excesivamente pesado para el hardware objetivo.

## 6. Portabilidad

La raíz interna es `DSV3` y la ruta interna máxima auditada es de 121 caracteres. Se recomienda extraer en `C:\DSV3` o `D:\DSV3`.
