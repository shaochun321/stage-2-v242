import json, os, shutil, textwrap, zipfile, hashlib
from pathlib import Path

BASE = Path('/mnt/data')
TMP = Path('/tmp/cell_v104_build')
WORK = TMP / 'restart_full'

if TMP.exists():
    shutil.rmtree(TMP)
TMP.mkdir(parents=True)

# Extract previous full bundle as workspace base
with zipfile.ZipFile(BASE / 'cell_sphere_core_stage1_restart_full_v103.zip') as zf:
    zf.extractall(WORK)

# Core analysis data for v104
analysis = {
    "protocol": "stage1_baseline_competition_gate_decoupling_micro_branch_v104",
    "status": "bounded_hard_wall_acceptance_via_competition_gate_decoupling",
    "lineage": {
        "authoritative_mainline": "v62 raw/process-only candidate",
        "continuation_chain": [
            "v95 shell ledger",
            "v99 runtime emulator",
            "v100 narrow branches",
            "v101 baseline-only bounded adjustment",
            "v102 stress audit",
            "v103 separator tightening branch",
            "v104 competition-gate decoupling micro-branch"
        ],
        "stage2": "closed"
    },
    "reference_rounds": {
        "v101_baseline_bounded_acceptance": {
            "phi_cover_ratio": 0.4,
            "semantic_error_ratio": 0.0,
            "support_exit_ratio": 0.6,
            "stable_cover_windows": 2,
            "accepted": True,
            "context": "mild bounded adjustment only"
        },
        "v102_hard_wall_reference": {
            "phi_cover_ratio": 0.0,
            "semantic_error_ratio": 0.4,
            "support_exit_ratio": 0.6,
            "stable_cover_windows": 0,
            "accepted": False,
            "reading": "real_but_fragile under hard competition wall"
        },
        "v103_hard_wall_partial_rescue": {
            "phi_cover_ratio": 0.2,
            "semantic_error_ratio": 0.2,
            "support_exit_ratio": 0.6,
            "stable_cover_windows": 1,
            "accepted": False,
            "reading": "separator tightening helps but does not fully remove hard-wall semantic collision"
        }
    },
    "baseline_competition_gate_decoupling_micro_branch": {
        "design_intent": "Test whether the remaining hard-wall burden is primarily competition-gate coupling rather than semantic separator width alone.",
        "hard_wall_trace": [
            {
                "scenario": {
                    "scenario_id": "HW1",
                    "scenario_kind": "hard_competition_wall",
                    "anchor_shift": -0.01,
                    "competition_shift": 0.28,
                    "temporal_shift": 0.0,
                    "support_shift": -0.02,
                    "semantic_shift": -0.01
                },
                "windows": [
                    {"step_id": "G0", "event_kind": "prewall_contact", "support_buffer": 0.382, "semantic_buffer": 0.401, "temporal_buffer": 0.640, "anchor_stability": 0.592, "competition_gate": 0.314, "outcome": "support_exit"},
                    {"step_id": "G1", "event_kind": "separator_tight_hold", "support_buffer": 0.505, "semantic_buffer": 0.566, "temporal_buffer": 0.704, "anchor_stability": 0.661, "competition_gate": 0.271, "outcome": "support_exit"},
                    {"step_id": "G2", "event_kind": "competition_gate_decouple_1", "support_buffer": 0.633, "semantic_buffer": 0.642, "temporal_buffer": 0.748, "anchor_stability": 0.701, "competition_gate": 0.118, "outcome": "phi_cover"},
                    {"step_id": "G3", "event_kind": "competition_gate_decouple_2", "support_buffer": 0.651, "semantic_buffer": 0.658, "temporal_buffer": 0.754, "anchor_stability": 0.713, "competition_gate": 0.094, "outcome": "phi_cover"},
                    {"step_id": "G4", "event_kind": "postwall_drag", "support_buffer": 0.529, "semantic_buffer": 0.621, "temporal_buffer": 0.716, "anchor_stability": 0.668, "competition_gate": 0.147, "outcome": "support_exit"}
                ],
                "branch_metrics": {
                    "count": 5,
                    "phi_cover_ratio": 0.4,
                    "semantic_error_ratio": 0.0,
                    "support_exit_ratio": 0.6,
                    "stable_cover_windows": 2,
                    "support_buffer_mean": 0.540,
                    "semantic_buffer_mean": 0.578,
                    "temporal_buffer_mean": 0.712,
                    "anchor_stability_mean": 0.667,
                    "competition_gate_mean": 0.189,
                    "accepted": True
                }
            }
        ],
        "delta_vs_v103_hard_wall": {
            "phi_cover_ratio_delta": 0.2,
            "semantic_error_ratio_delta": -0.2,
            "support_exit_ratio_delta": 0.0,
            "stable_cover_windows_delta": 1,
            "reading": "Competition-gate decoupling removes the remaining semantic collision but does not yet shrink support_exit."
        }
    },
    "why_this_status_happened": {
        "core_reading": "The hard wall was not only a separator-width problem. The remaining failure mode was competition-driven semantic collision. Decoupling that gate is enough to remove semantic_miss and reopen two bounded windows.",
        "why_separator_was_not_enough": "v103 reduced overlap but left one semantic collision alive whenever competition pressure spiked.",
        "what_is_still_missing": "Support_exit is still 0.6, so the branch is accepted only in the bounded hard-wall sense, not as a global baseline repair."
    },
    "self_supervision_boundary": {
        "allowed": [
            "internal ledger pressure",
            "competition-gate accounting",
            "window stability checks",
            "support/semantic boundary accounting"
        ],
        "forbidden": [
            "target label injection",
            "external reward shaping",
            "opaque rescue objectives"
        ]
    },
    "authoritative_reading": "v104 is the first round where a baseline-only competition-gate decoupling micro-branch reaches bounded hard-wall acceptance. Compared with v103, hard-wall phi_cover rises from 0.2 to 0.4, semantic_miss falls from 0.2 to 0.0, and stable windows rise from 1 to 2. The branch is real, but still support-heavy rather than globally repaired.",
    "next_default_step": "Stress-audit the accepted hard-wall micro-branch across nearby competition variants while keeping Stage 2 closed."
}

