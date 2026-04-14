from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.object_tags import build_boundary_register_for_case


def main() -> None:
    outdir = Path('outputs/layered_object_tagging_v162')
    outdir.mkdir(parents=True, exist_ok=True)
    report = {
        'suite': 'layered_object_tagging_v162',
        'registers': {
            'baseline': build_boundary_register_for_case('baseline'),
            'translation_x_pos': build_boundary_register_for_case('translation_x_pos'),
            'translation_x_neg': build_boundary_register_for_case('translation_x_neg'),
        },
    }
    summary = {
        'suite': report['suite'],
        'num_cases': len(report['registers']),
        'origin_sensitive_counts': {k: v['origin_sensitive_count'] for k, v in report['registers'].items()},
        'audit_adjudicated_counts': {k: v['layer_counts'].get('audit_adjudicated', 0) for k, v in report['registers'].items()},
    }
    (outdir / 'layered_object_tagging_report_v162.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    (outdir / 'layered_object_tagging_summary_v162.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    (outdir / 'LAYERED_OBJECT_TAGGING_REGISTER_v162.md').write_text(
        '# Layered Object Tagging Register v162\n\n'
        'This register marks key objects as bottom_native / projection_defined / protocol_constructed / audit_adjudicated and records whether they are origin_sensitive.\n\n'
        f'- baseline origin_sensitive_count: {summary["origin_sensitive_counts"]["baseline"]}\n'
        f'- translation_x_pos origin_sensitive_count: {summary["origin_sensitive_counts"]["translation_x_pos"]}\n'
        f'- translation_x_neg origin_sensitive_count: {summary["origin_sensitive_counts"]["translation_x_neg"]}\n',
        encoding='utf-8'
    )


if __name__ == '__main__':
    main()
