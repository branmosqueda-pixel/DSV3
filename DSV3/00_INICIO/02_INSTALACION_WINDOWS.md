# Instalación en Windows 10/11

## 1. Instalar herramientas

Instala:

1. Git para Windows.
2. VS Code.
3. Anaconda o Miniconda de 64 bits.
4. Extensiones de VS Code: Python, Python Environments, Jupyter, GitLens, SQLTools o la extensión de SQL que uses, Docker cuando llegues al Nivel 6.
5. Docker Desktop en el Nivel 6. No es necesario al comenzar.

Reinicia la terminal después de instalar.

## 2. Copiar y abrir el proyecto

Evita rutas sincronizadas o con permisos restringidos. Ejemplo:

```powershell
mkdir C:\proyectos
cd C:\proyectos
# Descomprime aquí Data_Scientist_Senior_24_Meses.zip
cd Data_Scientist_Senior_24_Meses
code .
```

## 3. Crear el entorno base

Abre **Anaconda Prompt** o una terminal donde `conda` funcione:

```powershell
conda env create -f environment.yml
conda activate ds-senior
python -m pip install -e .
python scripts\verify_install.py
```

Si el entorno ya existe:

```powershell
conda env update -f environment.yml --prune
```

## 4. Seleccionar el intérprete en VS Code

1. `Ctrl+Shift+P`.
2. Ejecuta `Python: Select Interpreter`.
3. Selecciona `ds-senior` con Python 3.11.
4. Abre un notebook y selecciona el mismo kernel.

## 5. Regenerar datos

Los datos ya están incluidos. Para reconstruirlos con la misma semilla:

```powershell
python scripts\generate_all_data.py
python scripts\build_sqlite.py
```

## 6. Ejecutar pruebas

```powershell
pytest
ruff check src tests
```

## 7. PyTorch y GPU — instalar al llegar al Nivel 5

La GTX 1650 puede acelerar ejercicios moderados. El comando de PyTorch depende del driver y de la variante CUDA disponible. Consulta el selector oficial de PyTorch en ese momento y ejecuta el comando dentro del entorno `ds-senior-dl`.

```powershell
conda env create -f environment-dl.yml
conda activate ds-senior-dl
# Instala torch y torchvision con el comando del selector oficial.
python scripts\verify_gpu.py
```

No instales una versión de CUDA al azar. Si la GPU no funciona, todos los laboratorios incluyen un modo CPU con datasets reducidos.

## 8. Problemas comunes

### `conda` no se reconoce
Abre Anaconda Prompt o ejecuta `conda init powershell` y reinicia la terminal.

### VS Code usa otro Python
Comprueba:

```powershell
where python
python --version
python -c "import sys; print(sys.executable)"
```

### Prophet o LightGBM falla al instalar
Crea primero el entorno base sin ese paquete, actualiza `pip`, y luego instala desde `conda-forge`. Consulta `04_TROUBLESHOOTING.md`.

### Archivo bloqueado o PermissionError
Cierra Excel, Power BI o el proceso que tenga abierto el archivo. Evita trabajar directamente en unidades de red durante los ejercicios.
