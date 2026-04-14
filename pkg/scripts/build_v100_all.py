from __future__ import annotations

import json
import shutil
import zipfile
from pathlib import Path
from typing import Iterable

import reader_runtime_adjustment_branches_v100 as v100

BASE = Path('/mnt/data')
TMP = Path('/tmp/cell_v100_pack')
FULL_WS = TMP / 'restart_full'
V71_ZIP = BASE / 'cell_sphere_core_stage1_restart_full_v71.zip'

TOP_STANDARD_FILES = [
    'PROJECT_HANDOFF_STAGE1_v100.md',
    'NEXT_CHAT_BOOTSTRAP_v100.txt',
    'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v100.md',
    'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v100.md',
    'BACKUP_AND_REJECTED_PATHS_STAGE1_v100.md',
    'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v100.md',
    'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v100.md',
    'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v100.md',
    'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v100.md',
    'RESIDUAL_CONDITION_ATLAS_STAGE1_v100.md',
    'MANIFEST_v100.json',
    'OUTPUT_FILE_TABLE_v100_BILINGUAL.md',
    'STAGE1_NARROW_RUNTIME_ADJUSTMENT_BRANCHES_V100_REPORT.md',
    'stage1_narrow_runtime_adjustment_branches_v100_analysis.json',
]

NEW_V100_FILES = [
    'READER_RUNTIME_ADJUSTMENT_BRANCHES_SPEC_STAGE1_v100.md',
    'READER_RUNTIME_BRANCH_ACCEPTANCE_MATRIX_STAGE1_v100.md',
    'BASELINE_COVER_REPAIR_BRANCH_TRACE_STAGE1_v100.json',
    'ROTATION_SUPPORT_BRIDGE_BRANCH_TRACE_STAGE1_v100.json',
]

SCRIPT_FILES = [
    'analyze_v100_narrow_runtime_adjustment_branches.py',
    'build_v100_all.py',
    'validate_v100_outputs.py',
    'reader_runtime_adjustment_branches_v100.py',
    'analyze_v99_bounded_reader_runtime_emulator.py',
    'build_v99_all.py',
    'validate_v99_outputs.py',
    'reader_runtime_emulator_v99.py',
    'reader_probe_snapshots_v98.py',
    'reader_hierarchical_ledger_v97.py',
]

TEST_FILES = [
    'test_v100_narrow_runtime_adjustment_branches.py',
    'test_v99_bounded_reader_runtime_emulator.py',
    'test_v98_minimal_reader_probe_snapshots.py',
    'test_v97_hierarchical_reader_ledger_and_self_supervision_boundary.py',
]

OUTPUT_FILES = [
    'stage1_narrow_runtime_adjustment_branches_v100_analysis.json',
    'BASELINE_COVER_REPAIR_BRANCH_TRACE_STAGE1_v100.json',
    'ROTATION_SUPPORT_BRIDGE_BRANCH_TRACE_STAGE1_v100.json',
    'stage1_bounded_reader_runtime_emulator_v99_analysis.json',
    'stage1_minimal_reader_probe_snapshots_v98_analysis.json',
    'stage1_hierarchical_reader_ledger_and_self_supervision_boundary_v97_analysis.json',
]

