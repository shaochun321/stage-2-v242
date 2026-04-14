from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import reader_runtime_emulator_v99 as v99  # type: ignore


def test_baseline_local_outcomes_match_v98_boundary() -> None:
    run = v99.run_baseline_branch('local_only')
    assert [w.outcome for w in run.windows] == ['semantic_miss', 'semantic_miss', 'semantic_miss', 'support_exit']
    assert run.summary['phi_cover_ratio'] == 0.0
    assert run.summary['semantic_error_ratio'] == 0.75
    assert run.summary['support_exit_ratio'] == 0.25


def test_baseline_full_outcomes_match_v98_boundary() -> None:
    run = v99.run_baseline_branch('full_branch')
    assert [w.outcome for w in run.windows] == ['semantic_miss', 'support_exit', 'support_exit', 'support_exit']
    assert run.summary['phi_cover_ratio'] == 0.0
    assert run.summary['semantic_error_ratio'] == 0.25
    assert run.summary['support_exit_ratio'] == 0.75


def test_baseline_conversion_ratio_stays_one_to_one() -> None:
    analysis = v99.build_analysis()
    delta = analysis['runtime_emulator']['baseline_semantic_core_probe']['delta']
    acceptance = analysis['runtime_emulator']['baseline_semantic_core_probe']['acceptance']
    assert delta['semantic_rescue_mass'] == 0.5
    assert delta['support_conversion_mass'] == 0.5
    assert delta['conversion_ratio'] == 1.0
    assert acceptance['accepted'] is False
    assert 'conversion_without_repair' in acceptance['reasons']


def test_rotation_local_and_full_boundary() -> None:
    local_run = v99.run_rotation_branch('local_only')
    full_run = v99.run_rotation_branch('full_branch')
    assert [w.outcome for w in local_run.windows] == ['support_exit', 'support_exit', 'support_exit', 'support_exit']
    assert [w.outcome for w in full_run.windows] == ['support_exit', 'phi_cover', 'support_exit', 'support_exit']
    assert local_run.summary['phi_cover_ratio'] == 0.0
    assert full_run.summary['phi_cover_ratio'] == 0.25


def test_rotation_delta_hits_strict_boundary_only() -> None:
    analysis = v99.build_analysis()
    delta = analysis['runtime_emulator']['rotation_support_continuity_probe']['delta']
    acceptance = analysis['runtime_emulator']['rotation_support_continuity_probe']['acceptance']
    assert delta['phi_cover_gain'] == 0.25
    assert delta['support_exit_reduction'] == 0.25
    assert delta['new_semantic_miss_ratio'] == 0.0
    assert acceptance['accepted'] is False
    assert 'at_partial_rescue_boundary' in acceptance['reasons']
    assert 'support_continuity_not_beyond_current_boundary' in acceptance['reasons']


def test_analysis_file_roundtrip() -> None:
    path = ROOT / 'stage1_bounded_reader_runtime_emulator_v99_analysis.json'
    if not path.exists():
        path.write_text(json.dumps(v99.build_analysis(), indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    data = json.loads(path.read_text(encoding='utf-8'))
    assert data['authoritative_reading'].startswith('v99 turns the two probes into bounded runtime emulators')
