$ErrorActionPreference = "Stop"
conda activate ds-senior
python scripts\verify_install.py
python scripts\verify_project.py
python scripts\audit_course_v3.py
ruff check src tests scripts
pytest
