from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

BASE = Path('/mnt/data')
WORK = Path('/tmp/v110work')

TOP_FILES = [
    'reader_baseline_local_basin_depth_profile_v110.py',
    'analyze_v110_baseline_local_basin_depth_profiling_audit.py',
    'validate_v110_outputs.py',
    'test_v110_baseline_local_basin_depth_profiling_audit.py',
]


def copy_if_different(src: Path, dst: Path) -> None:
    if src.resolve() == dst.resolve():
        return
    shutil.copy2(src, dst)


def main() -> None:
    for name in TOP_FILES:
        copy_if_different(WORK / name, BASE / name)
    subprocess.run(['python3', str(BASE / 'analyze_v110_baseline_local_basin_depth_profiling_audit.py')], check=True)
    subprocess.run(['python3', str(BASE / 'validate_v110_outputs.py')], check=True)


if __name__ == '__main__':
    main()
