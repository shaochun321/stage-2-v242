from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict


def _find_root() -> Path:
    here = Path(__file__).resolve()
    for candidate in [here.parents[2], Path.cwd(), Path('/mnt/data')]:
        if (candidate / 'stage1_minimal_reader_probe_snapshots_v98_analysis.json').exists():
            return candidate
    return here.parents[2]


def build_registry() -> Dict[str, Any]:
    root = _find_root()
    data = json.loads((root / 'stage1_minimal_reader_probe_snapshots_v98_analysis.json').read_text(encoding='utf-8'))
    return {
        'snapshot_registry': data['snapshot_registry'],
        'validation': data.get('snapshot_validation', {}),
        'state_trace_examples': data['state_trace_examples'],
        'authoritative_reading': data['authoritative_reading'],
    }
