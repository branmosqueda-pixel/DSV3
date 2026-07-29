# Data Scientist Senior — Ruta V3 profesional de 24 meses

Programa autodidacta de siete niveles y 104 semanas para evolucionar desde analista de datos hacia responsabilidades de Data Scientist senior. El contenido combina estadística, matemáticas, machine learning, deep learning, ingeniería, MLOps, Azure, causalidad, producto y liderazgo técnico.

## Qué distingue a la V3

La V3 corrige la auditoría realizada sobre la versión anterior:

- los 46 notebooks de ejemplos ejecutan métodos reales;
- las 46 soluciones oficiales contienen código verificable, no instrucciones impresas;
- boosting entrena Random Forest, XGBoost y LightGBM;
- supervivencia cubre Kaplan–Meier, log-rank, Cox PH, proporcionalidad y riesgo por horizonte;
- FastAPI incluye una API funcional, pruebas y un Dockerfile real;
- N7 contiene implementaciones y artefactos para causalidad, experimentación, diseño de sistemas, gobierno, producto, liderazgo y capstone;
- la teoría se reescribió de forma proporcional a la complejidad del tema;
- todas las fórmulas Markdown/LaTeX fueron auditadas;
- cada ejercicio tiene trazabilidad hacia la solución y evidencia esperada.

## Cobertura

- 7 niveles.
- 104 semanas.
- 46 módulos.
- 184 archivos teóricos principales.
- Más de 226,000 palabras de teoría local.
- 46 notebooks de ejemplos resueltos.
- 46 notebooks de solución oficial.
- Laboratorios guiados, ejercicios, retos, autoevaluaciones y proyectos integradores.
- Datasets sintéticos de retail de vinos, fintech, marketing, supervivencia, manufactura, NLP y visión.
- Base SQLite, scripts de regeneración y entornos reproducibles.

## Cómo empezar

Extrae el ZIP en una ruta corta, por ejemplo:

```text
C:\DSV3
```

Abre la carpeta `DSV3` en VS Code y lee en este orden:

```text
README.md
LEEME_EXTRACCION_WINDOWS.txt
00_INICIO/02_INSTALACION_WINDOWS.md
00_INICIO_V3/01_METODO_DE_ESTUDIO.md
00_INICIO_V3/02_COMO_LEER_LA_TEORIA.md
00_INICIO_V3/03_CRITERIOS_DE_CALIDAD.md
PLAN_104_SEMANAS.md
```

Después crea el entorno:

```powershell
conda env create -f environment.yml
conda activate ds-senior
python -m pip install -e .
python scripts\verify_install.py
python scripts\audit_course_v3.py
pytest
```

## Orden dentro de cada módulo

```text
00_COMIENZA_AQUI.md
01_TEORIA_COMPLETA.md
01B_MANUAL_AMPLIADO.md
01C_TRATADO_TECNICO.md
01D_CASOS_Y_DERIVACIONES.md
02_EJEMPLOS_RESUELTOS.ipynb
03_EJERCICIOS_PASO_A_PASO.md
08_MAPA_EJERCICIOS_SOLUCION.md
ejercicios/02_LABORATORIO_GUIADO.ipynb
ejercicios/03_RETO_APLICADO.md
04_AUTOEVALUACION.md
```

Consulta `SOLUCIONES_V3` únicamente después de guardar un intento propio.

## Principio pedagógico

Los ejercicios cerrados enseñan el método con instrucciones concretas. Los retos exigen transferencia con menos ayuda. Los proyectos integradores simulan situaciones profesionales abiertas en las que debes decidir qué técnica utilizar y defender la decisión.

## Requisitos de avance

- 80% mínimo en autoevaluación y examen.
- Laboratorio terminado.
- Reto aplicado revisado.
- Proyecto integrador aprobado antes de avanzar de nivel.
- Capacidad de explicar el método, sus supuestos, sus fallos y su impacto.

## Validación

La auditoría estructural está en `AUDITORIA/REPORTE_AUDITORIA_ESTRUCTURAL.md`. El script `scripts/audit_course_v3.py` comprueba estructura, teoría, sintaxis, ausencia de stubs, fórmulas y cobertura de los módulos críticos.

Para ejecutar notebooks automáticamente:

```powershell
python scripts\run_notebook_smoke_tests.py --level N1
```

Las actividades de Docker y Azure requieren respectivamente Docker Desktop y credenciales/recursos de Azure.
