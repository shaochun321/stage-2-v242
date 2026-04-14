from __future__ import annotations
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
OUTDIR = ROOT / 'outputs' / 'stage1_freeze_and_stage2_launch_v194'


def _load_json_candidates(*names: str) -> dict[str, Any]:
    for name in names:
        candidates = [ROOT / name, ROOT / 'outputs' / name]
        # also search one level deeper in outputs
        candidates.extend(ROOT.glob(f'outputs/**/{name}'))
        for p in candidates:
            if p.exists():
                return json.loads(p.read_text(encoding='utf-8'))
    raise FileNotFoundError(names[0])


def build_payload() -> dict[str, Any]:
    v193 = _load_json_candidates('stage1_freeze_and_stage2_entry_summary_v193.json')
    v191 = _load_json_candidates('stage1_milestone_spine_and_finish_line_report_v191.json')
    v192 = _load_json_candidates('stage1_shell0_n384_profile_summary_v192.json')
    unified = _load_json_candidates('unified_validation_r12_summary.json')

    stage2_launch_map = {
        'fixed_anchors': unified['anchors'],
        'launch_mode': 'parallel_branch_only',
        'do_not_change': [
            'v62 comparator',
            'v97 boundary',
            'v125 runnable full-core workspace',
            'Stage-1 mainline primacy',
        ],
        'must_preserve': [
            'physical continuity',
            'bottom-to-top quantity lineage',
            'separate sensing transport relay ledger',
            'shell labels remain derived coordinates',
            'alignment audits first-class',
        ],
        'minimum_stage2_tasks': [
            'source-tag overlay for legacy and constructed objects',
            'explicit lineage map for s0/o0/p0/r0/b0 cells',
            'keep shell0 placeholder in ledger rather than reopening Stage-1 deepening',
            'start one positive new task rather than more Stage-1 doubt',
        ],
        'existing_validations': {
            'stage2_pytest_result': unified['findings']['stage2_pytest_result'],
            'default_ledger_events': unified['findings']['stage2_default_ledger_events'],
            'shell0_focus_ledger_events': unified['findings']['stage2_shell0_focus_ledger_events'],
            'stage2_lineage_cells': unified['findings']['stage2_lineage_cells'],
        },
    }

    source_tag_overlay = {
        'bottom_native_candidates': [
            'force_density', 'accel_norm', 'compression', 'sag', 'radial_motion', 'tangential_motion'
        ],
        'process_organized_objects': [
            'force_index', 'memory_force', 'motion_index', 'memory_motion', 'mode_contrast', 'motion_confidence'
        ],
        'reader_reorganized_objects': [
            'channelization', 'classification_margin', 'shell_virtualization'
        ],
        'interface_protocol_objects': [
            'protocol_transport', 'propagation_coherence', 'layer_relocation'
        ],
        'legacy_or_historical_preference_tags': [
            'ground_contact_legacy', 'preload_background', 'anti_sag_background', 'tangential_support_legacy'
        ],
        'currently_frozen_boundary_tags': [
            'shell_selective_phenomenon',
            'shell0_under_retention',
            'precursor_asymmetry',
            'chain_non_alignment',
            'shell_interface_amplification'
        ],
    }

    report = {
        'suite': 'stage1_freeze_and_stage2_launch_v194',
        'stage1_freeze_status': 'frozen',
        'stage2_launch_status': 'open_as_parallel_branch',
        'why_now': {
            'closure_phase_sufficient': v193['stage1_freeze_ready'],
            'entry_ready_if_no_new_failure_mode': v193['stage2_entry_ready_if_no_new_failure_mode'],
            'remaining_budget_after_v191': v191['remaining_version_budget_after_v191'],
        },
        'frozen_reading': {
            'three_part_chain': 'bottom precursor asymmetry -> middle compression/non-alignment -> shell-interface reshaping',
            'shell0_first_strong_split_layer': v193['shell0_first_strong_split_layer'],
            'negative_branch_repair_position': 'readout-side classification boundary',
            'best_direct_driver_mean': v193['best_direct_driver_mean'],
            'dominant_negative_readout_subcomponent': v193['negative_branch_dominant_readout_subcomponent'],
        },
        'source_tag_overlay': source_tag_overlay,
        'stage2_launch_map': stage2_launch_map,
        'spine_nodes': v191['milestone_spine'],
        'shell0_n384_support': {
            'n384_confirmed': v192['n384_confirmed'],
            'all_max_shell_index_3': v192['all_max_shell_index_3'],
            'all_peak_force_band_outer': v192['all_peak_force_band_outer'],
            'all_peak_sag_band_outer': v192['all_peak_sag_band_outer'],
            'shell0_axial_dominance_mean_gap': v192['shell0_axial_dominance_mean_gap'],
            'shell0_outer_x_opposition_mean': v192['shell0_outer_x_opposition_mean'],
        },
        'stop_rule': {
            'statement': 'Do not open further Stage-1 deepening unless a Stage-2 launch task fails because of a missing physical lineage or a new failure mode appears.',
            'consequence': 'Move audit/history to implicit secondary position and treat v194 as transition package.'
        }
    }

    summary = {
        'suite': report['suite'],
        'stage1_frozen': True,
        'stage2_launch_ready': True,
        'best_direct_driver_mean': report['frozen_reading']['best_direct_driver_mean'],
        'negative_branch_dominant_readout_subcomponent': report['frozen_reading']['dominant_negative_readout_subcomponent'],
        'shell0_first_strong_split_layer': report['frozen_reading']['shell0_first_strong_split_layer'],
        'parallel_tracks_now': [
            'freeze Stage-1 diagnosis',
            'tag source/legacy/protocol objects',
            'open Stage-2 as parallel constrained branch',
        ],
        'final_transition_version': 'v194',
    }
    return {'report': report, 'summary': summary, 'stage2_launch_map': stage2_launch_map, 'source_tag_overlay': source_tag_overlay}


