from __future__ import annotations

import json
from pathlib import Path

import reader_runtime_adjustment_branches_v100 as v100

ROOT = Path(__file__).resolve().parent


def test_baseline_repair_branch_creates_first_cover_window() -> None:
    run = v100.run_baseline_cover_repair_branch()
    assert [w.outcome for w in run.windows] == ['support_exit', 'support_exit', 'phi_cover', 'support_exit']
    assert run.summary['phi_cover_ratio'] == 0.25
    assert run.summary['semantic_error_ratio'] == 0.0
    assert run.summary['support_exit_ratio'] == 0.75


def test_baseline_branch_is_not_accepted_yet() -> None:
    analysis = v100.build_analysis()
    baseline = analysis['runtime_adjustment_branches']['baseline_cover_repair_branch']
    assert baseline['delta_vs_v99_full_branch']['phi_cover_gain_vs_v99_full'] == 0.25
    assert baseline['delta_vs_v99_full_branch']['stable_cover_windows'] == 1
    assert baseline['acceptance']['accepted'] is False
    assert 'single_cover_window_only' in baseline['acceptance']['reasons']


def test_rotation_bridge_branch_creates_two_cover_windows() -> None:
    run = v100.run_rotation_support_bridge_branch()
    assert [w.outcome for w in run.windows] == ['support_exit', 'phi_cover', 'phi_cover', 'support_exit']
    assert run.summary['phi_cover_ratio'] == 0.5
    assert run.summary['support_exit_ratio'] == 0.5
    assert run.summary['semantic_error_ratio'] == 0.0


def test_rotation_branch_is_accepted_as_narrow_branch() -> None:
    analysis = v100.build_analysis()
    rotation = analysis['runtime_adjustment_branches']['rotation_support_bridge_branch']
    assert rotation['delta_vs_v99_full_branch']['phi_cover_gain_vs_v99_full'] == 0.25
    assert rotation['delta_vs_v99_full_branch']['support_exit_reduction_vs_v99_full'] == 0.25
    assert rotation['delta_vs_v99_full_branch']['persistent_cover_windows'] == 2
    assert rotation['acceptance']['accepted'] is True


def test_self_supervision_boundary_stays_internal_only() -> None:
    analysis = v100.build_analysis()
    boundary = analysis['self_supervision_boundary']
    assert 'target_label_reward' in boundary['forbidden_internal_losses']
    assert 'cross_level_agreement' in boundary['allowed_internal_losses']
    assert boundary['claim_boundary'].startswith('no external seeing claim')


def test_analysis_file_roundtrip() -> None:
    path = ROOT / 'stage1_narrow_runtime_adjustment_branches_v100_analysis.json'
    if not path.exists():
        path.write_text(json.dumps(v100.build_analysis(), indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    data = json.loads(path.read_text(encoding='utf-8'))
    assert data['authoritative_reading'].startswith('v100 adds two narrow runtime-adjustment branches')
