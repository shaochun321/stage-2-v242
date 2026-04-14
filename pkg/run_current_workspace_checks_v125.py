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

import subprocess, sys

def run(cmd):
    print('+', ' '.join(cmd))
    subprocess.run(cmd, cwd=_root(), check=True)

def main() -> None:
    run([sys.executable, 'analyze_v125_translation_sign_source_evidence_field_divergence_audit.py'])
    run([sys.executable, 'validate_v125_outputs.py'])
    run(['pytest', '-q', 'test_v125_translation_sign_source_evidence_field_divergence_audit.py'])
    print('current workspace checks: OK')

if __name__ == '__main__':
    main()
