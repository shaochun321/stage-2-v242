from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if not (ROOT / 'src').exists():
    ROOT = Path('/mnt/data')


def _load() -> dict:
    return json.loads((ROOT / 'stage1_frozen_ledger_branch_rationale_and_operation_modes_v120_analysis.json').read_text())


def test_v120_analysis_exists():
    assert (ROOT / 'stage1_frozen_ledger_branch_rationale_and_operation_modes_v120_analysis.json').exists()


def test_v120_full_core_present():
    data = _load()
    assert data['full_core_present'] is True
    assert data['interface_bundles_present'] is True


def test_v120_two_modes_declared():
    data = _load()
    assert set(data['execution_modes'].keys()) == {'full_core_mode', 'frozen_ledger_branch_mode'}


def test_v120_branch_does_not_replace_core():
    data = _load()
    assert data['governance_position']['frozen_ledger_branch_allowed'] is True
    assert data['governance_position']['frozen_ledger_branch_replaces_core'] is False


def test_v120_collected_tests_large_enough():
    data = _load()
    assert data['tests_collected_total'] >= 250


def test_v120_start_here_exists():
    assert (ROOT / 'START_HERE_STAGE1_v120.md').exists()