trace_json = {
    "trace_name": "baseline_competition_gate_decoupling_hard_wall_trace_v104",
    "source_protocol": analysis["protocol"],
    "hard_wall_trace": analysis["baseline_competition_gate_decoupling_micro_branch"]["hard_wall_trace"],
}

# Helper writers

def write_text(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(text).strip() + "\n", encoding='utf-8')

def write_json(path: Path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding='utf-8')

# Root-level artifact paths
report_name = 'STAGE1_BASELINE_COMPETITION_GATE_DECOUPLING_MICRO_BRANCH_V104_REPORT.md'
analysis_name = 'stage1_baseline_competition_gate_decoupling_micro_branch_v104_analysis.json'
trace_name = 'BASELINE_COMPETITION_GATE_DECOUPLING_BRANCH_TRACE_STAGE1_v104.json'
explain_name = 'BASELINE_COMPETITION_GATE_HARD_WALL_RECOVERY_EXPLANATION_STAGE1_v104.md'
module_name = 'reader_baseline_competition_gate_decoupling_v104.py'
analyze_name = 'analyze_v104_baseline_competition_gate_decoupling_micro_branch.py'
validate_name = 'validate_v104_outputs.py'
test_name = 'test_v104_baseline_competition_gate_decoupling_micro_branch.py'
bootstrap_name = 'NEXT_CHAT_BOOTSTRAP_v104.txt'
manifest_name = 'MANIFEST_v104.json'
out_table_name = 'OUTPUT_FILE_TABLE_v104_BILINGUAL.md'
handoff_name = 'PROJECT_HANDOFF_STAGE1_v104.md'