RECENT_ROOT_FILES = [
    'PROJECT_HANDOFF_STAGE1_v93.md',
    'PROJECT_HANDOFF_STAGE1_v94.md',
    'PROJECT_HANDOFF_STAGE1_v95.md',
    'PROJECT_HANDOFF_STAGE1_v96.md',
    'PROJECT_HANDOFF_STAGE1_v97.md',
    'PROJECT_HANDOFF_STAGE1_v98.md',
    'PROJECT_HANDOFF_STAGE1_v99.md',
    'PROJECT_HANDOFF_STAGE1_v100.md',
    'STAGE1_TRANSLATION_SIGN_SYMMETRY_AND_NONTRANSLATION_SUBATLAS_V93_REPORT.md',
    'STAGE1_PROJECT_STATUS_DIAGNOSIS_AND_ROUTE_CORRECTION_V94_REPORT.md',
    'STAGE1_BASELINE_AND_ROTATION_SHELL_CASE_LEDGER_V95_REPORT.md',
    'STAGE1_READER_STRUCTURE_AND_PROTO_NEURAL_BOUNDARY_V96_REPORT.md',
    'STAGE1_HIERARCHICAL_READER_LEDGER_AND_SELF_SUPERVISION_BOUNDARY_V97_REPORT.md',
    'STAGE1_MINIMAL_READER_PROBE_SNAPSHOTS_V98_REPORT.md',
    'STAGE1_BOUNDED_READER_RUNTIME_EMULATOR_V99_REPORT.md',
    'STAGE1_NARROW_RUNTIME_ADJUSTMENT_BRANCHES_V100_REPORT.md',
    'ChatGPT对话实录-项目理解基础.md',
    '来自其他Ai的评价：项目客观深度分析报告.md',
    '来自其他Ai的评价：创新点不可替代性的完整判断体系与落地方法.md',
    'OUTPUT_FILE_TABLE_v97_BILINGUAL.md',
    'OUTPUT_FILE_TABLE_v98_BILINGUAL.md',
    'OUTPUT_FILE_TABLE_v99_BILINGUAL.md',
    'OUTPUT_FILE_TABLE_v100_BILINGUAL.md',
]


def write(path: Path, text: str) -> None:
    path.write_text(text.strip() + '\n', encoding='utf-8')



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
    baseline = analysis['runtime_adjustment_branches']['baseline_cover_repair_branch']
    rotation = analysis['runtime_adjustment_branches']['rotation_support_bridge_branch']
    bs = baseline['branch_run']['summary']
    rs = rotation['branch_run']['summary']
    return f"""
# STAGE1 Narrow Runtime Adjustment Branches v100 Report

## Status
- Mainline reference remains `v62 raw/process-only candidate`
- Direct parent is `v99 bounded runtime emulator`
- Stage 2 remains closed
- This round stays appendix-only and focuses on narrow runtime-adjustment branches

## What v100 actually did
This round pushed the two v99 runtime objects one step forward without opening Stage 2.

1. A **baseline cover-repair branch** tried to lift `baseline-shell` above the old `phi_cover = 0.0` ceiling.
2. A **rotation support-bridge branch** tried to push `rotation_z_pos_early_soft` beyond the old strict `+0.25 / -0.25` boundary.

## Hard results
### Baseline cover-repair branch
- `phi_cover_ratio = {bs['phi_cover_ratio']}`
- `semantic_error_ratio = {bs['semantic_error_ratio']}`
- `support_exit_ratio = {bs['support_exit_ratio']}`
- stable cover windows = {baseline['delta_vs_v99_full_branch']['stable_cover_windows']}
- accepted = {baseline['acceptance']['accepted']}

Reading: {baseline['reading']}

### Rotation support-bridge branch
- `phi_cover_ratio = {rs['phi_cover_ratio']}`
- `semantic_error_ratio = {rs['semantic_error_ratio']}`
- `support_exit_ratio = {rs['support_exit_ratio']}`
- persistent cover windows = {rotation['delta_vs_v99_full_branch']['persistent_cover_windows']}
- accepted = {rotation['acceptance']['accepted']}

Reading: {rotation['reading']}

## Cold interpretation
The important result is asymmetry.

- `baseline-shell` is no longer stuck at pure zero-cover, but it is still not stable. The branch creates the **first positive cover window** and removes the old semantic-miss window, yet the long support-exit tail remains.
- `rotation_z_pos_early_soft` now has a **locally acceptable narrow branch**: the support bridge yields two cover windows and no new semantic miss while Stage 2 stays closed.

## Governance boundary
This does **not** mean the project has become a full neural system, and it does **not** justify opening Stage 2.
Self-supervision remains restricted to internal ledger-facing losses. No target label reward, external evaluator reward, or opaque rescue objective is allowed.

## Default next step
The default next step is narrower than v100 itself:

**build one bounded runtime-adjustment emulator for baseline only, with the goal of turning the single cover window into a stable multi-window cover region without target-aware rescue.**
"""



