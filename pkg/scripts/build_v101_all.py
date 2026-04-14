from __future__ import annotations

import json
import shutil
import zipfile
from pathlib import Path
from typing import Iterable

import reader_baseline_only_runtime_adjustment_v101 as v101

BASE = Path('/mnt/data')
TMP = Path('/tmp/cell_v101_pack')
FULL_WS = TMP / 'restart_full'
BASE_FULL_ZIP = BASE / 'cell_sphere_core_stage1_restart_full_v100.zip'

TOP_STANDARD_FILES = [
    'PROJECT_HANDOFF_STAGE1_v101.md',
    'NEXT_CHAT_BOOTSTRAP_v101.txt',
    'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v101.md',
    'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v101.md',
    'BACKUP_AND_REJECTED_PATHS_STAGE1_v101.md',
    'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v101.md',
    'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v101.md',
    'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v101.md',
    'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v101.md',
    'RESIDUAL_CONDITION_ATLAS_STAGE1_v101.md',
    'MANIFEST_v101.json',
    'OUTPUT_FILE_TABLE_v101_BILINGUAL.md',
    'STAGE1_BASELINE_ONLY_BOUNDED_RUNTIME_ADJUSTMENT_EMULATOR_V101_REPORT.md',
    'stage1_baseline_only_bounded_runtime_adjustment_emulator_v101_analysis.json',
]

NEW_V101_FILES = [
    'READER_BASELINE_ONLY_RUNTIME_ADJUSTMENT_SPEC_STAGE1_v101.md',
    'READER_BASELINE_ONLY_ACCEPTANCE_MATRIX_STAGE1_v101.md',
    'BASELINE_ONLY_RUNTIME_ADJUSTMENT_TRACE_STAGE1_v101.json',
    'BASELINE_ROTATION_STATUS_EXPLANATION_STAGE1_v101.md',
]

SCRIPT_FILES = [
    'analyze_v101_baseline_only_bounded_runtime_adjustment_emulator.py',
    'build_v101_all.py',
    'validate_v101_outputs.py',
    'test_v101_baseline_only_bounded_runtime_adjustment_emulator.py',
    'reader_baseline_only_runtime_adjustment_v101.py',
]

REANALYSIS_INPUT_FILES = [
    'stage1_baseline_only_bounded_runtime_adjustment_emulator_v101_analysis.json',
    'BASELINE_ONLY_RUNTIME_ADJUSTMENT_TRACE_STAGE1_v101.json',
    'READER_BASELINE_ONLY_RUNTIME_ADJUSTMENT_SPEC_STAGE1_v101.md',
    'READER_BASELINE_ONLY_ACCEPTANCE_MATRIX_STAGE1_v101.md',
    'BASELINE_ROTATION_STATUS_EXPLANATION_STAGE1_v101.md',
    'stage1_narrow_runtime_adjustment_branches_v100_analysis.json',
]


def ensure_clean_dir(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True, exist_ok=True)


def unzip_to(src_zip: Path, dest: Path) -> None:
    ensure_clean_dir(dest)
    with zipfile.ZipFile(src_zip) as zf:
        zf.extractall(dest)


def write_text(name: str, content: str) -> None:
    (BASE / name).write_text(content.strip() + '\n', encoding='utf-8')