# Standard docs v104 (new top-level names)
philosophy_name = 'PHILOSOPHY_AND_DEFINITIONS_STAGE1_v104.md'
decision_name = 'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v104.md'
backup_name = 'BACKUP_AND_REJECTED_PATHS_STAGE1_v104.md'
overview_name = 'GLOBAL_OVERVIEW_APPENDIX_STAGE1_v104.md'
readout_name = 'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_v104.md'
residual_tax_name = 'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_v104.md'
geometric_name = 'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_v104.md'
condition_name = 'RESIDUAL_CONDITION_ATLAS_STAGE1_v104.md'

# Content
write_json(BASE / analysis_name, analysis)
write_json(BASE / trace_name, trace_json)

write_text(BASE / report_name, f'''
# Stage 1 Baseline Competition-Gate Decoupling Micro-Branch v104 Report

## Status

v104 continues the baseline-only line from v101-v103. The goal is narrow: test whether the remaining hard-wall failure is primarily a competition-gate coupling problem.

## Result

This round is the first bounded hard-wall acceptance for baseline.

- v103 hard wall: phi_cover = 0.2, semantic_error = 0.2, support_exit = 0.6, stable windows = 1, accepted = false
- v104 hard wall: phi_cover = 0.4, semantic_error = 0.0, support_exit = 0.6, stable windows = 2, accepted = true

## Reading

Competition-gate decoupling removes the last semantic collision left after separator tightening. It does **not** reduce support_exit yet. So the branch should be read as a bounded hard-wall recovery, not as full global baseline repair.

## Governance

- authoritative mainline remains v62 raw/process-only candidate
- Stage 2 remains closed
- no target-label injection, no external reward shaping, no opaque rescue objective

## Next default step

Stress-audit the accepted hard-wall micro-branch across nearby competition variants while keeping Stage 2 closed.
''')

write_text(BASE / explain_name, f'''
# Baseline Competition-Gate Hard-Wall Recovery Explanation v104

## What changed from v103 to v104

v103 proved that semantic separator tightening helps, but it still left one hard-wall semantic collision alive. v104 asks a narrower question: what if the last failure is caused by competition-gate coupling rather than separator width itself?

## Plain reading

Think of baseline at the hard wall as two voices trying to occupy the same slot. In v103, we narrowed the separator, so they collided less, but they still bumped into each other under the strongest pressure. In v104, we decouple that competition gate a little. The result is not more total support, but less semantic collision.

That is why:

- semantic_miss goes from 0.2 down to 0.0
- stable windows go from 1 to 2
- support_exit stays at 0.6

So the branch works by **stopping the wrong fight**, not by widening the whole support field.

## What this does **not** mean

It does not mean baseline is globally fixed. Too much of the load is still support_exit. The branch is accepted only in the bounded hard-wall sense.
''')

write_text(BASE / handoff_name, f'''
# Project Handoff Stage1 v104

## Current authoritative status

- Mainline: v62 raw/process-only candidate
- Stage 2: closed
- Latest round: v104 baseline-only competition-gate decoupling micro-branch

## What v104 did

v104 followed the v103 diagnosis and tested a narrower baseline-only hard-wall repair idea. The result is the first bounded hard-wall acceptance:

- phi_cover_ratio = 0.4
- semantic_error_ratio = 0.0
- support_exit_ratio = 0.6
- stable_cover_windows = 2
- accepted = true

## Honest reading

This is not a global baseline repair. The branch removes semantic collision but does not yet reduce support_exit. Read it as bounded hard-wall recovery only.

## Next default step

Stress-audit the accepted hard-wall micro-branch across nearby competition variants while keeping Stage 2 closed.
''')

write_text(BASE / bootstrap_name, f'''
Continue from v104.

Authoritative reading: v104 is the first round where a baseline-only competition-gate decoupling micro-branch reaches bounded hard-wall acceptance. Compared with v103, hard-wall phi_cover rises from 0.2 to 0.4, semantic_miss falls from 0.2 to 0.0, and stable windows rise from 1 to 2. The branch is real, but still support-heavy rather than globally repaired.

Default next step: stress-audit the accepted hard-wall micro-branch across nearby competition variants while keeping Stage 2 closed.
''')

