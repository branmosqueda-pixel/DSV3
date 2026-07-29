$ErrorActionPreference = "Stop"
Write-Host "Creating ds-senior environment..."
conda env create -f environment.yml
conda activate ds-senior
python -m pip install -e .
python scripts\verify_install.py
Write-Host "Setup completed. Select the ds-senior interpreter in VS Code."
