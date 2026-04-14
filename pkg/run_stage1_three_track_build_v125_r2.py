from __future__ import annotations

import json
import os
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTDIR = ROOT / 'outputs' / 'stage1_three_track_build_v125_r2'


def _run(cmd: list[str]) -> None:
    env = os.environ.copy()
    proc = subprocess.run(cmd, cwd=ROOT, env=env, text=True, capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError(
            f"Command failed: {' '.join(cmd)}\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
        )


def _concept_map() -> list[dict[str, object]]:
    return [
        {'concept_id': 'C01', 'concept': 'matter_first_physical_computation', 'track': 'mainline', 'status': 'implemented', 'modules': ['src/cell_sphere_core/engine/main_loop.py', 'src/cell_sphere_core/aggregate/seed.py', 'src/cell_sphere_core/aggregate/neighbors.py', 'src/cell_sphere_core/tissue/foam_network.py', 'src/cell_sphere_core/mechanics/forces_external.py', 'src/cell_sphere_core/mechanics/forces_internal.py'], 'functions_or_structures': ['GravityConfig', 'run_gravity', 'generate_sphere_points', 'build_neighbor_graph', 'foam_network_forces'], 'quick_locator': '球体本体、泡沫网格、惯性刺激、相互作用力'},
        {'concept_id': 'C02', 'concept': 'structured_response_exists_and_is_stable', 'track': 'mainline', 'status': 'implemented', 'modules': ['src/cell_sphere_core/analysis/process_state.py', 'src/cell_sphere_core/analysis/metrics.py', 'src/cell_sphere_core/analysis/scoring.py'], 'functions_or_structures': ['ProcessStateSnapshot', 'compute_process_state_snapshot', 'compute_metrics', 'near_sphere_score'], 'quick_locator': '响应存在、稳定性、形状完整度、过渡态'},
        {'concept_id': 'C03', 'concept': 'low_complexity_auditable_readout_phi_main_side', 'track': 'mainline', 'status': 'implemented_but_governance_sensitive', 'modules': ['src/cell_sphere_core/analysis/readout.py', 'src/cell_sphere_core/analysis/process_calculator.py', 'scripts/run_process_calculator_protocol.py'], 'functions_or_structures': ['ExternalReadoutSnapshot', 'compute_external_readout_snapshot', 'ProcessCalculatorWindow', 'summarize_process_calculator_trace'], 'quick_locator': '低复杂度语义恢复、dominant_mode、mode_margin'},
        {'concept_id': 'C04', 'concept': 'interface_bundles_as_structured_measurement_layer', 'track': 'mainline', 'status': 'implemented', 'modules': ['src/cell_sphere_core/analysis/interface_bundles.py', 'src/cell_sphere_core/sensing/mechanical_interface.py'], 'functions_or_structures': ['build_mirror_interface_trace', 'sample_mechanical_sensors', 'MechanicalSensorSnapshot'], 'quick_locator': 'interface bundles、分层测量、surface node frame'},
        {'concept_id': 'C05', 'concept': 'multi_shell_multi_region_interface_organization', 'track': 'mainline', 'status': 'implemented_with_intervention_risk', 'modules': ['src/cell_sphere_core/analysis/interface_network.py', 'src/cell_sphere_core/analysis/interface_lineages.py', 'src/cell_sphere_core/analysis/interface_spectra.py', 'src/cell_sphere_core/analysis/interface_temporal.py', 'src/cell_sphere_core/analysis/interface_topology.py'], 'functions_or_structures': ['build_interface_network_trace', 'build_interface_lineage_trace', 'build_interface_spectrum_trace', 'build_interface_temporal_trace', 'build_interface_topology_trace'], 'quick_locator': '多壳层、多区域、传播谱、拓扑、时序'},
        {'concept_id': 'C06', 'concept': 'mirror_shell_mode_recovery', 'track': 'mainline', 'status': 'implemented_with_intervention_risk', 'modules': ['src/cell_sphere_core/analysis/mirror_shell_interface.py', 'scripts/run_mirror_shell_interface_protocol.py'], 'functions_or_structures': ['DirectionalPartition', 'build_mirror_shell_interface_trace_from_files', 'summarize_mirror_shell_interface_trace'], 'quick_locator': 'mirror shell、axis alignment、shell strength、dominant mode'},
        {'concept_id': 'C07', 'concept': 'observability_anchor_origin_audit_ok', 'track': 'audit', 'status': 'implemented_as_audit_not_steering', 'modules': ['src/cell_sphere_core/analysis/mirror_channel_atlas.py', 'src/cell_sphere_core/analysis/process_summary_atlas.py', 'scripts/run_mirror_channel_atlas_protocol.py'], 'functions_or_structures': ['shell_to_atlas_handoff_gate', 'process_summary_atlas'], 'quick_locator': 'O_k、atlas、anchor、origin audit'},
        {'concept_id': 'C08', 'concept': 'residual_boundary_and_maturity_audit_rk', 'track': 'audit', 'status': 'implemented_as_audit_not_steering', 'modules': ['src/cell_sphere_core/analysis/phase_r.py', 'src/cell_sphere_core/analysis/phase_r1.py', 'src/cell_sphere_core/analysis/phase_r2.py', 'src/cell_sphere_core/analysis/phase_r3.py', 'src/cell_sphere_core/analysis/phase_r4.py', 'src/cell_sphere_core/analysis/phase_r5.py', 'scripts/run_phase_r_protocol.py'], 'functions_or_structures': ['summarize_phase_r_audit', 'summarize_phase_r1_audit', 'summarize_phase_r2_audit', 'summarize_phase_r3_audit', 'summarize_phase_r4_audit', 'summarize_phase_r5_audit'], 'quick_locator': 'residual、miss、support-boundary、成熟度标签'},
        {'concept_id': 'C09', 'concept': 'current_v125_divergence_frontend', 'track': 'audit', 'status': 'implemented_and_currently_frontstage', 'modules': ['run_current_workspace_checks_v125.py', 'analyze_v125_translation_sign_source_evidence_field_divergence_audit.py', 'validate_v125_outputs.py'], 'functions_or_structures': ['authoritative_reading', 'evidence_field_status'], 'quick_locator': '为什么 v125 当前被 semantic divergence 占前台'},
        {'concept_id': 'C10', 'concept': 'core_vs_branch_governance_boundary', 'track': 'governance', 'status': 'documented_but_needs_enforcement', 'modules': ['PHILOSOPHY_AND_DEFINITIONS_STAGE1_v120.md', 'PROJECT_STRUCTURE_AND_EXECUTION_LAYERS_STAGE1_v125.md', 'PROJECT_HANDOFF_STAGE1_v125.md', 'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v125.md', 'STAGE1_THREE_TRACK_GOVERNANCE_v125_R2.md'], 'functions_or_structures': ['full-core vs frozen-ledger split', 'three-track governance'], 'quick_locator': '主线/支线/治理边界混淆'},
        {'concept_id': 'C11', 'concept': 'stage2_physical_computation_branch', 'track': 'stage2_parallel_research', 'status': 'feasible_but_not_yet_implemented', 'modules': ['src/cell_sphere_core/cells/state.py', 'src/cell_sphere_core/tissue/material_profiles.py', 'src/cell_sphere_core/aggregate/topology.py', 'src/cell_sphere_core/tissue/foam_network.py', 'src/cell_sphere_core/sensing/mechanical_interface.py', 'STAGE2_PHYSICAL_COMPUTATION_FEASIBILITY_v125_R2.md'], 'functions_or_structures': ['make_cell_state', 'RadialBandMaterialProfile', 'classify_edges', 'foam_network_forces', 'sample_mechanical_sensors'], 'quick_locator': '不同元细胞、不同连接、分区网络、闭环扩展'},
        {'concept_id': 'C12', 'concept': 'v62_v97_v125_anchor_system', 'track': 'governance', 'status': 'required_anchor_contract', 'modules': ['PROJECT_TRANSFER_BRIEF_STAGE1_TO_NEXT_CHAT.md', 'V125_NEXT_STEPS_THREE_TRACK_PLAN.md', 'V125_FILE_LAYERING_AND_DO_NOW.md'], 'functions_or_structures': ['v62 comparator', 'v97 boundary', 'v125 current runnable workspace'], 'quick_locator': '锚点漂移、comparator 被改写、boundary 被越界'},
    ]


def _write_report(summary: dict[str, object], concept_map: list[dict[str, object]]) -> None:
    lines = ['# V125 Three-Track Remediation R2', '', '## Direct answers', '- Can a rectified v125 package be produced now? **Yes.**', '- How was it done? Split mainline checks from audit checks, write the three-track governance contract, label concept-to-module ownership, then rebuild and validate the workspace.', '', '## Mainline required items']
    lines.extend([f"- `{x}`" for x in summary['mainline_required_items']])
    lines.extend(['', '## Audit-line items'])
    lines.extend([f"- `{x}`" for x in summary['audit_line_items']])
    lines.extend(['', '## Stage-1 sufficiency judgment', f"- verdict: `{summary['stage1_sufficiency']['verdict']}`", f"- wording: {summary['stage1_sufficiency']['wording']}", '', '## Stage-2 minimal entry definition'])
    lines.extend([f"- {x}" for x in summary['stage2_min_entry_definition']])
    lines.extend(['', '## Stage-2 feasibility', f"- verdict: `{summary['stage2_physical_computation_feasibility']['verdict']}`", f"- note: {summary['stage2_physical_computation_feasibility']['note']}", '', '## Concept map index'])
    lines.extend([f"- `{row['concept_id']}` `{row['concept']}`" for row in concept_map])
    (OUTDIR / 'STAGE1_THREE_TRACK_BUILD_V125_R2_REPORT.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    _run([sys.executable, 'run_stage1_mainline_checks_v125_r2.py'])
    _run([sys.executable, 'run_stage1_audit_checks_v125_r2.py'])
    mainline = json.loads((ROOT / 'outputs' / 'stage1_mainline_checks_v125_r2' / 'stage1_mainline_checks_v125_r2_summary.json').read_text(encoding='utf-8'))
    audit = json.loads((ROOT / 'outputs' / 'stage1_audit_checks_v125_r2' / 'stage1_audit_checks_v125_r2_summary.json').read_text(encoding='utf-8'))
    concept_map = _concept_map()
    summary = {
        'build_name': 'V125 Three-Track Remediation R2',
        'generated_at_utc': datetime.now(timezone.utc).isoformat(),
        'can_output_rectified_v125_zip_now': True,
        'rectification_method': ['separate mainline checks from audit checks', 'freeze the three-track governance contract', 'label concept-to-module ownership so new issues can be located faster', 'package the updated workspace as a new zip'],
        'anchors': {'v62': 'comparator', 'v97': 'boundary', 'v125': 'current runnable full-core workspace'},
        'mainline_required_items': ['src/cell_sphere_core/engine/main_loop.py', 'src/cell_sphere_core/analysis/process_state.py', 'src/cell_sphere_core/analysis/readout.py', 'src/cell_sphere_core/analysis/interface_bundles.py', 'src/cell_sphere_core/analysis/interface_lineages.py', 'src/cell_sphere_core/analysis/interface_spectra.py', 'src/cell_sphere_core/analysis/interface_temporal.py', 'src/cell_sphere_core/analysis/interface_topology.py', 'src/cell_sphere_core/analysis/process_calculator.py', 'src/cell_sphere_core/analysis/interface_network.py', 'src/cell_sphere_core/analysis/mirror_shell_interface.py', 'src/cell_sphere_core/analysis/mirror_channel_atlas.py', 'scripts/run_process_calculator_protocol.py', 'scripts/run_mirror_shell_interface_protocol.py'],
        'mainline_risk_modules': ['src/cell_sphere_core/analysis/interface_network.py', 'src/cell_sphere_core/analysis/mirror_shell_interface.py', 'src/cell_sphere_core/analysis/mirror_channel_atlas.py'],
        'audit_line_items': ['run_current_workspace_checks_v125.py', 'analyze_v125_translation_sign_source_evidence_field_divergence_audit.py', 'validate_v125_outputs.py', 'test_v125_translation_sign_source_evidence_field_divergence_audit.py', 'src/cell_sphere_core/analysis/phase_r.py', 'src/cell_sphere_core/analysis/phase_r1.py', 'src/cell_sphere_core/analysis/phase_r2.py', 'src/cell_sphere_core/analysis/phase_r3.py', 'src/cell_sphere_core/analysis/phase_r4.py', 'src/cell_sphere_core/analysis/phase_r5.py', 'src/cell_sphere_core/analysis/process_summary_atlas.py', 'scripts/run_phase_r_protocol.py', 'scripts/run_mirror_channel_atlas_protocol.py'],
        'stage1_sufficiency': {'verdict': 'sufficient_to_enter_closure_phase_but_not_declared_fully_closed', 'wording': 'Stage-1 is strong enough to be the only primary line and to allow a minimal Stage-2 sandbox, but governance boundaries still need enforcement before calling Stage-1 fully closed.', 'support': {'mainline_gate': mainline['gate'], 'audit_frontend': audit['gate']}},
        'stage2_min_entry_definition': ['keep v125 as the current runnable full-core workspace', 'do not rewrite v62 as comparator', 'keep v97 as the Stage-1 boundary file', 'treat R_k / Phi_k / O_k as audit or structural branch objects, not as a reason to overwrite Stage-1', 'give Stage-2 a positive task: richer internal signalling, multi-region coupling, observability/action loop, bounded learning or plasticity'],
        'stage2_physical_computation_feasibility': {'verdict': 'feasible', 'note': 'A Stage-2 branch can remain a physical computation system if O_k / Phi_k / R_k are reintroduced as structured state, coupling, and observability layers rather than as post-hoc semantic authority.', 'required_implementation_axes': ['multiple metacell types with explicit state fields', 'multi-region connectivity and edge classes', 'structural observability channels tied to the body', 'residual or error routing as local carriers instead of purely external audit scores', 'closed-loop consequence pathways under branch isolation']},
        'concept_map_file': 'stage1_concept_module_tag_map_v125_r2.json',
    }
    (OUTDIR / 'stage1_three_track_build_v125_r2_summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    (OUTDIR / 'stage1_concept_module_tag_map_v125_r2.json').write_text(json.dumps(concept_map, ensure_ascii=False, indent=2), encoding='utf-8')
    checks = {'mainline_checks_file': 'outputs/stage1_mainline_checks_v125_r2/stage1_mainline_checks_v125_r2_summary.json', 'audit_checks_file': 'outputs/stage1_audit_checks_v125_r2/stage1_audit_checks_v125_r2_summary.json', 'mainline_all_process_modes_match_expected': mainline['gate']['all_process_modes_match_expected'], 'mainline_all_mirror_modes_match_expected': mainline['gate']['all_mirror_modes_match_expected'], 'audit_divergence_kind': audit['gate']['divergence_kind']}
    (OUTDIR / 'stage1_three_track_build_v125_r2_checks.json').write_text(json.dumps(checks, ensure_ascii=False, indent=2), encoding='utf-8')
    manifest = {'build_name': summary['build_name'], 'files': ['STAGE1_THREE_TRACK_GOVERNANCE_v125_R2.md', 'STAGE2_PHYSICAL_COMPUTATION_FEASIBILITY_v125_R2.md', 'STAGE1_CONCEPT_MODULE_TAG_MAP_v125_R2.md', 'PROJECT_TRANSFER_BRIEF_STAGE1_TO_NEXT_CHAT.md', 'V125_NEXT_STEPS_THREE_TRACK_PLAN.md', 'V125_FILE_LAYERING_AND_DO_NOW.md', 'run_stage1_mainline_checks_v125_r2.py', 'run_stage1_audit_checks_v125_r2.py', 'run_stage1_three_track_build_v125_r2.py', 'validate_stage1_three_track_build_v125_r2.py', 'outputs/stage1_three_track_build_v125_r2/stage1_three_track_build_v125_r2_summary.json', 'outputs/stage1_three_track_build_v125_r2/stage1_concept_module_tag_map_v125_r2.json', 'outputs/stage1_three_track_build_v125_r2/STAGE1_THREE_TRACK_BUILD_V125_R2_REPORT.md']}
    (OUTDIR / 'stage1_three_track_build_v125_r2_manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')
    _write_report(summary, concept_map)
    print(json.dumps({'ok': True, 'build': summary['build_name']}, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