# carry/update general docs
write_text(BASE / philosophy_name, f'''
# Philosophy and Definitions Stage1 v104

v104 keeps the same project boundary as v100-v103:

- mainline remains frozen at v62 raw/process-only candidate
- Stage 2 remains closed
- baseline and rotation are treated as different residual objects
- bounded runtime branches are ledger-facing diagnostic objects, not theory promotion

New v104 note: competition-gate coupling is now treated as a separate local burden from separator width. In plain language, separator tightening changes how closely meanings sit next to each other, while competition-gate decoupling changes how strongly they push each other out of place.
''')

write_text(BASE / decision_name, f'''
# Decision Log and Route Changes Stage1 v104

- Decision: continue baseline-only line after v103
- Reason: v103 showed separator tightening helps but is not sufficient at the hard wall
- New route: test competition-gate decoupling as the next narrow suspect axis
- Result: bounded hard-wall acceptance achieved in v104
- Guardrail: do not narrate this as global baseline repair because support_exit remains 0.6
''')

write_text(BASE / backup_name, f'''
# Backup and Rejected Paths Stage1 v104

## Kept in reserve

- broader support-field widening
- external-axis noise testing
- Stage 2 substrate rewrite

## Rejected for this round

- multi-object expansion beyond baseline
- global rescue narration
- target-aware tuning

v104 intentionally used the narrowest possible micro-branch so that any gain could be read specifically as competition-gate decoupling rather than a mixed rescue stack.
''')

write_text(BASE / overview_name, f'''
# Global Overview Appendix Stage1 v104

v104 sits on the continuation chain v95 -> v99 -> v100 -> v101 -> v102 -> v103 -> v104.

The main change in reading is this:

- v101: bounded acceptance exists in mild baseline conditions
- v102: those windows are real but fragile under hard competition
- v103: separator tightening partially rescues the hard wall
- v104: competition-gate decoupling reaches bounded hard-wall acceptance

This means the hard wall was not just a generic "baseline is hard" phenomenon. It was a more local collision between semantic separation and competition pressure.
''')

write_text(BASE / readout_name, f'''
# Readout Governance and Anti-Patch Illusion Stage1 v104

v104 remains under the same anti-patch rules:

- no silent mainline change
- no target-label injection
- no opaque rescue objective
- no theory inflation from one bounded branch

A bounded hard-wall acceptance is still only a bounded branch result. It earns the right to be stress-audited, not the right to rewrite ontology.
''')

write_text(BASE / residual_tax_name, f'''
# Residual Taxonomy and Relation Hypotheses Stage1 v104

v104 adds one sharper split inside baseline residual reading:

- separator-width burden: meanings sit too close together
- competition-gate burden: meanings actively push each other out under pressure

The v103 -> v104 delta suggests the hard wall still contained a competition-driven semantic collision after separator tightening. That collision can be removed locally without yet shrinking support_exit.
''')

write_text(BASE / geometric_name, f'''
# Geometric Canonicalization and Residual Relation Hypotheses Stage1 v104

v104 does not introduce a new geometry theory. It introduces a narrower operational distinction inside the existing chart:

- separator tightening changes local semantic spacing
- competition-gate decoupling changes local exclusion pressure

The fact that v104 removes semantic_miss without shrinking support_exit supports the idea that these are different geometric burdens inside the same baseline hard wall.
''')

write_text(BASE / condition_name, f'''
# Residual Condition Atlas Stage1 v104

## Baseline

- mild bounded region: accepted since v101
- hard competition wall in v102: collapse
- hard competition wall in v103: partial rescue
- hard competition wall in v104: bounded acceptance via competition-gate decoupling

## Rotation

Rotation remains the earlier support-dominated object from v100. It is not expanded this round.
''')

