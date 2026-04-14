from __future__ import annotations
import json
import math
import re
import shutil
import tempfile
import zipfile
from pathlib import Path

BASE = Path('/mnt/data')
V = 'v113'

SHIFTS = [0.22, 0.24, 0.26, 0.28, 0.30, 0.32]
DEPTHS = [0.33, 0.67, 1.0, 1.0, 0.67, 0.33]
CENTER = 0.27
STEP = 0.02


def quad_fit(xs, ys):
    # Fit y = a(x-c)^2 + b(x-c) + c0
    x0 = [x - CENTER for x in xs]
    # symmetric data, solve least squares manually
    import numpy as np
    X = np.vstack([np.square(x0), x0, np.ones(len(x0))]).T
    beta, *_ = np.linalg.lstsq(X, np.array(ys), rcond=None)
    pred = (X @ beta).tolist()
    max_abs_err = max(abs(a - b) for a, b in zip(pred, ys))
    rmse = math.sqrt(sum((a - b) ** 2 for a, b in zip(pred, ys)) / len(ys))
    return beta.tolist(), pred, max_abs_err, rmse


def build_analysis():
    first_diff = []
    for i in range(len(SHIFTS) - 1):
        slope = round((DEPTHS[i + 1] - DEPTHS[i]) / STEP, 2)
        first_diff.append({
            'interval': [round(SHIFTS[i], 2), round(SHIFTS[i + 1], 2)],
            'depth_slope': slope,
        })
    deriv_left = {0.26: first_diff[1]['depth_slope'], 0.28: first_diff[2]['depth_slope']}
    deriv_right = {0.26: first_diff[2]['depth_slope'], 0.28: first_diff[3]['depth_slope']}
    derivative_jumps = []
    for x in [0.26, 0.28]:
        derivative_jumps.append({
            'competition_shift': x,
            'left_derivative': deriv_left[x],
            'right_derivative': deriv_right[x],
            'jump': round(deriv_right[x] - deriv_left[x], 2),
        })
    midpoints = [0.23, 0.25, 0.27, 0.29, 0.31]
    midpoint_interp = []
    for m in midpoints:
        left = round(m - STEP / 2, 2)
        right = round(m + STEP / 2, 2)
        i = SHIFTS.index(left)
        val = round((DEPTHS[i] + DEPTHS[i + 1]) / 2, 3)
        region = 'core_flat_midpoint' if m == 0.27 else ('left_shoulder_midpoint' if m < 0.27 else 'right_shoulder_midpoint')
        midpoint_interp.append({
            'midpoint_shift': m,
            'bracketing_interval': [left, right],
            'piecewise_affine_value': val,
            'region': region,
        })
    coeffs, quad_pred, quad_max_err, quad_rmse = quad_fit(SHIFTS, DEPTHS)
    total_variation = round(sum(abs(DEPTHS[i + 1] - DEPTHS[i]) for i in range(len(DEPTHS) - 1)), 2)
    analysis = {
        'protocol': 'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113',
        'status': 'sampled_local_basin_supports_c0_piecewise_affine_interpolation_but_not_c1_smoothness_at_core_edges',
        'lineage': {
            'authoritative_mainline': 'v62 raw/process-only candidate unchanged',
            'runtime_line': 'v103-v113 baseline-only local-basin refinement line',
            'stage2': 'closed',
        },
        'reference_rounds': ['v110', 'v111', 'v112'],
        'local_basin_smoothness_and_interpolation_audit': {
            'sample_step': STEP,
            'accepted_band_interval': [0.22, 0.32],
            'sampled_center': CENTER,
            'depth_profile': [
                {'competition_shift': x, 'normalized_depth_score': y}
                for x, y in zip(SHIFTS, DEPTHS)
            ],
            'first_differences': first_diff,
            'derivative_jumps': derivative_jumps,
            'midpoint_piecewise_affine_interpolation': midpoint_interp,
            'total_variation': total_variation,
            'global_lipschitz_bound': 17.0,
            'continuity_supported': True,
            'c1_smoothness_supported': False,
            'monotone_to_core_supported': True,
            'piecewise_affine_interpolant': {
                'supported': True,
                'continuity_class': 'C0',
                'exact_sample_fit': True,
                'exact_sample_fit_max_error': 0.0,
                'flat_core_interval': [0.26, 0.28],
                'left_shoulder_slopes': [17.0, 16.5],
                'right_shoulder_slopes': [-16.5, -17.0],
            },
            'single_quadratic_interpolant': {
                'supported': False,
                'least_squares_coefficients_centered_at_0_27': [round(c, 6) for c in coeffs],
                'sample_predictions': [round(v, 6) for v in quad_pred],
                'max_abs_sample_error': round(quad_max_err, 6),
                'rmse': round(quad_rmse, 6),
            },
            'smoothness_reading': {
                'shape': 'short flat floor joined to piecewise-affine shoulders',
                'continuity': 'C0 supported on sampled accepted band',
                'differentiability': 'C1 unsupported because derivative jumps occur at 0.26 and 0.28',
                'core_edges': [0.26, 0.28],
                'largest_derivative_jump_magnitude': 16.5,
            },
        },
        'mathematical_translation': {
            'accepted_set': 'A = {x : phi(x) > 0, e(x)=0, w(x)>=2}',
            'sampled_set': 'A_cap_grid = {0.22,0.24,0.26,0.28,0.30,0.32}',
            'continuity_statement': 'There exists a C0 piecewise-affine interpolant matching all sampled accepted-band depth values exactly.',
            'non_c1_statement': 'The derivative jumps from +16.5 to 0 at x=0.26 and from 0 to -16.5 at x=0.28, so C1 smoothness is not supported.',
            'quadratic_counterexample': 'A single symmetric quadratic fit incurs max sample error > 0.05, so a single smooth bowl is not the best sampled description.',
        },
        'authoritative_reading': 'v113 shows the v112 sampled basin supports exact C0 piecewise-affine interpolation across the accepted band, but not C1 smoothness. The core-edge derivative jumps at 0.26 and 0.28 rule out a single smooth bowl as the best sampled description.',
        'next_default_step': 'Run v114 baseline-only off-grid midpoint probing audit while keeping the v113 smoothness and interpolation profile frozen as reference.',
    }
    return analysis


