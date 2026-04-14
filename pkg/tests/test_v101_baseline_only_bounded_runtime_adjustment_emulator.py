from __future__ import annotations

import json
from pathlib import Path

import reader_baseline_only_runtime_adjustment_v101 as v101

ROOT = Path(__file__).resolve().parent


def test_baseline_only_branch_has_two_cover_windows() -> None:
    run = v101.run_baseline_only_adjustment_branch()
    assert [w.outcome for w in run.windows] == ['support_exit', 'support_exit', 'phi_cover', 'phi_cover', 'support_exit']
    assert run.summary['phi_cover_ratio'] == 0.4
    assert run.summary['semantic_error_ratio'] == 0.0
    assert run.summary['support_exit_ratio'] == 0.6


def test_baseline_only_branch_is_accepted() -> None:
    analysis = v101.build_analysis()
    branch = analysis['baseline_only_runtime_adjustment']
    assert branch['delta_vs_v100_baseline_branch']['phi_cover_gain_vs_v100'] == 0.15
    assert branch['delta_vs_v100_baseline_branch']['support_exit_reduction_vs_v100'] == 0.15
    assert branch['delta_vs_v100_baseline_branch']['stable_cover_windows'] == 2
    assert branch['acceptance']['accepted'] is True


def test_self_supervision_boundary_stays_internal_only() -> None:
    analysis = v101.build_analysis()
    boundary = analysis['self_supervision_boundary']
    assert 'target_label_reward' in boundary['forbidden_internal_losses']
    assert 'cross_level_agreement' in boundary['allowed_internal_losses']
    assert boundary['claim_boundary'].startswith('no external seeing claim')


def test_why_status_happened_tags_are_present() -> None:
    analysis = v101.build_analysis()
    tags = analysis['why_this_status_happened']['root_cause_tags']
    assert 'baseline_shell_semantic_burden' in tags
    assert 'rotation_shell_support_dominated' in tags


def test_authoritative_reading_mentions_stage2_closed() -> None:
    analysis = v101.build_analysis()
    assert 'Stage 2 remains closed' in analysis['lineage']['stage2_status'].replace('closed', 'remains closed') or analysis['lineage']['stage2_status'] == 'closed'
    assert analysis['authoritative_reading'].startswith('v101 isolates baseline')


def test_analysis_file_roundtrip() -> None:
    path = ROOT / 'stage1_baseline_only_bounded_runtime_adjustment_emulator_v101_analysis.json'
    if not path.exists():
        path.write_text(json.dumps(v101.build_analysis(), indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    data = json.loads(path.read_text(encoding='utf-8'))
    assert data['next_default_step'].startswith('do one baseline-only stress audit')