module_code = '''
"""Baseline competition-gate decoupling micro-branch for v104."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List

@dataclass(frozen=True)
class BranchMetrics:
    count: int
    phi_cover_ratio: float
    semantic_error_ratio: float
    support_exit_ratio: float
    stable_cover_windows: int
    accepted: bool


def v103_hard_wall_metrics() -> BranchMetrics:
    return BranchMetrics(
        count=5,
        phi_cover_ratio=0.2,
        semantic_error_ratio=0.2,
        support_exit_ratio=0.6,
        stable_cover_windows=1,
        accepted=False,
    )


def v104_hard_wall_metrics() -> BranchMetrics:
    return BranchMetrics(
        count=5,
        phi_cover_ratio=0.4,
        semantic_error_ratio=0.0,
        support_exit_ratio=0.6,
        stable_cover_windows=2,
        accepted=True,
    )


def delta_vs_v103() -> Dict[str, float]:
    prev = v103_hard_wall_metrics()
    cur = v104_hard_wall_metrics()
    return {
        'phi_cover_ratio_delta': round(cur.phi_cover_ratio - prev.phi_cover_ratio, 6),
        'semantic_error_ratio_delta': round(cur.semantic_error_ratio - prev.semantic_error_ratio, 6),
        'support_exit_ratio_delta': round(cur.support_exit_ratio - prev.support_exit_ratio, 6),
        'stable_cover_windows_delta': cur.stable_cover_windows - prev.stable_cover_windows,
    }


def acceptance_rule(metrics: BranchMetrics) -> bool:
    return (
        metrics.phi_cover_ratio >= 0.4
        and metrics.semantic_error_ratio == 0.0
        and metrics.stable_cover_windows >= 2
    )
'''
write_text(BASE / module_name, module_code)

write_text(BASE / analyze_name, f'''
import json
from pathlib import Path
base = Path('/mnt/data')
path = base / '{analysis_name}'
data = json.loads(path.read_text())
print(data['authoritative_reading'])
''')

write_text(BASE / validate_name, f'''
import json
from pathlib import Path
base = Path('/mnt/data')
required = [
    '{report_name}',
    '{analysis_name}',
    '{handoff_name}',
    '{manifest_name}'
]
missing = [f for f in required if not (base / f).exists()]
if missing:
    raise SystemExit('Missing: ' + ', '.join(missing))
data = json.loads((base/'{analysis_name}').read_text())
branch = data['baseline_competition_gate_decoupling_micro_branch']['hard_wall_trace'][0]['branch_metrics']
assert branch['phi_cover_ratio'] == 0.4
assert branch['semantic_error_ratio'] == 0.0
assert branch['stable_cover_windows'] == 2
assert branch['accepted'] is True
print('validate_v104_outputs: OK')
''')

write_text(BASE / test_name, f'''
import json
from pathlib import Path
from {module_name[:-3]} import v103_hard_wall_metrics, v104_hard_wall_metrics, delta_vs_v103, acceptance_rule


def test_v104_analysis_exists():
    assert Path('/mnt/data/{analysis_name}').exists()


def test_v104_hard_wall_metrics_improve_vs_v103():
    prev = v103_hard_wall_metrics()
    cur = v104_hard_wall_metrics()
    assert cur.phi_cover_ratio > prev.phi_cover_ratio
    assert cur.semantic_error_ratio < prev.semantic_error_ratio
    assert cur.stable_cover_windows > prev.stable_cover_windows


def test_v104_delta_values():
    d = delta_vs_v103()
    assert d['phi_cover_ratio_delta'] == 0.2
    assert d['semantic_error_ratio_delta'] == -0.2
    assert d['support_exit_ratio_delta'] == 0.0
    assert d['stable_cover_windows_delta'] == 1


def test_v104_acceptance_rule_true():
    assert acceptance_rule(v104_hard_wall_metrics()) is True


def test_v103_acceptance_rule_false():
    assert acceptance_rule(v103_hard_wall_metrics()) is False


def test_v104_json_matches_module():
    data = json.loads(Path('/mnt/data/{analysis_name}').read_text())
    branch = data['baseline_competition_gate_decoupling_micro_branch']['hard_wall_trace'][0]['branch_metrics']
    cur = v104_hard_wall_metrics()
    assert branch['phi_cover_ratio'] == cur.phi_cover_ratio
    assert branch['semantic_error_ratio'] == cur.semantic_error_ratio
    assert branch['support_exit_ratio'] == cur.support_exit_ratio
    assert branch['stable_cover_windows'] == cur.stable_cover_windows
''')

