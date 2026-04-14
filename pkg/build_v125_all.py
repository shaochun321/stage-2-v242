from __future__ import annotations
from pathlib import Path
import json

def _root() -> Path:
    here = Path(__file__).resolve().parent
    if (here / 'outputs').exists():
        return here
    fallback = Path('/mnt/data')
    if (fallback / 'outputs').exists():
        return fallback
    return here

# placeholder builder for v125 packaging audit
from validate_v125_outputs import main as validate_main
if __name__ == '__main__':
    validate_main()