def write_md(report: dict[str, Any], summary: dict[str, Any], stage2_launch_map: dict[str, Any], source_tag_overlay: dict[str, Any]) -> str:
    lines = [
        '# STAGE1_FREEZE_AND_STAGE2_LAUNCH_v194',
        '',
        '## Status',
        f"- Stage-1 frozen: `{summary['stage1_frozen']}`",
        f"- Stage-2 launch ready: `{summary['stage2_launch_ready']}`",
        f"- Best direct driver: `{summary['best_direct_driver_mean']}`",
        f"- Negative-branch dominant readout subcomponent: `{summary['negative_branch_dominant_readout_subcomponent']}`",
        f"- Shell0 first strong split layer: `{summary['shell0_first_strong_split_layer']}`",
        '',
        '## What freezes now',
        '- bottom precursor asymmetry remains a known boundary, not a new Stage-1 blocker',
        '- shell-interface amplification remains measurable but demoted from mainline-redefining status',
        '- negative-branch instability is treated as readout-side classification-boundary softness first',
        '',
        '## Parallel work from now on',
    ]
    for item in summary['parallel_tracks_now']:
        lines.append(f'- {item}')
    lines.extend([
        '',
        '## Source tag overlay',
        '### bottom_native_candidates',
    ])
    lines.extend([f"- `{x}`" for x in source_tag_overlay['bottom_native_candidates']])
    lines.extend(['', '### process_organized_objects'])
    lines.extend([f"- `{x}`" for x in source_tag_overlay['process_organized_objects']])
    lines.extend(['', '### reader_reorganized_objects'])
    lines.extend([f"- `{x}`" for x in source_tag_overlay['reader_reorganized_objects']])
    lines.extend(['', '### interface_protocol_objects'])
    lines.extend([f"- `{x}`" for x in source_tag_overlay['interface_protocol_objects']])
    lines.extend(['', '### legacy_or_historical_preference_tags'])
    lines.extend([f"- `{x}`" for x in source_tag_overlay['legacy_or_historical_preference_tags']])
    lines.extend(['', '## Stage-2 minimum launch map'])
    lines.append(f"- fixed anchors: `{stage2_launch_map['fixed_anchors']}`")
    lines.append(f"- launch mode: `{stage2_launch_map['launch_mode']}`")
    lines.append(f"- stage2 pytest baseline: `{stage2_launch_map['existing_validations']['stage2_pytest_result']}`")
    lines.extend(['', '### minimum Stage-2 tasks'])
    lines.extend([f'- {x}' for x in stage2_launch_map['minimum_stage2_tasks']])
    lines.extend(['', '## Stop rule'])
    lines.append(f"- {report['stop_rule']['statement']}")
    lines.append(f"- {report['stop_rule']['consequence']}")
    lines.extend(['', '## Reading'])
    lines.append('This version is the transition package: freeze Stage-1 as a bounded chain pathology, tag object provenance, and move Stage-2 into a constrained physical-chain branch.')
    return '\n'.join(lines) + '\n'


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    payload = build_payload()
    report = payload['report']
    summary = payload['summary']
    stage2_launch_map = payload['stage2_launch_map']
    source_tag_overlay = payload['source_tag_overlay']

    (ROOT / 'stage1_freeze_and_stage2_launch_report_v194.json').write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
    (ROOT / 'stage1_freeze_and_stage2_launch_summary_v194.json').write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding='utf-8')
    (ROOT / 'stage2_minimal_launch_map_v194.json').write_text(json.dumps(stage2_launch_map, indent=2, ensure_ascii=False), encoding='utf-8')
    (ROOT / 'stage1_source_tag_overlay_v194.json').write_text(json.dumps(source_tag_overlay, indent=2, ensure_ascii=False), encoding='utf-8')
    md = write_md(report, summary, stage2_launch_map, source_tag_overlay)
    (ROOT / 'STAGE1_FREEZE_AND_STAGE2_LAUNCH_v194.md').write_text(md, encoding='utf-8')
    (ROOT / 'stage2_branch' / 'entry' / 'STAGE2_MINIMAL_ENTRY_MAP_v194.md').write_text(md, encoding='utf-8')
    (ROOT / 'stage2_branch' / 'entry' / 'stage2_minimal_launch_map_v194.json').write_text(json.dumps(stage2_launch_map, indent=2, ensure_ascii=False), encoding='utf-8')

    for name, obj in [
        ('stage1_freeze_and_stage2_launch_report_v194.json', report),
        ('stage1_freeze_and_stage2_launch_summary_v194.json', summary),
        ('stage2_minimal_launch_map_v194.json', stage2_launch_map),
        ('stage1_source_tag_overlay_v194.json', source_tag_overlay),
    ]:
        (OUTDIR / name).write_text(json.dumps(obj, indent=2, ensure_ascii=False), encoding='utf-8')
    (OUTDIR / 'STAGE1_FREEZE_AND_STAGE2_LAUNCH_v194.md').write_text(md, encoding='utf-8')

if __name__ == '__main__':
    main()