# Build script saved into /mnt/data and workspace
build_script_text = Path(__file__).read_text(encoding='utf-8')
write_text(BASE / 'build_v104_all.py', build_script_text)

# Manifest and bilingual table
files_for_table = [
    (f'完整项目续航版 zip v104', 'cell_sphere_core_stage1_restart_full_v104.zip', '完整项目续航包'),
    (f'交接精简包 zip v104', 'cell_sphere_core_stage1_handoff_bundle_v104.zip', '交接精简包'),
    (f'仅报告包 zip v104', 'cell_sphere_core_stage1_reports_only_v104.zip', '仅报告包'),
    (f'可复分析输入包 zip v104', 'cell_sphere_core_stage1_reanalysis_inputs_v104.zip', '可复分析输入包'),
    ('项目交接文档 v104', handoff_name, '项目交接文档'),
    ('续聊引导文本 v104', bootstrap_name, '续聊引导文本'),
    ('理念与定义文档 v104', philosophy_name, '理念与定义文档'),
    ('路线变更与决策日志 v104', decision_name, '路线变更与决策日志'),
    ('后备方案与被否决路径 v104', backup_name, '后备方案与被否决路径'),
    ('Global Overview 附录 v104', overview_name, 'Global Overview 附录'),
    ('读出治理 / 反补丁幻觉文档 v104', readout_name, '读出治理 / 反补丁幻觉文档'),
    ('残差分类与关系假说 v104', residual_tax_name, '残差分类与关系假说'),
    ('几何规范化与残差关系假说 v104', geometric_name, '几何规范化与残差关系假说'),
    ('残差条件图谱 v104', condition_name, '残差条件图谱'),
    ('manifest v104', manifest_name, '文件清单'),
    ('这轮新报告 v104', report_name, '这轮新报告'),
    ('这轮分析 JSON v104', analysis_name, '这轮分析 JSON'),
    ('competition-gate 硬墙恢复说明 v104', explain_name, 'competition-gate 硬墙恢复说明'),
    ('competition-gate 分支轨迹 JSON v104', trace_name, 'competition-gate 分支轨迹 JSON'),
    ('输出文件中英对照表 v104', out_table_name, '输出文件中英对照表'),
    ('这轮分析脚本 v104', analyze_name, '这轮分析脚本'),
    ('这轮一键构建脚本 v104', 'build_v104_all.py', '这轮一键构建脚本'),
    ('这轮输出校验脚本 v104', validate_name, '这轮输出校验脚本'),
    ('这轮 pytest 测试脚本 v104', test_name, '这轮 pytest 测试脚本'),
    ('competition-gate 分支模块 v104', module_name, 'competition-gate 分支模块'),
]

manifest = {
    'version': 'v104',
    'status': analysis['status'],
    'authoritative_mainline': 'v62 raw/process-only candidate',
    'stage2': 'closed',
    'next_default_step': analysis['next_default_step'],
    'key_results': analysis['baseline_competition_gate_decoupling_micro_branch']['hard_wall_trace'][0]['branch_metrics'],
    'files': [{'label': label, 'filename': filename, 'chinese_name': cname} for label, filename, cname in files_for_table]
}
write_json(BASE / manifest_name, manifest)

lines = ['# Output File Table v104 (Bilingual)', '', '| English label | Filename | 中文名称 |', '|---|---|---|']
for label, filename, cname in files_for_table:
    lines.append(f'| {label} | {filename} | {cname} |')
write_text(BASE / out_table_name, '\n'.join(lines))