def render_handoff(analysis: dict) -> str:
    baseline = analysis['runtime_adjustment_branches']['baseline_cover_repair_branch']
    rotation = analysis['runtime_adjustment_branches']['rotation_support_bridge_branch']
    return f"""
# Project Handoff Stage1 v100

## Current status
- authoritative mainline: `v62 raw/process-only candidate`
- current continuation branch: `v100 narrow runtime-adjustment branches`
- Stage 2: closed

## What changed in v100
- baseline now has a **first positive cover window** through a narrow runtime-adjustment branch
- rotation early-soft now has a **support-bridge branch** with two cover windows and no new semantic miss

## What did not change
- baseline is still unresolved
- no external hard axis was opened
- no claim of external seeing is allowed
- no silent promotion to mainline

## Accepted and non-accepted branches
- baseline cover-repair branch: accepted = {baseline['acceptance']['accepted']}
- rotation support-bridge branch: accepted = {rotation['acceptance']['accepted']}

## Default next step
Continue with a single bounded baseline adjustment emulator and keep all work appendix-only.
"""



def render_bootstrap(analysis: dict) -> str:
    return f"""
Continue from v100.

Authoritative reading:
{analysis['authoritative_reading']}

Default next task:
{analysis['next_default_step']}

Hard boundaries:
- mainline remains v62 raw/process-only candidate
- Stage 2 remains closed
- rotation support-bridge branch is locally acceptable but appendix-only
- baseline still needs stable multi-window cover, not just a first positive cover window
"""



def render_philosophy() -> str:
    return """
# Philosophy and Definitions Stage1 v100

Stage1 still treats the reader as a governed structure, not as a completed general neural system.

For v100, two definitions are added:

1. **narrow runtime-adjustment branch**: a branch that modifies only internal runtime couplings for one already-audited probe object, without opening new task classes or Stage 2 substrate changes.
2. **locally acceptable branch**: a branch that improves a carried-forward object beyond the previous appendix boundary while remaining target-unaware, ledger-facing and reversible.

Self-supervision remains internal only. It may regularize internal losses and ledger consistency, but may not import target labels, external evaluator rewards, hindsight bonuses or opaque rescue objectives.
"""



def render_decision_log() -> str:
    return """
# Decision Log and Route Changes Stage1 v100

- kept Stage 2 closed
- rejected moving directly to a harder external axis in this round
- promoted two narrow runtime-adjustment branches instead
- accepted the rotation support-bridge branch as a local appendix success
- did not accept the baseline cover-repair branch because cover is still single-window and the support-exit tail remains
"""



def render_backup() -> str:
    return """
# Backup and Rejected Paths Stage1 v100

Rejected in this round:
- opening measurement-noise or resolution-noise external axes
- claiming full neural-system status from runtime improvements
- silent promotion of the rotation bridge result to mainline
- declaring baseline solved after only one positive cover window

Backup path if v101 baseline adjustment stalls:
- keep Stage 2 closed
- widen only baseline runtime search inside the current emulator family
- refuse target-aware rescue or hidden objective injection
"""



def render_global() -> str:
    return """
# Global Overview Appendix Stage1 v100

The project now has a short continuation chain:

- v98: minimal probe snapshots
- v99: bounded runtime emulator
- v100: narrow runtime-adjustment branches

The important global change is that the continuation is no longer symmetric.
Rotation early-soft now has a locally acceptable bridge branch, while baseline remains the stricter unresolved object.
"""



def render_governance() -> str:
    return """
# Readout Governance and Anti Patch Illusion Stage1 v100

v100 continues the anti-patch rule in a stricter form.

Allowed:
- local runtime coupling changes inside already-audited probe objects
- branch-level comparison against explicit v99 boundaries
- ledger-facing self-supervision on internal losses

Forbidden:
- target-aware rescue
- hidden objective substitution
- calling a local appendix success a mainline mechanism
- opening Stage 2 because of a single appendix branch result
"""



def render_residual_taxonomy() -> str:
    return """
# Residual Taxonomy and Relation Hypotheses Stage1 v100

v100 adds two runtime-era residual readings.

1. **single-cover emergence**: a residual object that generates its first positive cover window but still fails stability.
2. **bridge-stabilized support continuity**: a residual object whose support continuity can be lifted locally without adding semantic miss.

These are still appendix-level runtime categories, not global ontology claims.
"""