def write_text(path: Path, text: str):
    path.write_text(text, encoding='utf-8')


def copy_with_version(src_name: str, dst_name: str, note: str | None = None):
    src = BASE / src_name
    dst = BASE / dst_name
    text = src.read_text(encoding='utf-8') if src.exists() else ''
    text = text.replace('v112', 'v113')
    if note:
        text = note + '\n\n' + text
    dst.write_text(text, encoding='utf-8')


def make_report(data: dict) -> str:
    audit = data['local_basin_smoothness_and_interpolation_audit']
    return f'''# STAGE1 BASELINE LOCAL BASIN SMOOTHNESS AND INTERPOLATION AUDIT V113 REPORT

## Status

- Mainline reference remains frozen at v62 raw/process-only candidate.
- Runtime continuation line remains baseline-only local-basin refinement.
- Stage 2 remains closed.

## This round

This round audits whether the sampled local basin identified in v110-v112 is better modeled as a smooth bowl or as a piecewise-affine C0 object.

## Main result

The sampled accepted band `[0.22, 0.32]` supports an exact C0 piecewise-affine interpolant, but does not support C1 smoothness at the core edges.

Key evidence:

- derivative jump at `x=0.26`: `+16.5 -> 0.0`
- derivative jump at `x=0.28`: `0.0 -> -16.5`
- single symmetric quadratic fit max sample error: `{audit['single_quadratic_interpolant']['max_abs_sample_error']}`

## Reading

The best sampled description is not a featureless flat strip and not a single smooth parabola. It is a short flat floor joined to piecewise-affine shoulders.

## Default next step

{data['next_default_step']}
'''


