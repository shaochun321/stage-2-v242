from __future__ import annotations

import json
import shutil
import zipfile
from pathlib import Path
from typing import Iterable

import reader_baseline_window_consolidation_stress_audit_v102 as v102

BASE = Path('/mnt/data')
TMP = Path('/tmp/cell_v102_pack')
FULL_WS = TMP / 'restart_full'
BASE_FULL_ZIP = BASE / 'cell_sphere_core_stage1_restart_full_v101.zip'

TOP_STANDARD_FILES = [
    'PROJECT_HANDOFF_STAGE1_v102.md',
    'NEXT_CHAT_BOOTSTRAP_v102.txt',
    'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v102.md',
    'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v102.md',
    'BACKUP_AND_REJECTED_PATHS_STAGE1_v102.md',
    'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v102.md',
    'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v102.md',
    'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v102.md',
    'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v102.md',
    'RESIDUAL_CONDITION_ATLAS_STAGE1_v102.md',
    'MANIFEST_v102.json',
    'OUTPUT_FILE_TABLE_v102_BILINGUAL.md',
    'STAGE1_BASELINE_WINDOW_CONSOLIDATION_STRESS_AUDIT_V102_REPORT.md',
    'stage1_baseline_window_consolidation_stress_audit_v102_analysis.json',
]

NEW_V102_FILES = [
    'READER_BASELINE_WINDOW_CONSOLIDATION_STRESS_AUDIT_SPEC_STAGE1_v102.md',
    'READER_BASELINE_WINDOW_CONSOLIDATION_ACCEPTANCE_MATRIX_STAGE1_v102.md',
    'BASELINE_WINDOW_STRESS_AUDIT_TRACE_STAGE1_v102.json',
    'RESIDUAL_CLASSIFICATION_PLAIN_LANGUAGE_GUIDE_STAGE1_v102.md',
]

SCRIPT_FILES = [
    'analyze_v102_baseline_window_consolidation_stress_audit.py',
    'build_v102_all.py',
    'validate_v102_outputs.py',
    'test_v102_baseline_window_consolidation_stress_audit.py',
    'reader_baseline_window_consolidation_stress_audit_v102.py',
]

