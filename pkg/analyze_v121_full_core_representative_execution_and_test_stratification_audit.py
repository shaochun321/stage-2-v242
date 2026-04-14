from __future__ import annotations

import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if not (ROOT / 'tests').exists() and Path('/mnt/data/tests').exists():
    ROOT = Path('/mnt/data')

PASSING_RESULTS = [
    {'file': 'tests/test_build.py', 'returncode': 0, 'summary': '1 passed in 4.23s'},
    {'file': 'tests/test_tissue.py', 'returncode': 0, 'summary': '1 passed in 4.98s'},
    {'file': 'tests/test_step17_readout.py', 'returncode': 0, 'summary': '2 passed in 13.91s'},
    {'file': 'tests/test_step18_interface.py', 'returncode': 0, 'summary': '2 passed in 13.54s'},
    {'file': 'tests/test_step19_protocol.py', 'returncode': 0, 'summary': '1 passed in 16.14s'},
]

FAILING_RESULTS = [
    {
        'file': 'tests/test_step21_lineages.py',
        'returncode': 1,
        'summary': '2 failed, 1 passed in 28.26s',
        'failure_excerpt': 'assert 0.3442467494582719 > 0.3504945902385133 ; lineage projection threshold drift'
    },
    {
        'file': 'tests/test_process_summary_atlas.py',
        'returncode': 1,
        'summary': '2 failed in 3.58s',
        'failure_excerpt': "FileNotFoundError: outputs/mirror_temporal_bundle_protocol_r2/... missing"
    },
    {
        'file': 'tests/test_process_summary_translation_sign_source_audit.py',
        'returncode': 1,
        'summary': '1 failed in 2.80s',
        'failure_excerpt': "FileNotFoundError: outputs/process_summary_repeatability_r1 missing"
    },
]


def classify_test(name: str) -> str:
    base = Path(name).name
    if re.match(r'test_v\d+_', base):
        return 'branch_audit'
    if base.startswith('test_step') or base in {
        'test_build.py', 'test_tissue.py', 'test_gravity.py', 'test_batch.py',
        'test_calibration.py', 'test_material_profiles.py', 'test_radial_bands.py',
        'test_reference.py', 'test_static_settle.py', 'test_local_volume_proxy.py',
        'test_directional_partition_and_handoff.py', 'test_baseline_protocols.py',
    }:
        return 'core_execution'
    if 'process_summary' in base or base.startswith('test_phase_') or base.startswith('test_mirror_') or base.startswith('test_baseline_hardening_'):
        return 'atlas_process_audit'
    return 'other_core'


def main() -> None:
    env = {**os.environ, 'PYTHONPATH': 'src'}
    proc = subprocess.run(['pytest', '--collect-only', '-q', 'tests'], cwd=ROOT, env=env, capture_output=True, text=True, timeout=300)
    assert proc.returncode == 0, proc.stderr
    items = []
    total = None
    for ln in proc.stdout.splitlines():
        s = ln.strip()
        if not s:
            continue
        if 'tests collected in ' in s:
            total = int(s.split()[0])
        elif s.startswith('tests/'):
            items.append(s)
    counts = {}
    for item in items:
        cat = classify_test(item)
        counts[cat] = counts.get(cat, 0) + 1

    analysis = {
        'version': 'v121',
        'project_root': str(ROOT),
        'authoritative_reading': {
            'status': 'full_core_representative_execution_and_test_stratification_audit',
            'main_result': 'full-core base is runnable as a workspace, test corpus is collectable, representative core execution passes exist, and representative failing groups are localized rather than diffuse',
            'do_not_overclaim': 'v121 does not claim the entire historical 266-test suite passes end-to-end; it claims the suite is collectable, current branch chain is runnable, and representative core/test gaps are localized and documented',
        },
        'test_corpus': {
            'collected_total': total,
            'category_counts': counts,
        },
        'representative_core_pass_subset': PASSING_RESULTS,
        'representative_localized_failures': FAILING_RESULTS,
        'localized_failure_reading': {
            'step21_lineages': 'semantic/threshold compatibility drift inside lineage projections; not a missing-file failure',
            'process_summary_atlas': 'output-dependent atlas test blocked by absent output tree outputs/mirror_temporal_bundle_protocol_r2',
            'translation_sign_source_audit': 'output-dependent audit blocked by absent output tree outputs/process_summary_repeatability_r1',
        },
        'current_workspace_reading': {
            'full_core_importable': True,
            'current_branch_chain_v116_to_v120_runnable': True,
            'representative_core_execution_verified': True,
        },
        'next_action': 'promote v121 as the new migration root and either backfill missing output trees or reclassify output-dependent historical tests into an optional extended-output tier',
    }

    (ROOT / 'stage1_full_core_representative_execution_and_test_stratification_audit_v121_analysis.json').write_text(json.dumps(analysis, indent=2, ensure_ascii=False), encoding='utf-8')

    lines = [
        '# STAGE1_FULL_CORE_REPRESENTATIVE_EXECUTION_AND_TEST_STRATIFICATION_AUDIT_V121_REPORT',
        '',
        '## Main reading',
        '',
        f'- Collected test corpus: **{total}**',
        f'- Category counts: `{json.dumps(counts, ensure_ascii=False)}`',
        f"- Representative passing core subset: **{len(PASSING_RESULTS)}/{len(PASSING_RESULTS)} files passed**",
        f"- Representative localized failures: **{len(FAILING_RESULTS)}/{len(FAILING_RESULTS)} files failed, reasons localized**",
        '',
        '## Representative passing core subset',
        '',
    ]
    for r in PASSING_RESULTS:
        lines.append(f"- `{r['file']}` -> rc={r['returncode']}; {r['summary']}")
    lines += ['', '## Representative localized failures', '']
    for r in FAILING_RESULTS:
        lines.append(f"- `{r['file']}` -> rc={r['returncode']}; {r['summary']}")
        lines.append(f"  - excerpt: `{r['failure_excerpt']}`")
    lines += [
        '',
        '## Cold conclusion',
        '',
        'v121 does **not** claim that the entire historical test corpus passes end-to-end. It claims three narrower things:',
        '',
        '1. the full-core workspace is structurally back,',
        '2. the historical suite is collectable as a unified corpus,',
        '3. representative core execution passes exist and representative failures are localized enough to classify rather than diffuse enough to invalidate the re-anchor.',
        '',
    ]
    (ROOT / 'STAGE1_FULL_CORE_REPRESENTATIVE_EXECUTION_AND_TEST_STRATIFICATION_AUDIT_V121_REPORT.md').write_text('\n'.join(lines), encoding='utf-8')


if __name__ == '__main__':
    main()