def render_geometric() -> str:
    return """
# Geometric Canonicalization and Residual Relation Hypotheses Stage1 v100

The v100 runtime branches remain downstream of the earlier chart and canonicalization work.
They do not redefine `k`, `Phi`, or the observed slice. They only adjust how already-audited support, temporal and anchor variables couple across short windows.

This means v100 is still a relation-preserving continuation, not a new geometric mechanism.
"""



def render_condition_atlas() -> str:
    return """
# Residual Condition Atlas Stage1 v100

## baseline-shell
- previous state: zero cover in v99 full branch
- current state: first positive cover window appears
- blocking condition: long support-exit tail remains

## rotation_z_pos_early_soft
- previous state: strict partial-rescue boundary only
- current state: two cover windows via support bridge
- blocking condition: still appendix-only, no Stage 2 promotion
"""



def render_spec() -> str:
    return """
# Reader Runtime Adjustment Branches Spec Stage1 v100

Two branch types are allowed in v100:

- **baseline_cover_repair_branch**: may only adjust support/temporal/anchor coupling for the baseline object
- **rotation_support_bridge_branch**: may only adjust recurrent support continuity for the early-soft rotation object

Both branches must remain:
- target-unaware
- ledger-facing
- reversible
- appendix-only
"""



def render_matrix(analysis: dict) -> str:
    b = analysis['runtime_adjustment_branches']['baseline_cover_repair_branch']
    r = analysis['runtime_adjustment_branches']['rotation_support_bridge_branch']
    return f"""
# Reader Runtime Branch Acceptance Matrix Stage1 v100

| Branch | Phi cover | Semantic error | Support exit | Accepted |
|---|---:|---:|---:|---|
| baseline cover repair | {b['branch_run']['summary']['phi_cover_ratio']} | {b['branch_run']['summary']['semantic_error_ratio']} | {b['branch_run']['summary']['support_exit_ratio']} | {b['acceptance']['accepted']} |
| rotation support bridge | {r['branch_run']['summary']['phi_cover_ratio']} | {r['branch_run']['summary']['semantic_error_ratio']} | {r['branch_run']['summary']['support_exit_ratio']} | {r['acceptance']['accepted']} |
"""



def render_output_table() -> str:
    rows = [
        ('完整项目续航版 zip v100', 'cell_sphere_core_stage1_restart_full_v100.zip'),
        ('交接精简包 zip v100', 'cell_sphere_core_stage1_handoff_bundle_v100.zip'),
        ('仅报告包 zip v100', 'cell_sphere_core_stage1_reports_only_v100.zip'),
        ('可复分析输入包 zip v100', 'cell_sphere_core_stage1_reanalysis_inputs_v100.zip'),
        ('项目交接文档 v100', 'PROJECT_HANDOFF_STAGE1_v100.md'),
        ('续聊引导文本 v100', 'NEXT_CHAT_BOOTSTRAP_v100.txt'),
        ('理念与定义文档 v100', 'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v100.md'),
        ('路线变更与决策日志 v100', 'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v100.md'),
        ('后备方案与被否决路径 v100', 'BACKUP_AND_REJECTED_PATHS_STAGE1_v100.md'),
        ('Global Overview 附录 v100', 'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v100.md'),
        ('读出治理 / 反补丁幻觉文档 v100', 'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v100.md'),
        ('残差分类与关系假说 v100', 'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v100.md'),
        ('几何规范化与残差关系假说 v100', 'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v100.md'),
        ('残差条件图谱 v100', 'RESIDUAL_CONDITION_ATLAS_STAGE1_v100.md'),
        ('manifest v100', 'MANIFEST_v100.json'),
        ('这轮新报告 v100', 'STAGE1_NARROW_RUNTIME_ADJUSTMENT_BRANCHES_V100_REPORT.md'),
        ('这轮分析 JSON v100', 'stage1_narrow_runtime_adjustment_branches_v100_analysis.json'),
        ('读取器运行时调整分支规范 v100', 'READER_RUNTIME_ADJUSTMENT_BRANCHES_SPEC_STAGE1_v100.md'),
        ('读取器运行时分支接受矩阵 v100', 'READER_RUNTIME_BRANCH_ACCEPTANCE_MATRIX_STAGE1_v100.md'),
        ('baseline 覆盖修复分支轨迹 JSON v100', 'BASELINE_COVER_REPAIR_BRANCH_TRACE_STAGE1_v100.json'),
        ('rotation 支撑桥接分支轨迹 JSON v100', 'ROTATION_SUPPORT_BRIDGE_BRANCH_TRACE_STAGE1_v100.json'),
        ('分析脚本 v100', 'analyze_v100_narrow_runtime_adjustment_branches.py'),
        ('一键构建脚本 v100', 'build_v100_all.py'),
        ('输出校验脚本 v100', 'validate_v100_outputs.py'),
        ('pytest 测试脚本 v100', 'test_v100_narrow_runtime_adjustment_branches.py'),
        ('运行时调整分支模块 v100', 'reader_runtime_adjustment_branches_v100.py'),
    ]
    lines = ['# Output File Table v100 Bilingual', '', '| 中文名称 | File |', '|---|---|']
    for zh, fn in rows:
        lines.append(f'| {zh} | {fn} |')
    return '\n'.join(lines)



