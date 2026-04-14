from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run(script: str) -> None:
    subprocess.run([sys.executable, script], cwd=ROOT, check=True)


def main() -> None:
    for script in [
        'analyze_v119_full_core_reanchor.py',
        'validate_v119_outputs.py',
    ]:
        run(script)


if __name__ == '__main__':
    main()
