# Modo offline y portabilidad

El ZIP incluye datos, notebooks, scripts y base SQLite. No incluye instaladores ni paquetes binarios porque dependen del sistema operativo, arquitectura, driver y fecha.

## Preparar una computadora con internet para otra sin internet

En la computadora con internet:

```powershell
conda activate ds-senior
mkdir offline_wheels
python -m pip download -r requirements.txt -d offline_wheels
```

Copia el proyecto y `offline_wheels` a la computadora destino. En destino:

```powershell
python -m venv .venv
.\.venv\Scripts\activate
python -m pip install --no-index --find-links offline_wheels -r requirements.txt
python -m pip install -e .
```

Advertencias:

- Los wheels deben coincidir con Windows 64 bits y Python 3.11.
- PyTorch con GPU requiere preparar por separado las ruedas compatibles y mantener el driver NVIDIA.
- Docker, Azure, scraping, APIs externas y algunos ejercicios de nube requieren internet.
- Los laboratorios principales de Niveles 1–5 pueden realizarse localmente con los datos incluidos.