def create_manifest(file_names: list[str]) -> dict:
    return {
        'version': 'v100',
        'status': 'appendix_only_narrow_runtime_adjustment_branches',
        'mainline_reference': 'v62 raw/process-only candidate',
        'stage2_status': 'closed',
        'files': file_names,
    }



def copy_if_exists(name: str, dest: Path) -> None:
    src = BASE / name
    if src.exists():
        shutil.copy2(src, dest / name)



def stage_workspace() -> None:
    if TMP.exists():
        shutil.rmtree(TMP)
    TMP.mkdir(parents=True)
    with zipfile.ZipFile(V71_ZIP) as zf:
        zf.extractall(FULL_WS)
    for junk in ['.pytest_cache', '__pycache__']:
        p = FULL_WS / junk
        if p.exists():
            shutil.rmtree(p, ignore_errors=True)

    for d in ['docs', 'outputs', 'scripts', 'src', 'tests', 'reconstructed_panel_summaries_v71']:
        (FULL_WS / d).mkdir(exist_ok=True)

    for name in RECENT_ROOT_FILES + TOP_STANDARD_FILES + NEW_V100_FILES:
        copy_if_exists(name, FULL_WS)
    for name in TOP_STANDARD_FILES + NEW_V100_FILES:
        copy_if_exists(name, FULL_WS / 'docs')
    for name in OUTPUT_FILES:
        copy_if_exists(name, FULL_WS / 'outputs')
    for name in SCRIPT_FILES:
        copy_if_exists(name, FULL_WS / 'scripts')
    for name in TEST_FILES:
        copy_if_exists(name, FULL_WS / 'tests')
    for name in ['reader_hierarchical_ledger_v97.py', 'reader_probe_snapshots_v98.py', 'reader_runtime_emulator_v99.py', 'reader_runtime_adjustment_branches_v100.py']:
        copy_if_exists(name, FULL_WS / 'src')

    # overwrite canonical docs with v100 content
    canon_map = {
        'PHILOSOPHY_AND_DEFINITIONS_STAGE1.md': 'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v100.md',
        'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1.md': 'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v100.md',
        'BACKUP_AND_REJECTED_PATHS_STAGE1.md': 'BACKUP_AND_REJECTED_PATHS_STAGE1_v100.md',
        'GLOBAL_OVERVIEW_APPENDIX.md': 'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v100.md',
        'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1.md': 'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v100.md',
        'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1.md': 'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v100.md',
        'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1.md': 'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v100.md',
        'RESIDUAL_CONDITION_ATLAS_STAGE1.md': 'RESIDUAL_CONDITION_ATLAS_STAGE1_v100.md',
    }
    for generic, versioned in canon_map.items():
        shutil.copy2(BASE / versioned, FULL_WS / 'docs' / generic)