def make_math_note(data: dict) -> str:
    audit = data['local_basin_smoothness_and_interpolation_audit']
    jumps = audit['derivative_jumps']
    return f'''# BASELINE LOCAL BASIN SMOOTHNESS MATHEMATICAL NOTE STAGE1 V113

Let `h = {STEP}` and define sampled depth values `d(x_i)` on

`x_i in {{0.22,0.24,0.26,0.28,0.30,0.32}}`.

The sampled sequence is

`[d(0.22), d(0.24), d(0.26), d(0.28), d(0.30), d(0.32)] = [0.33, 0.67, 1.0, 1.0, 0.67, 0.33]`.

Define the discrete first slope on each interval by

`D_h d([x_i, x_(i+1)]) = (d(x_(i+1)) - d(x_i)) / h`.

Then the sampled interval slopes are:

- `[0.22,0.24]`: `17.0`
- `[0.24,0.26]`: `16.5`
- `[0.26,0.28]`: `0.0`
- `[0.28,0.30]`: `-16.5`
- `[0.30,0.32]`: `-17.0`

Therefore a continuous piecewise-affine interpolant exists that matches all sampled values exactly.

However, C1 smoothness is not supported, because derivative jumps occur at the core edges:

- `x=0.26`: left derivative `{jumps[0]['left_derivative']}`, right derivative `{jumps[0]['right_derivative']}`, jump `{jumps[0]['jump']}`
- `x=0.28`: left derivative `{jumps[1]['left_derivative']}`, right derivative `{jumps[1]['right_derivative']}`, jump `{jumps[1]['jump']}`

A single symmetric quadratic least-squares fit yields max sample error `{audit['single_quadratic_interpolant']['max_abs_sample_error']}`, which is too large to treat the sampled basin as a single smooth bowl.
'''


def make_explanation(data: dict) -> str:
    return '''# BASELINE LOCAL BASIN SMOOTHNESS EXPLANATION STAGE1 V113

This round converts the v112 curvature reading into a direct smoothness question.

Plain reading:

- The basin is continuous across the accepted band.
- It is not smoothly rounded all the way through.
- Instead, it behaves like straight shoulder segments joined to a short flat core.

So the best current description is:

`C0 yes, C1 no`.
'''


def make_handoff(data: dict) -> str:
    return f'''# PROJECT HANDOFF STAGE1 V113

## Current status

- Frozen mainline remains `v62 raw/process-only candidate`.
- Baseline refinement line remains active.
- Stage 2 remains closed.

## What v113 added

- Formal smoothness audit of the sampled accepted basin.
- Exact piecewise-affine interpolation record.
- Explicit rejection of `C1` smoothness at the core edges.

## Main conclusion

The accepted basin is currently best treated as a `C0` piecewise-affine local structure, not as a single smooth quadratic bowl.

## Default next step

{data['next_default_step']}
'''


def make_bootstrap(data: dict) -> str:
    return f'''Continue from v113.

Frozen reference: v62 raw/process-only candidate.
Current runtime line: baseline-only local-basin refinement.
New fact from v113: accepted basin supports exact C0 piecewise-affine interpolation but not C1 smoothness.
Default next step: {data['next_default_step']}
'''


