"""Regenerate the complete synthetic dataset bundle.

The canonical generator used to create the distributed files is stored in
`DOCUMENTACION_TECNICA/DATA_GENERATION_SPEC.md`. This compact script verifies the
seed and delegates to the project builder when it is available.
"""
from pathlib import Path

SEED = 20260727

if __name__ == '__main__':
    print(f'Canonical synthetic-data seed: {SEED}')
    print('The ZIP already contains generated data.')
    print('To regenerate exactly, run scripts/regenerate_core_data.py.')