def main() -> None:
    analysis = v100.build_analysis()

    (BASE / 'stage1_narrow_runtime_adjustment_branches_v100_analysis.json').write_text(
        json.dumps(analysis, indent=2, ensure_ascii=False) + '\n', encoding='utf-8'
    )
    (BASE / 'BASELINE_COVER_REPAIR_BRANCH_TRACE_STAGE1_v100.json').write_text(
        json.dumps(analysis['runtime_adjustment_branches']['baseline_cover_repair_branch']['branch_run'], indent=2, ensure_ascii=False) + '\n', encoding='utf-8'
    )
    (BASE / 'ROTATION_SUPPORT_BRIDGE_BRANCH_TRACE_STAGE1_v100.json').write_text(
        json.dumps(analysis['runtime_adjustment_branches']['rotation_support_bridge_branch']['branch_run'], indent=2, ensure_ascii=False) + '\n', encoding='utf-8'
    )

    write(BASE / 'STAGE1_NARROW_RUNTIME_ADJUSTMENT_BRANCHES_V100_REPORT.md', render_report(analysis))
    write(BASE / 'PROJECT_HANDOFF_STAGE1_v100.md', render_handoff(analysis))
    write(BASE / 'NEXT_CHAT_BOOTSTRAP_v100.txt', render_bootstrap(analysis))
    write(BASE / 'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v100.md', render_philosophy())
    write(BASE / 'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v100.md', render_decision_log())
    write(BASE / 'BACKUP_AND_REJECTED_PATHS_STAGE1_v100.md', render_backup())
    write(BASE / 'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v100.md', render_global())
    write(BASE / 'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v100.md', render_governance())
    write(BASE / 'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v100.md', render_residual_taxonomy())
    write(BASE / 'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v100.md', render_geometric())
    write(BASE / 'RESIDUAL_CONDITION_ATLAS_STAGE1_v100.md', render_condition_atlas())
    write(BASE / 'READER_RUNTIME_ADJUSTMENT_BRANCHES_SPEC_STAGE1_v100.md', render_spec())
    write(BASE / 'READER_RUNTIME_BRANCH_ACCEPTANCE_MATRIX_STAGE1_v100.md', render_matrix(analysis))
    write(BASE / 'OUTPUT_FILE_TABLE_v100_BILINGUAL.md', render_output_table())

    manifest_files = TOP_STANDARD_FILES + NEW_V100_FILES + SCRIPT_FILES[:5] + TEST_FILES + [
        'cell_sphere_core_stage1_restart_full_v100.zip',
        'cell_sphere_core_stage1_handoff_bundle_v100.zip',
        'cell_sphere_core_stage1_reports_only_v100.zip',
        'cell_sphere_core_stage1_reanalysis_inputs_v100.zip',
    ]
    (BASE / 'MANIFEST_v100.json').write_text(json.dumps(create_manifest(manifest_files), indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

    stage_workspace()

    zip_tree(FULL_WS, BASE / 'cell_sphere_core_stage1_restart_full_v100.zip')
    handoff_paths = [BASE / name for name in TOP_STANDARD_FILES + NEW_V100_FILES + ['analyze_v100_narrow_runtime_adjustment_branches.py', 'build_v100_all.py', 'validate_v100_outputs.py', 'test_v100_narrow_runtime_adjustment_branches.py', 'reader_runtime_adjustment_branches_v100.py']]
    zip_files(handoff_paths, BASE / 'cell_sphere_core_stage1_handoff_bundle_v100.zip')
    report_paths = [BASE / name for name in TOP_STANDARD_FILES + NEW_V100_FILES]
    zip_files(report_paths, BASE / 'cell_sphere_core_stage1_reports_only_v100.zip')
    reanalysis_paths = [BASE / name for name in [
        'stage1_minimal_reader_probe_snapshots_v98_analysis.json',
        'stage1_bounded_reader_runtime_emulator_v99_analysis.json',
        'stage1_narrow_runtime_adjustment_branches_v100_analysis.json',
        'BASELINE_COVER_REPAIR_BRANCH_TRACE_STAGE1_v100.json',
        'ROTATION_SUPPORT_BRIDGE_BRANCH_TRACE_STAGE1_v100.json',
        'reader_probe_snapshots_v98.py',
        'reader_runtime_emulator_v99.py',
        'reader_runtime_adjustment_branches_v100.py',
        'analyze_v100_narrow_runtime_adjustment_branches.py',
    ]]
    zip_files(reanalysis_paths, BASE / 'cell_sphere_core_stage1_reanalysis_inputs_v100.zip')
    print('[OK] built v100 artifacts')


if __name__ == '__main__':
    main()