REANALYSIS_INPUT_FILES = [
    'stage1_baseline_window_consolidation_stress_audit_v102_analysis.json',
    'BASELINE_WINDOW_STRESS_AUDIT_TRACE_STAGE1_v102.json',
    'READER_BASELINE_WINDOW_CONSOLIDATION_STRESS_AUDIT_SPEC_STAGE1_v102.md',
    'READER_BASELINE_WINDOW_CONSOLIDATION_ACCEPTANCE_MATRIX_STAGE1_v102.md',
    'RESIDUAL_CLASSIFICATION_PLAIN_LANGUAGE_GUIDE_STAGE1_v102.md',
    'stage1_baseline_only_bounded_runtime_adjustment_emulator_v101_analysis.json',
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
    ref = analysis['reference_v101_baseline_branch']
    s = analysis['stress_audit_summary']
    return f"""
# STAGE1 Baseline Window Consolidation Stress Audit v102 Report

## Status
- authoritative mainline: `v62 raw/process-only candidate`
- direct parent: `v101 baseline-only bounded runtime adjustment emulator`
- Stage 2: closed
- this round stays appendix-only and asks whether the v101 cover region is real or only accidental

## What v102 actually did
v102 did not broaden back to a multi-object reader branch.
It kept the object narrow and pressed on one question:

**If we apply bounded anchor / competition / temporal stress around the v101 baseline branch, do the two cover windows still hold?**

## Reference from v101
- `phi_cover_ratio = {ref['phi_cover_ratio']}`
- `semantic_error_ratio = {ref['semantic_error_ratio']}`
- `support_exit_ratio = {ref['support_exit_ratio']}`
- stable cover windows = {ref['stable_cover_windows']}
- accepted = {ref['accepted']}

## Stress audit summary
- mild scenarios accepted = {s['mild_accept_count']} / {s['mild_scenario_count']}
- mild mean `phi_cover_ratio` = {s['mild_mean_phi_cover_ratio']}
- mild mean `support_exit_ratio` = {s['mild_mean_support_exit_ratio']}
- mild minimum stable cover windows = {s['mild_min_stable_cover_windows']}
- semantic miss in mild scenarios = {s['any_semantic_miss_in_mild']}
- hard wall `phi_cover_ratio` = {s['hard_wall_phi_cover_ratio']}
- hard wall stable cover windows = {s['hard_wall_stable_cover_windows']}
- hard wall accepted = {s['hard_wall_accepted']}
- consolidation status = `{s['window_consolidation_status']}`

## Cold reading
The v101 baseline windows are **not a coincidence**.
They survive a bounded set of mild stresses and stay free of semantic miss.
But they also **do not generalize indefinitely**: a hard competition wall collapses the cover region and brings semantic miss back.

So the honest reading is:
**the consolidation is real, but still fragile.**

## Why this matters
This is the first time baseline can be described this cleanly:
- earlier: no positive cover window
- v100: one positive window
- v101: two stable windows
- v102: those two windows survive mild stress, but not a hard wall

That makes baseline a genuine object with a measurable stability band instead of a one-off artifact.

## Governance boundary
This still does **not** open Stage 2.
No target-aware rescue, external reward, or opaque bonus term is allowed.
Everything remains ledger-facing and appendix-only.

## Default next step
**Do one baseline-only semantic separator tightening branch, keep Stage 2 closed, and do not broaden back to multi-object runtime work yet.**
"""


def render_handoff(analysis: dict) -> str:
    s = analysis['stress_audit_summary']
    return f"""
# Project Handoff Stage1 v102

## Current status
- authoritative mainline: `v62 raw/process-only candidate`
- current continuation branch: `v102 baseline window consolidation stress audit`
- Stage 2: closed

## What changed in v102
- v102 keeps the object narrow and stress-tests the v101 baseline branch
- the two baseline cover windows survive all mild stresses in this round
- no semantic miss appears in the mild set
- a hard competition wall still breaks the windows and reintroduces semantic miss

## Quantitative summary
- mild scenarios accepted: {s['mild_accept_count']} / {s['mild_scenario_count']}
- mild minimum stable cover windows: {s['mild_min_stable_cover_windows']}
- hard wall accepted: {s['hard_wall_accepted']}
- hard wall stable cover windows: {s['hard_wall_stable_cover_windows']}
- status: `{s['window_consolidation_status']}`

## Why this round matters
It answers a narrow but important question:
The v101 cover region was not just a lucky replay. It survives bounded pressure.
But the branch is still fragile and should not be narrated as global repair.

## Default next step
Do one baseline-only semantic separator tightening branch.
Keep Stage 2 closed and keep rotation out of the active object set.
"""


def render_bootstrap(analysis: dict) -> str:
    return f"""
Continue from v102.

Authoritative reading:
{analysis['authoritative_reading']}

Why this status happened:
{analysis['why_this_status_happened']['cold_reading']}

Next default step:
{analysis['next_default_step']}
"""


def bilingual_rows() -> list[tuple[str, str, str, str]]:
    return [
        ('PROJECT_HANDOFF_STAGE1_v102.md', '项目交接文档 v102', 'markdown', '当前阶段状态、变化与下一步'),
        ('NEXT_CHAT_BOOTSTRAP_v102.txt', '续聊引导文本 v102', 'text', '下轮对话启动摘要'),
        ('PHILOSOPHY_AND_DEFINITIONS_STAGE1_v102.md', '理念与定义文档 v102', 'markdown', '阶段边界、术语和定位'),
        ('DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v102.md', '路线变更与决策日志 v102', 'markdown', '本轮决策与原因'),
        ('BACKUP_AND_REJECTED_PATHS_STAGE1_v102.md', '后备方案与被否决路径 v102', 'markdown', '明确不走的路线'),
        ('GLOBAL_OVERVIEW_APPENDIX_STAGE1_v102.md', 'Global Overview 附录 v102', 'markdown', '全局阶段摘要'),
        ('READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v102.md', '读出治理 / 反补丁幻觉文档 v102', 'markdown', '治理边界与防叙事升级'),
        ('RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v102.md', '残差分类与关系假说 v102', 'markdown', '当前残差读法'),
        ('GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v102.md', '几何规范化与残差关系假说 v102', 'markdown', '规范化与关系解释'),
        ('RESIDUAL_CONDITION_ATLAS_STAGE1_v102.md', '残差条件图谱 v102', 'markdown', '当前残差对象与条件'),
        ('MANIFEST_v102.json', '输出清单 / manifest v102', 'json', '本轮全部输出与打包关系'),
        ('OUTPUT_FILE_TABLE_v102_BILINGUAL.md', '输出文件中英对照表 v102', 'markdown', '英文文件名与中文名称对应'),
        ('STAGE1_BASELINE_WINDOW_CONSOLIDATION_STRESS_AUDIT_V102_REPORT.md', '这轮新报告 v102', 'markdown', 'v102 正式结论报告'),
        ('stage1_baseline_window_consolidation_stress_audit_v102_analysis.json', '这轮分析 JSON v102', 'json', 'v102 主分析对象'),
        ('READER_BASELINE_WINDOW_CONSOLIDATION_STRESS_AUDIT_SPEC_STAGE1_v102.md', 'baseline 窗口巩固压力审计规范 v102', 'markdown', '分支设计原则与约束'),
        ('READER_BASELINE_WINDOW_CONSOLIDATION_ACCEPTANCE_MATRIX_STAGE1_v102.md', 'baseline 窗口巩固接受矩阵 v102', 'markdown', '接受 / 失败门槛'),
        ('BASELINE_WINDOW_STRESS_AUDIT_TRACE_STAGE1_v102.json', 'baseline 压力审计轨迹 JSON v102', 'json', '各压力场景下的逐窗口轨迹'),
        ('RESIDUAL_CLASSIFICATION_PLAIN_LANGUAGE_GUIDE_STAGE1_v102.md', '残差分类大白话说明书 v102', 'markdown', '用大白话解释残差分类'),
        ('analyze_v102_baseline_window_consolidation_stress_audit.py', '分析脚本 v102', 'python', '输出 v102 主分析 JSON'),
        ('build_v102_all.py', '一键构建脚本 v102', 'python', '生成全部 v102 交付物'),
        ('validate_v102_outputs.py', '输出校验脚本 v102', 'python', '检查输出完整性与关键断言'),
        ('test_v102_baseline_window_consolidation_stress_audit.py', 'pytest 测试脚本 v102', 'python', '验证核心行为与边界'),
        ('reader_baseline_window_consolidation_stress_audit_v102.py', 'baseline 窗口巩固压力审计模块 v102', 'python', 'v102 基础实现模块'),
    ]


def render_output_table() -> str:
    lines = [
        '# Output File Table v102 Bilingual',
        '',
        '| English File Name | 中文名称 | Type | Description |',
        '|---|---|---|---|',
    ]
    for eng, zh, typ, desc in bilingual_rows():
        lines.append(f'| {eng} | {zh} | {typ} | {desc} |')
    return '\n'.join(lines) + '\n'


def render_manifest() -> dict:
    return {
        'version': 'v102',
        'protocol': 'stage1_baseline_window_consolidation_stress_audit_v102',
        'status': 'appendix_only_runtime_continuation',
        'authoritative_mainline': 'v62 raw/process-only candidate',
        'direct_parent': 'v101 baseline-only bounded runtime adjustment emulator',
        'stage2_status': 'closed',
        'top_standard_files': TOP_STANDARD_FILES,
        'new_v102_files': NEW_V102_FILES,
        'script_files': SCRIPT_FILES,
        'bundle_outputs': [
            'cell_sphere_core_stage1_restart_full_v102.zip',
            'cell_sphere_core_stage1_handoff_bundle_v102.zip',
            'cell_sphere_core_stage1_reports_only_v102.zip',
            'cell_sphere_core_stage1_reanalysis_inputs_v102.zip',
        ],
        'next_default_step': 'do one baseline-only semantic separator tightening branch without reopening multi-object runtime work',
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
        'PROJECT_HANDOFF_STAGE1_v102.md',
        'NEXT_CHAT_BOOTSTRAP_v102.txt',
        'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v102.md',
        'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v102.md',
        'BACKUP_AND_REJECTED_PATHS_STAGE1_v102.md',
        'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v102.md',
        'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v102.md',
        'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v102.md',
        'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v102.md',
        'RESIDUAL_CONDITION_ATLAS_STAGE1_v102.md',
        'OUTPUT_FILE_TABLE_v102_BILINGUAL.md',
        'STAGE1_BASELINE_WINDOW_CONSOLIDATION_STRESS_AUDIT_V102_REPORT.md',
        'READER_BASELINE_WINDOW_CONSOLIDATION_STRESS_AUDIT_SPEC_STAGE1_v102.md',
        'READER_BASELINE_WINDOW_CONSOLIDATION_ACCEPTANCE_MATRIX_STAGE1_v102.md',
        'RESIDUAL_CLASSIFICATION_PLAIN_LANGUAGE_GUIDE_STAGE1_v102.md',
    ]
    output_like = [
        'MANIFEST_v102.json',
        'stage1_baseline_window_consolidation_stress_audit_v102_analysis.json',
        'BASELINE_WINDOW_STRESS_AUDIT_TRACE_STAGE1_v102.json',
    ]
    for name in TOP_STANDARD_FILES + NEW_V102_FILES + SCRIPT_FILES:
        shutil.copy2(BASE / name, FULL_WS / name)
    for name in doc_like:
        shutil.copy2(BASE / name, docs_dir / name)
    for name in output_like:
        shutil.copy2(BASE / name, outputs_dir / name)
    shutil.copy2(BASE / 'reader_baseline_window_consolidation_stress_audit_v102.py', src_dir / 'reader_baseline_window_consolidation_stress_audit_v102.py')
    for name in ['analyze_v102_baseline_window_consolidation_stress_audit.py', 'build_v102_all.py', 'validate_v102_outputs.py']:
        shutil.copy2(BASE / name, scripts_dir / name)
    shutil.copy2(BASE / 'test_v102_baseline_window_consolidation_stress_audit.py', tests_dir / 'test_v102_baseline_window_consolidation_stress_audit.py')


if __name__ == '__main__':
    analysis = v102.build_analysis()

    write_json('stage1_baseline_window_consolidation_stress_audit_v102_analysis.json', analysis)
    write_json('BASELINE_WINDOW_STRESS_AUDIT_TRACE_STAGE1_v102.json', {'stress_scenarios': analysis['stress_scenarios']})

    write_text('STAGE1_BASELINE_WINDOW_CONSOLIDATION_STRESS_AUDIT_V102_REPORT.md', render_report(analysis))
    write_text('PROJECT_HANDOFF_STAGE1_v102.md', render_handoff(analysis))
    write_text('NEXT_CHAT_BOOTSTRAP_v102.txt', render_bootstrap(analysis))
    write_text('PHILOSOPHY_AND_DEFINITIONS_STAGE1_v102.md', """
# Philosophy and Definitions Stage1 v102

Stage 1 remains a grounding / anchoring project.

v102 keeps the object even narrower than v101.
It does not introduce a new worldview or a new stage. It only asks whether the baseline cover region discovered in v101 behaves like a real stability band.

Important carried boundary:
- a stable window is not equal to global repair
- stress survival is stronger than a one-off replay
- mild survival and hard failure can coexist honestly
""")
    write_text('DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v102.md', """
# Decision Log and Route Changes Stage1 v102

## v102 route choice
This round rejects both Stage 2 opening and multi-object runtime expansion.

Why:
1. v101 had already shown a two-window baseline region.
2. The immediate question was whether that region was real or accidental.
3. A stress audit answers that more cleanly than broadening the reader again.

## Resulting policy
- baseline-only stress audit: allowed
- multi-object runtime continuation: rejected for this round
- Stage 2 opening: rejected for this round
""")
    write_text('BACKUP_AND_REJECTED_PATHS_STAGE1_v102.md', """
# Backup and Rejected Paths Stage1 v102

## Rejected this round
- reopening Stage 2
- adding new external axes as the main task
- mixing baseline and rotation back into one runtime object
- narrating mild stress survival as global stabilization

## Backup only
- one baseline-only semantic separator tightening branch
- later return to harder external axes only after baseline is tighter internally
""")
    write_text('GLOBAL_OVERVIEW_APPENDIX_STAGE1_v102.md', """
# Global Overview Appendix Stage1 v102

v102 asks a very small but important question:
was the v101 baseline region real?

The answer is now sharper:
- yes under mild bounded stress
- no under a hard competition wall

That means the object has a real stability band, but it is still narrow.
""")
    write_text('READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v102.md', """
# Readout Governance and Anti-Patch Illusion Stage1 v102

v102 keeps the same governance line:
- mild survival does not justify ontology promotion
- a real local band is still only a local band
- no target-aware rescue is allowed
- no external evaluator reward is allowed
- no opaque bonus term is allowed

A branch that survives only bounded stress must still be described honestly as bounded.
""")
    write_text('RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v102.md', """
# Residual Taxonomy and Relation Hypotheses Stage1 v102

Working reading carried into v102:
- baseline-shell behaves like a semantic-core cover problem
- rotation-shell behaves more like a support-continuity problem
- support widening often repairs support-exit first
- semantic-miss returning under hard pressure means the semantic core is still only partly consolidated

v102 does not redefine the taxonomy. It pressure-tests whether the current baseline reading is stable.
""")
    write_text('GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v102.md', """
# Geometric Canonicalization and Residual Relation Hypotheses Stage1 v102

The baseline windows in v102 should still be read as a bounded chart region, not a new global geometry.
A stress-surviving local chart is stronger than a one-off chart, but it is not yet a full canonicalization of the object.
""")
    write_text('RESIDUAL_CONDITION_ATLAS_STAGE1_v102.md', """
# Residual Condition Atlas Stage1 v102

## Current object focus
- baseline-shell: active focus
- rotation_z_pos_early_soft: kept as already bridged reference, not active focus

## Current condition reading
- baseline survives all mild stress scenarios in this round
- baseline still fails under a hard competition wall
- semantic miss remains absent in mild stress but returns under the hard wall
""")
    write_text('READER_BASELINE_WINDOW_CONSOLIDATION_STRESS_AUDIT_SPEC_STAGE1_v102.md', """
# Reader Baseline Window Consolidation Stress Audit Spec Stage1 v102

v102 defines one bounded stress audit for baseline only.

## Audit intent
Check whether the two-window baseline cover region from v101 survives bounded anchor, competition, and temporal pressure.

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
    write_text('READER_BASELINE_WINDOW_CONSOLIDATION_ACCEPTANCE_MATRIX_STAGE1_v102.md', """
# Reader Baseline Window Consolidation Acceptance Matrix Stage1 v102

Overall accepted if all conditions hold:
- every mild scenario keeps at least 2 stable `phi_cover` windows
- no mild scenario creates `semantic_miss`
- the audit still shows one explicit hard-wall failure, proving the branch is bounded rather than magically universal

This matrix is meant to certify a real but still fragile local band.
""")
    write_text('RESIDUAL_CLASSIFICATION_PLAIN_LANGUAGE_GUIDE_STAGE1_v102.md', """
# 残差分类大白话说明书 Stage1 v102

这份文件不讲漂亮术语，只讲人话。

## 1. 先说最简单的一句
**残差，就是“这一次没被当前读取办法吃干净的那部分东西”。**

你可以把它想成：
老师讲完题以后，学生有一部分真的听懂了，另一部分没听懂。那部分没被讲明白、没被稳稳接住的东西，就是残差。

## 2. 为什么项目里老在说 `Phi_k` 和 `R_k`
在这个项目里：
- `Phi_k` 可以粗看成“当前这套图表/读取办法，真正接住了多少”
- `R_k` 可以粗看成“还剩多少没接住”

所以它们像一对账：
- `Phi_k` 是已经入账的
- `R_k` 是还挂在账外的

## 3. 两个最重要的残差：`semantic_miss` 和 `support_exit`
这两个一定要分清，因为它们不是一回事。

### A. semantic_miss
大白话：**不是没看见，而是看错意思了。**

比如本来该判成 baseline，结果你把它读成 translation_x_pos。
这就像：
- 不是“题太难我不会”
- 而是“我把题意理解错了”

所以 `semantic_miss` 比较重，因为它说明当前读法已经开始把“意思”弄错了。

### B. support_exit
大白话：**不是看错意思，而是这东西掉出了你当前这张图表最稳的接球区域。**

它更像：
- 你不是把题看反了
- 而是这题跑到你的笔记范围外了
- 你没法稳稳把它接住

所以 `support_exit` 往往比 `semantic_miss` 轻一点。
它更像“当前支撑不够”，不一定等于“意思已经死掉了”。

## 4. 为什么项目一直强调：很多修复先修的是 `support_exit`
因为有些时候，问题不是“你把意思看反了”，而是“你手伸得不够远，没把球接住”。

这种时候，只要把图表支撑范围弄宽一点，很多残差就会缩小。
这类改善经常先表现成：
- `support_exit` 变少了
- 但 `semantic_miss` 不一定一起变少

这就是为什么前面几轮项目里会出现这种现象：
**切片扩张、source pooling、桥接分支，先救回来的大头，往往是 `support_exit`，不是 `semantic_miss`。**

## 5. 为什么 baseline 和 rotation 会分化
这也是人话版最重要的一点。

### rotation 那条线更像什么？
更像：**桥还没搭稳。**

意思没有完全丢，但连续性 / 支撑不够，所以它更容易被“support bridge”这种办法先拉起来。

### baseline 那条线更像什么？
更像：**核心意思本身没被当前 cover 真正盖住。**

所以 baseline 比 rotation 更麻烦。
它不是简单补一座桥就行，而是要真的把“核心覆盖区”做出来。

这就是为什么：
- rotation 较早出现局部可接受的 branch
- baseline 却拖到后面，才慢慢从 0 个窗口、1 个窗口，走到 2 个窗口

## 6. 再说项目里另外几种残差名字，到底什么意思

### gate-boundary residual
大白话：**已经快到门槛边上了。**

现在还没彻底掉出去，但再来一点扰动，就可能出事。
这类东西最像“悬在门框上”。

### sign-coherent spill
大白话：**大方向没错，但挤偏了。**

比如整体还是沿着对的方向，只是没有落在最该落的位置上。
像车道没逆行，但压线了。

### separator residual
大白话：**两类东西的分界线不够干净。**

不是某个样本完全错了，而是“你画的分界线太挤、太糊、太黏”。
它反映的是分类边界的问题。

### basis/projection residual
大白话：**东西不一定坏了，可能只是你现在看的角度不对。**

这类残差很关键。
因为它提醒我们：
- 不是所有失败都等于“底层信息没了”
- 有些只是“当前投影法不行”

### physical observability residual
大白话：**这次就别轻易甩锅给图表了，因为连更丰富的观察下都看不出稳定结构。**

这是更重的一类。
如果连更丰富的轨迹、更多坐标、更多读法都看不出稳定结构，那才更接近“底层真的看不到了”。

## 7. 为什么要把残差分这么细？
因为如果你不分，所有失败都会混成一句废话：
“反正就是失败了。”

一旦分开，你才能知道：
- 这是看错意思了？
- 还是没接住？
- 还是边界太糊？
- 还是角度投影不对？
- 还是底层真的看不到？

这会直接决定下一步要做什么。

## 8. 现在这个项目里，残差分类已经帮你做到了什么？
至少做到了三件事：

1. **把失败从“一坨黑箱”拆开了。**
2. **让 baseline 和 rotation 被看成两种不同物种，而不是同一种毛病。**
3. **让项目可以诚实地说：有些修复只是在补支撑，不是在重写语义核心。**

## 9. 最后一句最重要的人话
**残差不是单纯的“坏消息”，它其实是在告诉你：当前读取器到底哪里不会、怎么不会、不会到什么程度。**

所以残差分类做得越清楚，项目越不容易自欺。
""")
    write_text('OUTPUT_FILE_TABLE_v102_BILINGUAL.md', render_output_table())
    write_json('MANIFEST_v102.json', render_manifest())

    unzip_to(BASE_FULL_ZIP, FULL_WS)
    overlay_files_into_workspace()

    zip_tree(FULL_WS, BASE / 'cell_sphere_core_stage1_restart_full_v102.zip')
    zip_files([BASE / name for name in TOP_STANDARD_FILES + NEW_V102_FILES + SCRIPT_FILES], BASE / 'cell_sphere_core_stage1_handoff_bundle_v102.zip')
    zip_files([BASE / name for name in TOP_STANDARD_FILES + NEW_V102_FILES], BASE / 'cell_sphere_core_stage1_reports_only_v102.zip')
    zip_files([BASE / name for name in REANALYSIS_INPUT_FILES], BASE / 'cell_sphere_core_stage1_reanalysis_inputs_v102.zip')