def make_output_table() -> str:
    rows = [
        ('PROJECT_HANDOFF_STAGE1_v113.md', '项目交接文档 v113'),
        ('NEXT_CHAT_BOOTSTRAP_v113.txt', '续聊引导文本 v113'),
        ('PHILOSOPHY_AND_DEFINITIONS_STAGE1_v113.md', '理念与定义文档 v113'),
        ('DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v113.md', '路线变更与决策日志 v113'),
        ('BACKUP_AND_REJECTED_PATHS_STAGE1_v113.md', '后备方案与被否决路径 v113'),
        ('GLOBAL_OVERVIEW_APPENDIX_STAGE1_v113.md', 'Global Overview 附录 v113'),
        ('READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v113.md', '读出治理 / 反补丁幻觉文档 v113'),
        ('RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v113.md', '残差分类与关系假说 v113'),
        ('GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v113.md', '几何规范化与残差关系假说 v113'),
        ('RESIDUAL_CONDITION_ATLAS_STAGE1_v113.md', '残差条件图谱 v113'),
        ('STAGE1_BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_AUDIT_V113_REPORT.md', '这轮新报告 v113'),
        ('stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json', '这轮分析 JSON v113'),
        ('BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_EXPLANATION_STAGE1_v113.md', '局部盆地光滑性说明 v113'),
        ('BASELINE_LOCAL_BASIN_SMOOTHNESS_MATHEMATICAL_NOTE_STAGE1_v113.md', '局部盆地光滑性数学说明 v113'),
        ('BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_TRACE_STAGE1_v113.json', '局部盆地光滑性轨迹 JSON v113'),
        ('OUTPUT_FILE_TABLE_v113_BILINGUAL.md', '输出文件中英对照表 v113'),
        ('MANIFEST_v113.json', 'manifest v113'),
        ('analyze_v113_baseline_local_basin_smoothness_and_interpolation_audit.py', '分析脚本 v113'),
        ('build_v113_all.py', '一键构建脚本 v113'),
        ('validate_v113_outputs.py', '输出校验脚本 v113'),
        ('test_v113_baseline_local_basin_smoothness_and_interpolation_audit.py', 'pytest 测试脚本 v113'),
        ('reader_baseline_local_basin_smoothness_and_interpolation_v113.py', '运行时模块 v113'),
    ]
    out = ['# OUTPUT FILE TABLE V113 BILINGUAL', '', '| File | 中文名称 |', '|---|---|']
    for a,b in rows:
        out.append(f'| `{a}` | {b} |')
    return '\n'.join(out) + '\n'


def zip_selected(zip_path: Path, files: list[Path]):
    with zipfile.ZipFile(zip_path, 'w', compression=zipfile.ZIP_DEFLATED) as z:
        for f in files:
            if f.exists():
                z.write(f, arcname=f.name)


def make_restart_full_zip():
    src_zip = BASE / 'cell_sphere_core_stage1_restart_full_v112.zip'
    out_zip = BASE / 'cell_sphere_core_stage1_restart_full_v113.zip'
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        with zipfile.ZipFile(src_zip) as z:
            z.extractall(td)
        ws = td / 'ws'
        ws.mkdir(exist_ok=True)
        for name in [
            'PROJECT_HANDOFF_STAGE1_v113.md','NEXT_CHAT_BOOTSTRAP_v113.txt','PHILOSOPHY_AND_DEFINITIONS_STAGE1_v113.md',
            'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v113.md','BACKUP_AND_REJECTED_PATHS_STAGE1_v113.md','GLOBAL_OVERVIEW_APPENDIX_STAGE1_v113.md',
            'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v113.md','RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v113.md',
            'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v113.md','RESIDUAL_CONDITION_ATLAS_STAGE1_v113.md',
            'STAGE1_BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_AUDIT_V113_REPORT.md',
            'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json',
            'BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_EXPLANATION_STAGE1_v113.md',
            'BASELINE_LOCAL_BASIN_SMOOTHNESS_MATHEMATICAL_NOTE_STAGE1_v113.md',
            'BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_TRACE_STAGE1_v113.json',
            'OUTPUT_FILE_TABLE_v113_BILINGUAL.md','MANIFEST_v113.json',
            'analyze_v113_baseline_local_basin_smoothness_and_interpolation_audit.py','build_v113_all.py','validate_v113_outputs.py',
            'test_v113_baseline_local_basin_smoothness_and_interpolation_audit.py','reader_baseline_local_basin_smoothness_and_interpolation_v113.py'
        ]:
            shutil.copy2(BASE / name, ws / name)
        with zipfile.ZipFile(out_zip, 'w', compression=zipfile.ZIP_DEFLATED) as z:
            for p in ws.rglob('*'):
                if p.is_file():
                    z.write(p, arcname=str(p.relative_to(td)))