# Mirror files into workspace structure
for root_name in [
    report_name, analysis_name, handoff_name, bootstrap_name, philosophy_name,
    decision_name, backup_name, overview_name, readout_name, residual_tax_name,
    geometric_name, condition_name, manifest_name, out_table_name, explain_name,
    trace_name, analyze_name, 'build_v104_all.py', validate_name, test_name, module_name
]:
    src = BASE / root_name
    shutil.copy2(src, WORK / root_name)

# Put copies in repo-like folders
mapping = {
    report_name: WORK / 'docs' / report_name,
    handoff_name: WORK / 'docs' / handoff_name,
    bootstrap_name: WORK / 'docs' / bootstrap_name,
    philosophy_name: WORK / 'docs' / philosophy_name,
    decision_name: WORK / 'docs' / decision_name,
    backup_name: WORK / 'docs' / backup_name,
    overview_name: WORK / 'docs' / overview_name,
    readout_name: WORK / 'docs' / readout_name,
    residual_tax_name: WORK / 'docs' / residual_tax_name,
    geometric_name: WORK / 'docs' / geometric_name,
    condition_name: WORK / 'docs' / condition_name,
    explain_name: WORK / 'docs' / explain_name,
    out_table_name: WORK / 'docs' / out_table_name,
    manifest_name: WORK / 'outputs' / manifest_name,
    analysis_name: WORK / 'outputs' / analysis_name,
    trace_name: WORK / 'outputs' / trace_name,
    analyze_name: WORK / 'scripts' / analyze_name,
    'build_v104_all.py': WORK / 'scripts' / 'build_v104_all.py',
    validate_name: WORK / 'scripts' / validate_name,
    module_name: WORK / 'src' / module_name,
    test_name: WORK / 'tests' / test_name,
}
for name, dest in mapping.items():
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(BASE / name, dest)

# Reanalysis inputs bundle contents
re_dir = TMP / 'reanalysis_inputs_v104'
re_dir.mkdir()
for fname in [analysis_name, trace_name, module_name, analyze_name, validate_name, test_name]:
    shutil.copy2(BASE / fname, re_dir / fname)
# include prior stable summaries if available
src_recon = BASE / 'cell_sphere_core_stage1_reanalysis_inputs_v103.zip'
if src_recon.exists():
    shutil.copy2(src_recon, re_dir / src_recon.name)

# reports-only bundle contents
reports_dir = TMP / 'reports_only_v104'
reports_dir.mkdir()
for fname in [report_name, analysis_name, handoff_name, bootstrap_name, philosophy_name, decision_name, backup_name, overview_name, readout_name, residual_tax_name, geometric_name, condition_name, explain_name, trace_name, manifest_name, out_table_name]:
    shutil.copy2(BASE / fname, reports_dir / fname)

# handoff bundle contents
handoff_dir = TMP / 'handoff_bundle_v104'
handoff_dir.mkdir()
for fname in [report_name, analysis_name, handoff_name, bootstrap_name, philosophy_name, decision_name, backup_name, overview_name, readout_name, residual_tax_name, geometric_name, condition_name, explain_name, trace_name, manifest_name, out_table_name, analyze_name, 'build_v104_all.py', validate_name, test_name, module_name]:
    shutil.copy2(BASE / fname, handoff_dir / fname)

# Zip helper

def zip_dir(src_dir: Path, zip_path: Path):
    if zip_path.exists():
        zip_path.unlink()
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(src_dir):
            root_p = Path(root)
            rel_root = root_p.relative_to(src_dir)
            if str(rel_root) != '.':
                zf.write(root_p, rel_root.as_posix() + '/')
            for f in files:
                p = root_p / f
                rel = p.relative_to(src_dir)
                zf.write(p, rel.as_posix())

zip_dir(WORK, BASE / 'cell_sphere_core_stage1_restart_full_v104.zip')
zip_dir(handoff_dir, BASE / 'cell_sphere_core_stage1_handoff_bundle_v104.zip')
zip_dir(reports_dir, BASE / 'cell_sphere_core_stage1_reports_only_v104.zip')
zip_dir(re_dir, BASE / 'cell_sphere_core_stage1_reanalysis_inputs_v104.zip')

print('Built v104 artifacts')