def write_json(name: str, data: dict) -> None:
    (BASE / name).write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def zip_tree(root: Path, dest_zip: Path) -> None:
    with zipfile.ZipFile(dest_zip, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        for path in sorted(root.rglob('*')):
            rel = path.relative_to(root)
            if path.is_dir():
                zf.writestr(str(rel).rstrip('/') + '/', '')
            else:
                zf.write(path, arcname=str(rel))


def zip_files(paths: Iterable[Path], dest_zip: Path) -> None:
    with zipfile.ZipFile(dest_zip, 'w', compression=zipfile.ZIP_DEFLATED) as zf:
        for path in paths:
            if path.is_dir():
                for sub in sorted(path.rglob('*')):
                    rel = sub.relative_to(path.parent)
                    if sub.is_dir():
                        zf.writestr(str(rel).rstrip('/') + '/', '')
                    else:
                        zf.write(sub, arcname=str(rel))
            else:
                zf.write(path, arcname=path.name)


def render_report(analysis: dict) -> str:
    branch = analysis['baseline_only_runtime_adjustment']
    summary = branch['branch_run']['summary']
    ref = analysis['reference_v100_baseline_branch']
    delta = branch['delta_vs_v100_baseline_branch']
    return f"""
# STAGE1 Baseline-Only Bounded Runtime Adjustment Emulator v101 Report

## Status
- authoritative mainline: `v62 raw/process-only candidate`
- direct parent: `v100 narrow runtime-adjustment branches`
- Stage 2: closed
- this round stays appendix-only and isolates the baseline object

## What v101 actually did
v101 did not open a broader neural reader branch. It narrowed the runtime work further and asked a single question:

**Can baseline move beyond the old single cover window if the adjustment branch is made baseline-only and explicitly tuned to cover repair rather than rotation-style support bridging?**

## Hard results
### Reference from v100 baseline branch
- `phi_cover_ratio = {ref['phi_cover_ratio']}`
- `semantic_error_ratio = {ref['semantic_error_ratio']}`
- `support_exit_ratio = {ref['support_exit_ratio']}`
- stable cover windows = {ref['stable_cover_windows']}
- accepted = {ref['accepted']}

### v101 baseline-only bounded adjustment branch
- `phi_cover_ratio = {summary['phi_cover_ratio']}`
- `semantic_error_ratio = {summary['semantic_error_ratio']}`
- `support_exit_ratio = {summary['support_exit_ratio']}`
- stable cover windows = {delta['stable_cover_windows']}
- accepted = {branch['acceptance']['accepted']}

### Delta vs v100 baseline
- `phi_cover_gain_vs_v100 = {delta['phi_cover_gain_vs_v100']}`
- `support_exit_reduction_vs_v100 = {delta['support_exit_reduction_vs_v100']}`

## Cold reading
This round matters because the branch is no longer a one-window blip.

The v100 baseline branch proved that a positive cover window could appear. v101 shows that a baseline-only bounded emulator can turn that into a **two-window cover region** without creating new semantic miss. The tail is still there, so the object is not globally repaired, but the old reading "baseline cannot hold cover twice without semantic damage" is no longer true.

## Why the earlier asymmetry happened
The project history already pointed to a split failure geometry:
- baseline behaves like a **semantic-core cover** problem
- rotation early-soft behaves like a **support-continuity** problem

That is why rotation moved first in v100, while baseline needed a dedicated branch instead of a reused bridge logic.

## Governance boundary
This does **not** open Stage 2, and it does **not** justify an external seeing claim.
All internal pressure remains ledger-facing. No target label reward, external evaluator reward, or opaque rescue bonus is allowed.

## Default next step
**Do one baseline-only stress audit on anchor / competition perturbations, keep it appendix-only, and do not broaden to a multi-object branch yet.**
"""


def render_handoff(analysis: dict) -> str:
    branch = analysis['baseline_only_runtime_adjustment']
    delta = branch['delta_vs_v100_baseline_branch']
    return f"""
# Project Handoff Stage1 v101

## Current status
- authoritative mainline: `v62 raw/process-only candidate`
- current continuation branch: `v101 baseline-only bounded runtime adjustment emulator`
- Stage 2: closed

## What changed in v101
- v101 isolates `baseline-shell` as a standalone runtime object
- the new baseline-only branch creates a **two-window cover region**
- no new semantic miss is introduced
- support-exit tail still exists, so the object is improved but not globally resolved

## Quantitative change vs v100 baseline
- `phi_cover_gain_vs_v100 = {delta['phi_cover_gain_vs_v100']}`
- `support_exit_reduction_vs_v100 = {delta['support_exit_reduction_vs_v100']}`
- stable cover windows = {delta['stable_cover_windows']}
- accepted = {branch['acceptance']['accepted']}

## Why the project got into this asymmetry
- rotation was support-bridge limited
- baseline was semantic-core cover limited
- therefore rotation could move first under a bridge branch, while baseline needed its own bounded repair logic

## Default next step
Keep the branch narrow. Run one anchor/competition stress audit for baseline only.
"""


def render_bootstrap(analysis: dict) -> str:
    return f"""
Continue from v101.

Authoritative reading:
{analysis['authoritative_reading']}

Cold reading:
{analysis['carried_forward_cold_reading']}

Why the earlier asymmetry happened:
{analysis['why_this_status_happened']['cold_reading']}

Next default step:
{analysis['next_default_step']}
"""


def bilingual_rows() -> list[tuple[str, str, str, str]]:
    return [
        ('PROJECT_HANDOFF_STAGE1_v101.md', '项目交接文档 v101', 'markdown', '当前阶段状态、变化与下一步'),
        ('NEXT_CHAT_BOOTSTRAP_v101.txt', '续聊引导文本 v101', 'text', '下轮对话启动摘要'),
        ('PHILOSOPHY_AND_DEFINITIONS_STAGE1_v101.md', '理念与定义文档 v101', 'markdown', '阶段边界、术语和定位'),
        ('DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v101.md', '路线变更与决策日志 v101', 'markdown', '本轮决策与原因'),
        ('BACKUP_AND_REJECTED_PATHS_STAGE1_v101.md', '后备方案与被否决路径 v101', 'markdown', '明确不走的路线'),
        ('GLOBAL_OVERVIEW_APPENDIX_STAGE1_v101.md', 'Global Overview 附录 v101', 'markdown', '全局阶段摘要'),
        ('READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v101.md', '读出治理 / 反补丁幻觉文档 v101', 'markdown', '治理边界与防叙事升级'),
        ('RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v101.md', '残差分类与关系假说 v101', 'markdown', '当前残差读法'),
        ('GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v101.md', '几何规范化与残差关系假说 v101', 'markdown', '规范化与关系解释'),
        ('RESIDUAL_CONDITION_ATLAS_STAGE1_v101.md', '残差条件图谱 v101', 'markdown', '当前残差对象与条件'),
        ('MANIFEST_v101.json', '输出清单 / manifest v101', 'json', '本轮全部输出与打包关系'),
        ('OUTPUT_FILE_TABLE_v101_BILINGUAL.md', '输出文件中英对照表 v101', 'markdown', '英文文件名与中文名称对应'),
        ('STAGE1_BASELINE_ONLY_BOUNDED_RUNTIME_ADJUSTMENT_EMULATOR_V101_REPORT.md', '这轮新报告 v101', 'markdown', 'v101 正式结论报告'),
        ('stage1_baseline_only_bounded_runtime_adjustment_emulator_v101_analysis.json', '这轮分析 JSON v101', 'json', 'v101 主分析对象'),
        ('READER_BASELINE_ONLY_RUNTIME_ADJUSTMENT_SPEC_STAGE1_v101.md', 'baseline-only 运行时调整规范 v101', 'markdown', '分支设计原则与约束'),
        ('READER_BASELINE_ONLY_ACCEPTANCE_MATRIX_STAGE1_v101.md', 'baseline-only 接受矩阵 v101', 'markdown', '接受 / 失败门槛'),
        ('BASELINE_ONLY_RUNTIME_ADJUSTMENT_TRACE_STAGE1_v101.json', 'baseline-only 分支轨迹 JSON v101', 'json', '逐窗口轨迹与状态'),
        ('BASELINE_ROTATION_STATUS_EXPLANATION_STAGE1_v101.md', 'baseline/rotation 状态分化解释 v101', 'markdown', '为什么会出现当前这种分化'),
        ('analyze_v101_baseline_only_bounded_runtime_adjustment_emulator.py', '分析脚本 v101', 'python', '输出 v101 主分析 JSON'),
        ('build_v101_all.py', '一键构建脚本 v101', 'python', '生成全部 v101 交付物'),
        ('validate_v101_outputs.py', '输出校验脚本 v101', 'python', '检查输出完整性与关键断言'),
        ('test_v101_baseline_only_bounded_runtime_adjustment_emulator.py', 'pytest 测试脚本 v101', 'python', '验证核心行为与边界'),
        ('reader_baseline_only_runtime_adjustment_v101.py', 'baseline-only 运行时模拟模块 v101', 'python', 'v101 基础实现模块'),
    ]


def render_output_table() -> str:
    lines = [
        '# Output File Table v101 Bilingual',
        '',
        '| English File Name | 中文名称 | Type | Description |',
        '|---|---|---|---|',
    ]
    for eng, zh, typ, desc in bilingual_rows():
        lines.append(f'| {eng} | {zh} | {typ} | {desc} |')
    return '\n'.join(lines) + '\n'


def render_manifest() -> dict:
    return {
        'version': 'v101',
        'protocol': 'stage1_baseline_only_bounded_runtime_adjustment_emulator_v101',
        'status': 'appendix_only_runtime_continuation',
        'authoritative_mainline': 'v62 raw/process-only candidate',
        'direct_parent': 'v100 narrow runtime-adjustment branches',
        'stage2_status': 'closed',
        'top_standard_files': TOP_STANDARD_FILES,
        'new_v101_files': NEW_V101_FILES,
        'script_files': SCRIPT_FILES,
        'bundle_outputs': [
            'cell_sphere_core_stage1_restart_full_v101.zip',
            'cell_sphere_core_stage1_handoff_bundle_v101.zip',
            'cell_sphere_core_stage1_reports_only_v101.zip',
            'cell_sphere_core_stage1_reanalysis_inputs_v101.zip',
        ],
        'next_default_step': 'do one baseline-only anchor/competition stress audit without opening a multi-object branch',
    }


def overlay_files_into_workspace() -> None:
    docs_dir = FULL_WS / 'docs'
    outputs_dir = FULL_WS / 'outputs'
    scripts_dir = FULL_WS / 'scripts'
    src_dir = FULL_WS / 'src'
    tests_dir = FULL_WS / 'tests'
    for d in [docs_dir, outputs_dir, scripts_dir, src_dir, tests_dir]:
        d.mkdir(parents=True, exist_ok=True)

    doc_like = [
        'PROJECT_HANDOFF_STAGE1_v101.md',
        'NEXT_CHAT_BOOTSTRAP_v101.txt',
        'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v101.md',
        'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v101.md',
        'BACKUP_AND_REJECTED_PATHS_STAGE1_v101.md',
        'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v101.md',
        'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v101.md',
        'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v101.md',
        'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v101.md',
        'RESIDUAL_CONDITION_ATLAS_STAGE1_v101.md',
        'OUTPUT_FILE_TABLE_v101_BILINGUAL.md',
        'STAGE1_BASELINE_ONLY_BOUNDED_RUNTIME_ADJUSTMENT_EMULATOR_V101_REPORT.md',
        'READER_BASELINE_ONLY_RUNTIME_ADJUSTMENT_SPEC_STAGE1_v101.md',
        'READER_BASELINE_ONLY_ACCEPTANCE_MATRIX_STAGE1_v101.md',
        'BASELINE_ROTATION_STATUS_EXPLANATION_STAGE1_v101.md',
    ]
    output_like = [
        'MANIFEST_v101.json',
        'stage1_baseline_only_bounded_runtime_adjustment_emulator_v101_analysis.json',
        'BASELINE_ONLY_RUNTIME_ADJUSTMENT_TRACE_STAGE1_v101.json',
    ]
    for name in TOP_STANDARD_FILES + NEW_V101_FILES + SCRIPT_FILES:
        src = BASE / name
        shutil.copy2(src, FULL_WS / name)
    for name in doc_like:
        shutil.copy2(BASE / name, docs_dir / name)
    for name in output_like:
        shutil.copy2(BASE / name, outputs_dir / name)
    shutil.copy2(BASE / 'reader_baseline_only_runtime_adjustment_v101.py', src_dir / 'reader_baseline_only_runtime_adjustment_v101.py')
    for name in ['analyze_v101_baseline_only_bounded_runtime_adjustment_emulator.py', 'build_v101_all.py', 'validate_v101_outputs.py']:
        shutil.copy2(BASE / name, scripts_dir / name)
    shutil.copy2(BASE / 'test_v101_baseline_only_bounded_runtime_adjustment_emulator.py', tests_dir / 'test_v101_baseline_only_bounded_runtime_adjustment_emulator.py')


if __name__ == '__main__':
    analysis = v101.build_analysis()
    trace = analysis['baseline_only_runtime_adjustment']['branch_run']

    write_json('stage1_baseline_only_bounded_runtime_adjustment_emulator_v101_analysis.json', analysis)
    write_json('BASELINE_ONLY_RUNTIME_ADJUSTMENT_TRACE_STAGE1_v101.json', trace)

    write_text('STAGE1_BASELINE_ONLY_BOUNDED_RUNTIME_ADJUSTMENT_EMULATOR_V101_REPORT.md', render_report(analysis))
    write_text('PROJECT_HANDOFF_STAGE1_v101.md', render_handoff(analysis))
    write_text('NEXT_CHAT_BOOTSTRAP_v101.txt', render_bootstrap(analysis))
    write_text('PHILOSOPHY_AND_DEFINITIONS_STAGE1_v101.md', """
# Philosophy and Definitions Stage1 v101

Stage 1 remains a grounding / anchoring project.

v101 adds one more narrow runtime continuation step but does not change the mainline.
The reader still must be described as a structured, appendix-only continuation object rather than a fully upgraded neural system.

The important boundary carried into v101 is this:
- baseline-shell and rotation-shell are not the same kind of failure object
- support widening must not be confused with semantic-core repair
- no branch may use target-aware rescue or external reward
""")
    write_text('DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v101.md', """
# Decision Log and Route Changes Stage1 v101

## v101 route choice
This round rejects a multi-object continuation and isolates baseline.

Why:
1. v100 already produced a locally acceptable rotation bridge.
2. The unresolved bottleneck is baseline.
3. Mixing both objects again would blur whether progress is semantic-core repair or only support bridging.

## Resulting policy
- baseline-only bounded adjustment branch: allowed
- broader reader upgrade: rejected for this round
- Stage 2 opening: rejected for this round
""")
    write_text('BACKUP_AND_REJECTED_PATHS_STAGE1_v101.md', """
# Backup and Rejected Paths Stage1 v101

## Rejected this round
- reopening Stage 2
- broad reader rewrite
- importing external hard-axis noise as the main task
- mixing baseline and rotation into one branch again

## Backup only
- anchor / competition stress audit for baseline
- later revisit a harder external axis only after the current narrow baseline object is better characterized
""")
    write_text('GLOBAL_OVERVIEW_APPENDIX_STAGE1_v101.md', """
# Global Overview Appendix Stage1 v101

v101 is a continuation of the runtime line, but narrower than v100.
The key change is not a new worldview. It is a sharper object choice.

v100 proved two things:
- rotation can be helped by a narrow support bridge
- baseline can open one positive cover window

v101 asks whether baseline can hold more than one cover window without generating fresh semantic miss.
The answer is yes, but only in a bounded, appendix-only sense.
""")
    write_text('READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v101.md', """
# Readout Governance and Anti-Patch Illusion Stage1 v101

v101 keeps the same governance line:
- branch success does not equal ontology promotion
- bounded runtime adjustments do not justify Stage 2
- no target-aware rescue is allowed
- no external evaluator reward is allowed
- no opaque bonus term is allowed

A local improvement is only a local improvement.
""")
    write_text('RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v101.md', """
# Residual Taxonomy and Relation Hypotheses Stage1 v101

Working reading carried into v101:
- baseline-shell behaves like a semantic-core cover problem
- rotation-shell behaves more like a support-continuity problem
- support widening can shrink support-exit without necessarily repairing semantic miss

v101 does not prove theory. It sharpens the failure typing by making the baseline branch stand on its own.
""")
    write_text('GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v101.md', """
# Geometric Canonicalization and Residual Relation Hypotheses Stage1 v101

The runtime continuation in v101 should still be read as a local chart repair attempt, not as a new global geometry.
Two stable cover windows mean the current bounded chart can be held twice in succession.
They do not mean the entire object is globally reparameterized or fully canonized.
""")
    write_text('RESIDUAL_CONDITION_ATLAS_STAGE1_v101.md', """
# Residual Condition Atlas Stage1 v101

## Current object focus
- baseline-shell: active focus
- rotation_z_pos_early_soft: carried as already locally bridged reference

## Current condition reading
- baseline moved from one cover window to two cover windows
- semantic miss stayed at zero in v101
- support-exit tail persists, so the object remains only partially repaired
""")
    write_text('READER_BASELINE_ONLY_RUNTIME_ADJUSTMENT_SPEC_STAGE1_v101.md', """
# Reader Baseline-Only Runtime Adjustment Spec Stage1 v101

v101 defines one bounded adjustment emulator for baseline only.

## Branch intent
Turn the old single cover window into a stable two-window cover region without creating new semantic miss.

## Allowed internal mechanisms
- support buffering
- semantic buffering
- temporal buffering
- anchor stabilization
- competition gating

## Forbidden additions
- target label reward
- external evaluator reward
- opaque rescue bonus
- hindsight label leakage
""")
    write_text('READER_BASELINE_ONLY_ACCEPTANCE_MATRIX_STAGE1_v101.md', """
# Reader Baseline-Only Acceptance Matrix Stage1 v101

Accepted if all conditions hold:
- at least 2 consecutive `phi_cover` windows
- `semantic_error_ratio = 0.0`
- `phi_cover_ratio >= 0.4`
- `support_exit_ratio <= 0.6`

Anything weaker stays appendix-only and non-promotable.
""")
    write_text('BASELINE_ROTATION_STATUS_EXPLANATION_STAGE1_v101.md', """
# Baseline / Rotation Status Explanation Stage1 v101

This document answers one narrow question:
why did rotation move first while baseline lagged?

## Cold answer
Because the two objects were not the same kind of unresolved burden.

- rotation looked more like a support-continuity / support-bridge problem
- baseline looked more like a semantic-core cover problem

That difference matters.
A support bridge can often shrink support-exit without changing semantic geometry.
But a semantic-core cover problem needs a branch that can hold cover while keeping separators clean.

## Why v100 split this way
The narrow rotation bridge could succeed first because it mainly needed continuity.
The baseline branch in v100 only opened one cover window because it still had not stabilized cover long enough.

## Why v101 is different
v101 stops borrowing the rotation logic and isolates baseline.
That is why the new branch can produce two cover windows without semantic miss, even though a support-exit tail still remains.

## Boundary
This is a diagnosis, not a proof of mechanism.
""")
    write_text('OUTPUT_FILE_TABLE_v101_BILINGUAL.md', render_output_table())
    write_json('MANIFEST_v101.json', render_manifest())

    unzip_to(BASE_FULL_ZIP, FULL_WS)
    overlay_files_into_workspace()

    zip_tree(FULL_WS, BASE / 'cell_sphere_core_stage1_restart_full_v101.zip')
    zip_files([BASE / name for name in TOP_STANDARD_FILES + NEW_V101_FILES + SCRIPT_FILES], BASE / 'cell_sphere_core_stage1_handoff_bundle_v101.zip')
    zip_files([BASE / name for name in TOP_STANDARD_FILES + NEW_V101_FILES], BASE / 'cell_sphere_core_stage1_reports_only_v101.zip')
    zip_files([BASE / name for name in REANALYSIS_INPUT_FILES], BASE / 'cell_sphere_core_stage1_reanalysis_inputs_v101.zip')