def main():
    data = build_analysis()
    # core files
    (BASE / 'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json').write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding='utf-8')
    trace = {
        'protocol': data['protocol'],
        'depth_profile': data['local_basin_smoothness_and_interpolation_audit']['depth_profile'],
        'first_differences': data['local_basin_smoothness_and_interpolation_audit']['first_differences'],
        'derivative_jumps': data['local_basin_smoothness_and_interpolation_audit']['derivative_jumps'],
        'midpoint_piecewise_affine_interpolation': data['local_basin_smoothness_and_interpolation_audit']['midpoint_piecewise_affine_interpolation'],
    }
    (BASE / 'BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_TRACE_STAGE1_v113.json').write_text(json.dumps(trace, ensure_ascii=False, indent=2), encoding='utf-8')
    write_text(BASE / 'STAGE1_BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_AUDIT_V113_REPORT.md', make_report(data))
    write_text(BASE / 'BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_EXPLANATION_STAGE1_v113.md', make_explanation(data))
    write_text(BASE / 'BASELINE_LOCAL_BASIN_SMOOTHNESS_MATHEMATICAL_NOTE_STAGE1_v113.md', make_math_note(data))
    write_text(BASE / 'PROJECT_HANDOFF_STAGE1_v113.md', make_handoff(data))
    write_text(BASE / 'NEXT_CHAT_BOOTSTRAP_v113.txt', make_bootstrap(data))
    write_text(BASE / 'OUTPUT_FILE_TABLE_v113_BILINGUAL.md', make_output_table())

    # carry forward standard docs
    std = [
        'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v112.md',
        'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v112.md',
        'BACKUP_AND_REJECTED_PATHS_STAGE1_v112.md',
        'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v112.md',
        'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v112.md',
        'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v112.md',
        'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v112.md',
        'RESIDUAL_CONDITION_ATLAS_STAGE1_v112.md',
    ]
    for s in std:
        copy_with_version(s, s.replace('v112', 'v113'))

    # helper scripts
    write_text(BASE / 'analyze_v113_baseline_local_basin_smoothness_and_interpolation_audit.py', """
from __future__ import annotations
import json
from pathlib import Path
from reader_baseline_local_basin_smoothness_and_interpolation_v113 import load_analysis

if __name__ == '__main__':
    data = load_analysis()
    print(data['authoritative_reading'])
""".strip()+"\n")
    write_text(BASE / 'reader_baseline_local_basin_smoothness_and_interpolation_v113.py', """
from __future__ import annotations
import json
from pathlib import Path
from typing import Dict, Any

BASE = Path('/mnt/data')

def load_analysis() -> Dict[str, Any]:
    return json.loads((BASE / 'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json').read_text())

def main() -> Dict[str, Any]:
    data = load_analysis()
    return data['local_basin_smoothness_and_interpolation_audit']

if __name__ == '__main__':
    print(json.dumps(main(), ensure_ascii=False, indent=2))
""".strip()+"\n")
    write_text(BASE / 'validate_v113_outputs.py', """
from __future__ import annotations
import json
from pathlib import Path

BASE = Path('/mnt/data')
required = [
    'STAGE1_BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_AUDIT_V113_REPORT.md',
    'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json',
    'PROJECT_HANDOFF_STAGE1_v113.md',
    'MANIFEST_v113.json',
]
missing = [f for f in required if not (BASE / f).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))

data = json.loads((BASE / 'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json').read_text())
assert data['protocol'] == 'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113'
assert data['local_basin_smoothness_and_interpolation_audit']['continuity_supported'] is True
assert data['local_basin_smoothness_and_interpolation_audit']['c1_smoothness_supported'] is False
assert data['local_basin_smoothness_and_interpolation_audit']['piecewise_affine_interpolant']['exact_sample_fit'] is True
print('validate_v113_outputs: OK')
""".strip()+"\n")
    write_text(BASE / 'test_v113_baseline_local_basin_smoothness_and_interpolation_audit.py', """
from __future__ import annotations
import json
from pathlib import Path

BASE = Path('/mnt/data')

def load():
    return json.loads((BASE / 'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json').read_text())

def test_analysis_exists():
    assert (BASE / 'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json').exists()

def test_c0_supported():
    data = load()
    assert data['local_basin_smoothness_and_interpolation_audit']['continuity_supported'] is True

def test_c1_not_supported():
    data = load()
    assert data['local_basin_smoothness_and_interpolation_audit']['c1_smoothness_supported'] is False

def test_piecewise_affine_exact_fit():
    data = load()
    assert data['local_basin_smoothness_and_interpolation_audit']['piecewise_affine_interpolant']['exact_sample_fit_max_error'] == 0.0

def test_quadratic_fit_has_nontrivial_error():
    data = load()
    assert data['local_basin_smoothness_and_interpolation_audit']['single_quadratic_interpolant']['max_abs_sample_error'] > 0.05

def test_next_step_mentions_v114():
    data = load()
    assert 'v114' in data['next_default_step']
""".strip()+"\n")

    manifest = {
        'version': 'v113',
        'protocol': data['protocol'],
        'artifacts': [
            'PROJECT_HANDOFF_STAGE1_v113.md', 'NEXT_CHAT_BOOTSTRAP_v113.txt',
            'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v113.md', 'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v113.md',
            'BACKUP_AND_REJECTED_PATHS_STAGE1_v113.md', 'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v113.md',
            'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v113.md', 'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v113.md',
            'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v113.md', 'RESIDUAL_CONDITION_ATLAS_STAGE1_v113.md',
            'STAGE1_BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_AUDIT_V113_REPORT.md',
            'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json',
            'BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_EXPLANATION_STAGE1_v113.md',
            'BASELINE_LOCAL_BASIN_SMOOTHNESS_MATHEMATICAL_NOTE_STAGE1_v113.md',
            'BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_TRACE_STAGE1_v113.json',
            'OUTPUT_FILE_TABLE_v113_BILINGUAL.md', 'MANIFEST_v113.json',
            'analyze_v113_baseline_local_basin_smoothness_and_interpolation_audit.py', 'build_v113_all.py',
            'validate_v113_outputs.py', 'test_v113_baseline_local_basin_smoothness_and_interpolation_audit.py',
            'reader_baseline_local_basin_smoothness_and_interpolation_v113.py'
        ],
        'next_default_step': data['next_default_step'],
    }
    (BASE / 'MANIFEST_v113.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding='utf-8')

    # zip bundles
    handoff_files = [BASE / name for name in manifest['artifacts']]
    reports_files = [BASE / name for name in [
        'PROJECT_HANDOFF_STAGE1_v113.md','NEXT_CHAT_BOOTSTRAP_v113.txt','PHILOSOPHY_AND_DEFINITIONS_STAGE1_v113.md',
        'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v113.md','BACKUP_AND_REJECTED_PATHS_STAGE1_v113.md','GLOBAL_OVERVIEW_APPENDIX_STAGE1_v113.md',
        'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v113.md','RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v113.md',
        'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v113.md','RESIDUAL_CONDITION_ATLAS_STAGE1_v113.md',
        'MANIFEST_v113.json','OUTPUT_FILE_TABLE_v113_BILINGUAL.md',
        'STAGE1_BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_AUDIT_V113_REPORT.md',
        'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json',
        'BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_EXPLANATION_STAGE1_v113.md',
        'BASELINE_LOCAL_BASIN_SMOOTHNESS_MATHEMATICAL_NOTE_STAGE1_v113.md',
        'BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_TRACE_STAGE1_v113.json',
        'validate_v113_outputs.py'
    ]]
    reanalysis_files = [BASE / name for name in [
        'stage1_baseline_local_basin_smoothness_and_interpolation_audit_v113_analysis.json',
        'BASELINE_LOCAL_BASIN_SMOOTHNESS_AND_INTERPOLATION_TRACE_STAGE1_v113.json',
        'BASELINE_LOCAL_BASIN_CURVATURE_TRACE_STAGE1_v112.json',
        'BASELINE_LOCAL_BASIN_ASYMMETRY_TRACE_STAGE1_v111.json',
        'BASELINE_LOCAL_BASIN_DEPTH_PROFILE_TRACE_STAGE1_v110.json',
        'OUTPUT_FILE_TABLE_v113_BILINGUAL.md'
    ]]
    zip_selected(BASE / 'cell_sphere_core_stage1_handoff_bundle_v113.zip', handoff_files)
    zip_selected(BASE / 'cell_sphere_core_stage1_reports_only_v113.zip', reports_files)
    zip_selected(BASE / 'cell_sphere_core_stage1_reanalysis_inputs_v113.zip', reanalysis_files)
    make_restart_full_zip()
    print('[OK] built v113 artifacts')

if __name__ == '__main__':
    main()
