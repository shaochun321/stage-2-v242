from __future__ import annotations

import json
from pathlib import Path

from reader_hierarchical_ledger_v97 import build_default_plan

BASE = Path('/mnt/data')
ANALYSIS_PATH = BASE / 'stage1_hierarchical_reader_ledger_and_self_supervision_boundary_v97_analysis.json'


def load_analysis() -> dict:
    return json.loads(ANALYSIS_PATH.read_text(encoding='utf-8'))


def test_v97_analysis_exists() -> None:
    assert ANALYSIS_PATH.exists()


def test_v97_plan_has_expected_levels_and_tiers() -> None:
    plan = build_default_plan()
    assert set(plan.levels.keys()) == {
        'L0_measurement_event',
        'L1_chart_state',
        'L2_support_boundary_ledger',
        'L3_semantic_probe_ledger',
        'L4_external_reality_binding',
    }
    assert plan.levels['L4_external_reality_binding'].internal is False
    assert plan.levels['L2_support_boundary_ledger'].storage_tier == 'T2_persistent_case_ledger'
    assert plan.storage_tiers['T3_anchor_atlas'].display_name == 'Anchor Atlas'


def test_v97_forbidden_internal_payloads_and_losses() -> None:
    plan = build_default_plan()
    assert 'target labels' in plan.validate_internal_payloads(['target labels', 'chart coordinate tuple'])
    assert 'opaque high-capacity rescue objective' in plan.validate_internal_losses([
        'support continuity violation',
        'opaque high-capacity rescue objective',
    ])


def test_v97_baseline_pressure_values() -> None:
    data = load_analysis()
    b = data['carried_forward_v95_v96_pressures']['baseline_shell']
    assert b['v95_classification'] == 'semantic_core_without_cover_repair'
    assert b['full_branch_phi_cover_ratio'] == 0.0
    assert b['conversion_ratio'] == 1.0


def test_v97_rotation_pressure_values() -> None:
    data = load_analysis()
    r = data['carried_forward_v95_v96_pressures']['rotation_z_pos_early_soft']
    assert r['v95_classification'] == 'support_hard_core_with_partial_temporal_rescue'
    assert r['cover_gain_vs_local_only'] == 0.25
    assert r['support_exit_reduction_vs_local_only'] == 0.25


def test_v97_storage_rule_and_next_task_present() -> None:
    data = load_analysis()
    assert 'structured tuples' in data['non_intuitive_storage_rule']
    assert data['reader_route_decision_v97']['promotion_decision'] == 'do_not_promote_to_full_neural_system'
    assert 'build v98' in data['authoritative_next_task']['task']
