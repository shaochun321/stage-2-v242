
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ENV = dict(**os.environ) if False else None

TIER2 = [
    'tests/test_step21_lineages.py::test_step21_external_family_bias_and_signed_lineage_projections',
    'tests/test_step21_lineages.py::test_step21_propagation_tracks_preserve_transfer_smoothing_metadata',
]
TIER3 = [
    'tests/test_process_summary_atlas.py',
    'tests/test_process_summary_translation_sign_source_audit.py',
]

def run(args):
    cmd = [sys.executable, '-m', 'pytest', '-q', *args]
    return subprocess.call(cmd, cwd=ROOT)

if __name__ == '__main__':
    print('Running tier 2 threshold-sensitive historical tests...')
    rc2 = run(TIER2)
    print('Running tier 3 historical-output-dependent tests...')
    rc3 = run(TIER3)
    raise SystemExit(0 if (rc2 == 0 and rc3 == 0) else 1)
