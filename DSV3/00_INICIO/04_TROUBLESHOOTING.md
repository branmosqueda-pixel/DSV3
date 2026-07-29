# Diagnóstico de instalación

Sigue este orden y registra el comando exacto y el error completo.

1. Confirma el intérprete con `python -c "import sys; print(sys.executable)"`.
2. Confirma versión: `python --version` debe ser 3.11.x.
3. Confirma entorno: `conda info --envs`.
4. Actualiza herramientas: `python -m pip install --upgrade pip setuptools wheel`.
5. Prueba importar solo el paquete que falla.
6. Revisa si mezclaste `pip` de otro Python mediante `python -m pip --version`.
7. Borra y recrea el entorno si hay conflictos acumulados.
8. No modifiques el entorno `base` para resolver ejercicios.

## Comandos de diagnóstico

```powershell
python scriptserify_install.py
conda list
python -m pip check
pytest
```

## Registro de incidencia

Incluye:

- sistema operativo;
- salida de `python --version`;
- salida de `where python`;
- comando ejecutado;
- error completo, no solo la última línea;
- cambios realizados antes del error.
