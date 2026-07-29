# Ejercicios paso a paso — Entorno, terminal, Git y reproducibilidad

## Caso

El analista anterior generaba un resumen semanal desde `wine_transactions_raw.csv`, pero el script contenía una ruta absoluta de su computadora y nadie sabe qué entorno utilizó. Tu tarea es construir una versión que otra persona pueda ejecutar en Windows desde una copia del proyecto.

## Resultado final

Un repositorio de práctica con esta estructura:

```text
practica_modulo_01/
├─ data/sample_transactions.csv
├─ src/sales_summary.py
├─ tests/test_sales_summary.py
├─ reports/summary.csv
├─ environment.yml
└─ README.md
```

### Ejercicio 1 — Fundamentos

Responde:

1. ¿Qué diferencia hay entre entorno, proyecto y ejecución?
2. ¿Por qué una ruta absoluta impide portabilidad?
3. ¿Qué guarda un commit y qué función tiene el staging area?
4. ¿Para qué usarías una rama?
5. ¿Qué evidencia necesitas para afirmar que el análisis es reproducible?

**Entrega:** `respuestas/01_fundamentos.md`.

### Ejercicio 2 — Diagnóstico del entorno

En Anaconda Prompt o terminal de VS Code ejecuta:

```powershell
python --version
where python
conda info --envs
python -c "import sys; print(sys.executable)"
```

Después abre un notebook y ejecuta:

```python
import sys
print(sys.executable)
```

Responde si ambos ejecutables coinciden y cómo seleccionarías el intérprete correcto en VS Code.

**Entrega:** `respuestas/02_entorno.md` con las salidas relevantes.

### Ejercicio 3 — Inspección y muestra reproducible

Usa `DATOS/raw/wine_transactions_raw.csv`.

1. Carga el archivo con pandas.
2. Calcula filas, columnas, transacciones únicas, duplicados exactos y nulos por columna.
3. Crea una muestra de exactamente 500 filas con `random_state=20260727`.
4. Guarda la muestra como `practica_modulo_01/data/sample_transactions.csv`.
5. Verifica con un `assert` que tenga 500 filas.

**Preguntas:** ¿qué representa una fila?, ¿`transaction_id` es único?, ¿qué columnas necesita el resumen?

### Ejercicio 4 — Script portable

Crea `src/sales_summary.py` con funciones:

```python
def load_transactions(path: Path) -> pd.DataFrame: ...
def build_summary(df: pd.DataFrame) -> pd.DataFrame: ...
def main() -> int: ...
```

El script debe recibir `--input` y `--output` y generar una fila con:

- `rows`;
- `columns`;
- `unique_transactions`;
- `net_sales_total`;
- `exact_duplicates`.

Debe crear la carpeta de salida si no existe y terminar con código 0.

### Ejercicio 5 — Pruebas

Crea `tests/test_sales_summary.py`. Comprueba:

1. la salida tiene una fila;
2. `rows` coincide con el DataFrame;
3. `unique_transactions <= rows`;
4. `net_sales_total >= 0`;
5. si falta `net_sales`, la función lanza `ValueError`;
6. la muestra no modifica el raw.

Ejecuta `pytest -q` desde `practica_modulo_01`.

### Ejercicio 6 — Git

Inicializa el repositorio y realiza estos commits, adaptando mensajes si es necesario:

```text
chore: initialize project structure
feat: add reproducible sample creation
feat: add sales summary CLI
 test: add summary validation tests
 docs: document setup and execution
```

Crea la rama `fix/relative-paths`, introduce o identifica una ruta absoluta, corrígela con `pathlib`, realiza un commit y fusiona la rama. Guarda `git log --oneline --graph --all` en `respuestas/06_git.md`.

### Ejercicio 7 — Entorno y hash

1. Crea `environment.yml` con Python 3.11, pandas y pytest.
2. Calcula SHA-256 de la muestra.
3. Documenta en README cómo crear el entorno y ejecutar:

```powershell
python src/sales_summary.py --input data/sample_transactions.csv --output reports/summary.csv
pytest -q
```

### Ejercicio 8 — Prueba de reproducción

Cierra terminal y Jupyter. Abre una terminal nueva, activa el entorno y ejecuta únicamente los comandos del README. Registra:

- si se creó `reports/summary.csv`;
- si pasaron las pruebas;
- hash del dato;
- versión de Python;
- cualquier paso que tuviste que adivinar.

Si tuviste que adivinar algo, corrige el README y repite.

### Ejercicio 9 — Síntesis

En máximo 400 palabras responde:

- qué problema causaba la versión no reproducible;
- qué artefactos lo corrigen;
- qué no garantiza todavía esta práctica;
- cómo aplicarás este patrón en los demás módulos.

**Aprobación:** 80/100 y reproducción exitosa desde una terminal nueva.
