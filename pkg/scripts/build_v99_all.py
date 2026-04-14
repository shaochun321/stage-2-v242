from __future__ import annotations

import json
from pathlib import Path
from textwrap import dedent
import sys

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'src'
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import reader_runtime_emulator_v99 as v99  # type: ignore

VERSION = 'v99'
OUTPUT_DIR = ROOT / 'outputs' / 'stage1_bounded_reader_runtime_emulator_v99'
DOCS_DIR = ROOT / 'docs'
SCRIPTS_DIR = ROOT / 'scripts'
TESTS_DIR = ROOT / 'tests'


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.rstrip() + '\n', encoding='utf-8')


def write_json(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


def main() -> None:
    analysis = v99.build_analysis()
    comparison = analysis['runtime_emulator']
    baseline = comparison['baseline_semantic_core_probe']
    rotation = comparison['rotation_support_continuity_probe']
    traces = v99.build_trace_examples()
    events = v99.build_event_stream_examples()

    baseline_local = baseline['local_only']['summary']
    baseline_full = baseline['full_branch']['summary']
    baseline_delta = baseline['delta']
    rotation_local = rotation['local_only']['summary']
    rotation_full = rotation['full_branch']['summary']
    rotation_delta = rotation['delta']

    report = dedent(f"""
    # STAGE1 BOUNDED READER RUNTIME EMULATOR — {VERSION.upper()} REPORT

    ## Position
    v99 continues the project as a workspace-style appendix continuation on top of the frozen `v62 raw/process-only candidate` mainline.
    It does not open Stage 2, does not claim fresh raw-root reruns, and does not promote the reader into a full neural system.

    ## What v99 actually does
    v99 turns the two v98 minimal probe snapshots into bounded runtime emulators with explicit window-by-window state updates.
    The target objects remain:
    - `baseline-shell`
    - `rotation_z_pos_early_soft`

    Each runtime emulator is narrow, auditable and ledger-facing. Internal self-supervision is allowed only as consistency pressure on chart, support and separator states.

    ## Runtime result 1 — baseline semantic core probe
    Local-only runtime reproduces the carried-forward boundary:
    - phi_cover_ratio = {baseline_local['phi_cover_ratio']}
    - semantic_error_ratio = {baseline_local['semantic_error_ratio']}
    - support_exit_ratio = {baseline_local['support_exit_ratio']}

    Full-branch runtime also reproduces the carried-forward boundary:
    - phi_cover_ratio = {baseline_full['phi_cover_ratio']}
    - semantic_error_ratio = {baseline_full['semantic_error_ratio']}
    - support_exit_ratio = {baseline_full['support_exit_ratio']}

    Delta reading:
    - semantic_rescue_mass = {baseline_delta['semantic_rescue_mass']}
    - support_conversion_mass = {baseline_delta['support_conversion_mass']}
    - conversion_ratio = {baseline_delta['conversion_ratio']}

    Cold verdict:
    **baseline remains `conversion_without_cover_repair`**.
    The full branch reduces semantic miss, but that rescued mass converts one-for-one into support exit while phi-cover stays at zero.

    ## Runtime result 2 — rotation support continuity probe
    Local-only runtime reproduces the carried-forward boundary:
    - phi_cover_ratio = {rotation_local['phi_cover_ratio']}
    - support_exit_ratio = {rotation_local['support_exit_ratio']}

    Full-branch runtime reproduces the carried-forward boundary:
    - phi_cover_ratio = {rotation_full['phi_cover_ratio']}
    - support_exit_ratio = {rotation_full['support_exit_ratio']}

    Delta reading:
    - phi_cover_gain = {rotation_delta['phi_cover_gain']}
    - support_exit_reduction = {rotation_delta['support_exit_reduction']}
    - new_semantic_miss_ratio = {rotation_delta['new_semantic_miss_ratio']}

    Cold verdict:
    **rotation early-soft remains `partial_rescue_but_at_strict_boundary`**.
    The runtime now yields exactly one real cover window, but only at the strict `+0.25 / -0.25` boundary, not beyond it.

    ## Self-supervision boundary
    Internal self-supervision is kept deliberately narrow:
    - allowed: next-event consistency, cross-window consistency, support continuity violation, cross-level agreement, anchor stability drift, semantic separator drift
    - forbidden: target label loss, external evaluator reward, manual target threshold sculpting, opaque high-capacity rescue objective

    So the project can discuss proto-neural self-stabilization without silently turning the reader into a target-aware learner.

    ## Authoritative reading
    {analysis['authoritative_reading']}

    ## Default next step
    The next step is **not** Stage 2 and **not** the harder external noise axis.
    The default next move is to build two narrow runtime-adjustment branches:
    1. lift baseline phi-cover above zero without target-aware relabeling
    2. push rotation support continuity beyond the current `+0.25 / -0.25` boundary without introducing semantic miss
    """)

    spec_doc = dedent(f"""
    # READER RUNTIME EMULATOR SPEC — Stage1 {VERSION}

    ## Scope
    v99 upgrades the v98 probe snapshots into bounded runtime emulators.
    The emulators are not raw-root reruns and not hardware claims.

    ## Emulator A — baseline_semantic_core_probe
    Target object: `baseline-shell`

    Internal state:
    - support_buffer
    - semantic_buffer
    - temporal_buffer
    - anchor_stability
    - competition_gate

    Allowed structure:
    - chart-coupled comparator
    - short-horizon chart memory
    - narrow semantic competition gate

    Forbidden structure:
    - target-aware relabeling
    - opaque deep classifier
    - manual score sculpture

    Acceptance gate:
    - phi_cover_ratio > 0.0
    - conversion_ratio < 0.5

    ## Emulator B — rotation_support_continuity_probe
    Target object: `rotation_z_pos_early_soft`

    Internal state:
    - support_buffer
    - temporal_buffer
    - anchor_stability
    - recurrent_support
    - fatigue_gate

    Allowed structure:
    - eventized local propagation
    - recurrent support extender
    - transient fatigue gate

    Forbidden structure:
    - opaque rescuer
    - semantic repainting without support recovery
    - global retuning on target rows

    Acceptance gate:
    - phi_cover_gain > 0.25
    - support_exit_reduction > 0.25
    - new_semantic_miss_ratio == 0.0
    """)

    state_machines = dedent(f"""
    # READER RUNTIME STATE MACHINES — Stage1 {VERSION}

    ## Baseline state machine
    Event stream -> chart state -> semantic competition -> outcome ledger

    Outcome rule:
    - `phi_cover` if support, semantic and anchor all clear the cover gate
    - `semantic_miss` if support remains present but semantic separation fails
    - `support_exit` otherwise

    Observed full-branch path:
    `semantic_miss -> support_exit -> support_exit -> support_exit`

    ## Rotation early-soft state machine
    Event stream -> recurrent support build-up -> fatigue-controlled continuity -> outcome ledger

    Outcome rule:
    - `phi_cover` if support, temporal continuity and anchor all clear the cover gate
    - `support_exit` otherwise

    Observed full-branch path:
    `support_exit -> phi_cover -> support_exit -> support_exit`
    """)

    gates_doc = dedent(f"""
    # READER RUNTIME ACCEPTANCE AND FAILURE GATES — Stage1 {VERSION}

    ## Baseline acceptance
    Current result:
    - phi_cover_ratio = {baseline_full['phi_cover_ratio']}
    - conversion_ratio = {baseline_delta['conversion_ratio']}
    - accepted = {baseline['acceptance']['accepted']}

    Failure signatures:
    - {', '.join(baseline['acceptance']['reasons'])}

    ## Rotation acceptance
    Current result:
    - phi_cover_gain = {rotation_delta['phi_cover_gain']}
    - support_exit_reduction = {rotation_delta['support_exit_reduction']}
    - new_semantic_miss_ratio = {rotation_delta['new_semantic_miss_ratio']}
    - accepted = {rotation['acceptance']['accepted']}

    Failure signatures:
    - {', '.join(rotation['acceptance']['reasons'])}
    """)

    self_supervision_doc = dedent(f"""
    # READER RUNTIME SELF-SUPERVISION BOUNDARY — Stage1 {VERSION}

    v99 keeps self-supervision strictly internal.

    ## What is allowed
    - chart consistency pressure
    - support continuity pressure
    - anchor stability pressure
    - semantic separator drift pressure

    ## What is forbidden
    - target label loss
    - external evaluator reward
    - manual threshold sculpting
    - opaque rescue objectives

    ## Interpretation
    The reader may self-stabilize its own ledger-facing dynamics, but it may not quietly become an externally rewarded task learner.
    """)

    handoff = dedent(f"""
    # PROJECT HANDOFF — Stage1 {VERSION}

    ## Current authoritative status
    - Mainline remains `v62 raw/process-only candidate`
    - Stage 2 remains closed
    - v99 is appendix-only runtime continuation

    ## What v99 did
    - upgraded the v98 snapshots into bounded runtime emulators
    - preserved the baseline cold reading as `conversion_without_cover_repair`
    - preserved the rotation early-soft cold reading as `partial rescue at strict boundary`
    - formalized a narrow self-supervision boundary for the reader

    ## Key runtime facts
    - baseline local_only: phi={baseline_local['phi_cover_ratio']}, semantic={baseline_local['semantic_error_ratio']}, support_exit={baseline_local['support_exit_ratio']}
    - baseline full_branch: phi={baseline_full['phi_cover_ratio']}, semantic={baseline_full['semantic_error_ratio']}, support_exit={baseline_full['support_exit_ratio']}
    - rotation local_only: phi={rotation_local['phi_cover_ratio']}, support_exit={rotation_local['support_exit_ratio']}
    - rotation full_branch: phi={rotation_full['phi_cover_ratio']}, support_exit={rotation_full['support_exit_ratio']}

    ## Default next step
    Keep Stage 2 closed and push two narrow runtime-adjustment branches only:
    1. baseline cover-lift branch
    2. rotation continuity-beyond-boundary branch
    """)

    bootstrap = dedent(f"""
    Stage1 is currently at {VERSION}.
    Frozen mainline is still v62 raw/process-only candidate.
    The latest appendix result is a bounded runtime emulator for two reader probes.

    Cold reading:
    - baseline still fails by conversion_without_cover_repair
    - rotation early-soft still reaches only the strict +0.25 / -0.25 partial-rescue boundary

    Next default task:
    build two narrow runtime-adjustment branches without opening Stage 2.
    """)

    philosophy = dedent(f"""
    # PHILOSOPHY AND DEFINITIONS — Stage1 {VERSION}

    v99 adds one discipline rule:
    the reader may now be discussed as a **bounded proto-neural runtime**, but only if all dynamics remain chart-bound, ledger-facing and auditable.

    `R_k / Phi_k` remain internal structured tuples and traces, not free-floating symbols.
    Self-supervision is permitted only as internal consistency pressure.
    External seeing still requires an L4 consequence record.
    """)

    decision_log = dedent(f"""
    # DECISION LOG AND ROUTE CHANGES — Stage1 {VERSION}

    - carried forward frozen mainline = v62 raw/process-only candidate
    - carried forward v95 shell reading
    - carried forward v96 reader structure boundary
    - carried forward v97 hierarchical ledger
    - carried forward v98 minimal probe snapshots
    - added v99 bounded runtime emulator
    - explicitly kept Stage 2 closed
    - explicitly deferred the harder external noise axis again
    - explicitly allowed only internal ledger-facing self-supervision
    """)

    backup_doc = dedent(f"""
    # BACKUP AND REJECTED PATHS — Stage1 {VERSION}

    Rejected as default for v99:
    - direct Stage 2 promotion
    - harder external noise axis right now
    - full neural-system claim
    - target-aware rescue heads
    - external reward driven self-supervision

    Allowed fallback only as future appendix work:
    - narrow runtime-adjustment branches
    - later external consequence audit
    - later harder external axis after current runtime branches are exhausted
    """)

    overview = dedent(f"""
    # GLOBAL OVERVIEW APPENDIX — Stage1 {VERSION}

    Mainline history stays frozen at v62.
    Recent appendix history compresses to:
    - v93: translation sign symmetry + fourth-family nontranslation split
    - v94: project status diagnosis + route correction
    - v95: baseline-shell / rotation-shell case ledgers
    - v96: reader structure contract
    - v97: hierarchical reader ledger + self-supervision boundary
    - v98: minimal probe snapshots
    - v99: bounded runtime emulator

    The reader line is now no longer only conceptual. It has an executable bounded runtime object.
    """)

    governance = dedent(f"""
    # READOUT GOVERNANCE AND ANTI-PATCH ILLUSION — Stage1 {VERSION}

    v99 introduces one extra governance boundary:
    runtime self-supervision may reduce internal inconsistency, but it may not become a hidden patch channel.

    Therefore the following remain forbidden:
    - target labels inside internal losses
    - external evaluator reward inside runtime updates
    - silent threshold retuning after inspecting target windows
    - opaque high-capacity rescue objectives
    """)

    residual_tax = dedent(f"""
    # RESIDUAL TAXONOMY AND RELATION HYPOTHESES — Stage1 {VERSION}

    Runtime emulation confirms two distinct residual regimes:

    ## Baseline-shell
    The dominant residual regime is semantic-core failure.
    Full-branch runtime moves error mass from semantic miss to support exit without generating any cover.

    ## Rotation early-soft
    The dominant residual regime is support continuity failure.
    Full-branch runtime yields one cover window, but only at the strict carried boundary.
    """)

    geometric = dedent(f"""
    # GEOMETRIC CANONICALIZATION AND RESIDUAL RELATION HYPOTHESES — Stage1 {VERSION}

    The runtime emulator remains chart-conditioned.
    It does not claim that chart state equals physical reality.
    Its role is narrower: to show how carried-forward `Phi_k / R_k` boundary facts can be reproduced by explicit bounded state updates.
    """)

    atlas = dedent(f"""
    # RESIDUAL CONDITION ATLAS — Stage1 {VERSION}

    | target object | branch | phi_cover | semantic_error | support_exit | cold reading |
    |---|---:|---:|---:|---:|---|
    | baseline-shell | local_only | {baseline_local['phi_cover_ratio']} | {baseline_local['semantic_error_ratio']} | {baseline_local['support_exit_ratio']} | semantic-miss dominant |
    | baseline-shell | full_branch | {baseline_full['phi_cover_ratio']} | {baseline_full['semantic_error_ratio']} | {baseline_full['support_exit_ratio']} | conversion_without_cover_repair |
    | rotation_z_pos_early_soft | local_only | {rotation_local['phi_cover_ratio']} | {rotation_local['semantic_error_ratio']} | {rotation_local['support_exit_ratio']} | support_exit wall |
    | rotation_z_pos_early_soft | full_branch | {rotation_full['phi_cover_ratio']} | {rotation_full['semantic_error_ratio']} | {rotation_full['support_exit_ratio']} | partial_rescue_at_strict_boundary |
    """)

    output_table = dedent(f"""
    # OUTPUT FILE TABLE — Stage1 {VERSION} (Bilingual)

    | File | 中文名称 |
    |---|---|
    | cell_sphere_core_stage1_restart_full_{VERSION}.zip | 完整项目续航版 zip {VERSION} |
    | cell_sphere_core_stage1_handoff_bundle_{VERSION}.zip | 交接精简包 zip {VERSION} |
    | cell_sphere_core_stage1_reports_only_{VERSION}.zip | 仅报告包 zip {VERSION} |
    | cell_sphere_core_stage1_reanalysis_inputs_{VERSION}.zip | 可复分析输入包 zip {VERSION} |
    | PROJECT_HANDOFF_STAGE1_{VERSION}.md | 项目交接文档 {VERSION} |
    | NEXT_CHAT_BOOTSTRAP_{VERSION}.txt | 续聊引导文本 {VERSION} |
    | PHILOSOPHY_AND_DEFINITIONS_STAGE1_{VERSION}.md | 理念与定义文档 {VERSION} |
    | DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_{VERSION}.md | 路线变更与决策日志 {VERSION} |
    | BACKUP_AND_REJECTED_PATHS_STAGE1_{VERSION}.md | 后备方案与被否决路径 {VERSION} |
    | GLOBAL_OVERVIEW_APPENDIX_STAGE1_{VERSION}.md | Global Overview 附录 {VERSION} |
    | READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_{VERSION}.md | 读出治理与反补丁幻觉文档 {VERSION} |
    | RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_{VERSION}.md | 残差分类与关系假说 {VERSION} |
    | GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_{VERSION}.md | 几何规范化与残差关系假说 {VERSION} |
    | RESIDUAL_CONDITION_ATLAS_STAGE1_{VERSION}.md | 残差条件图谱 {VERSION} |
    | STAGE1_BOUNDED_READER_RUNTIME_EMULATOR_{VERSION.upper()}_REPORT.md | 这轮新报告 {VERSION} |
    | stage1_bounded_reader_runtime_emulator_{VERSION}_analysis.json | 这轮分析 JSON {VERSION} |
    | READER_RUNTIME_EMULATOR_SPEC_STAGE1_{VERSION}.md | 读取器运行时模拟器规范 {VERSION} |
    | READER_RUNTIME_STATE_MACHINES_STAGE1_{VERSION}.md | 读取器运行时状态机文档 {VERSION} |
    | READER_RUNTIME_ACCEPTANCE_AND_FAILURE_GATES_STAGE1_{VERSION}.md | 读取器接受与失败门槛文档 {VERSION} |
    | READER_RUNTIME_SELF_SUPERVISION_BOUNDARY_STAGE1_{VERSION}.md | 读取器自我监督边界文档 {VERSION} |
    | READER_RUNTIME_TRACE_EXAMPLES_STAGE1_{VERSION}.json | 读取器运行轨迹示例 JSON {VERSION} |
    | READER_RUNTIME_EVENT_STREAMS_STAGE1_{VERSION}.json | 读取器事件流示例 JSON {VERSION} |
    | MANIFEST_{VERSION}.json | manifest {VERSION} |
    | analyze_{VERSION}_bounded_reader_runtime_emulator.py | 这轮分析脚本 {VERSION} |
    | build_{VERSION}_all.py | 这轮一键构建脚本 {VERSION} |
    | validate_{VERSION}_outputs.py | 这轮输出校验脚本 {VERSION} |
    | test_{VERSION}_bounded_reader_runtime_emulator.py | 这轮 pytest 测试脚本 {VERSION} |
    """)

    manifest = {
        'version': VERSION,
        'status': analysis['status'],
        'mainline_reference': analysis['lineage']['mainline_reference'],
        'direct_parent': analysis['lineage']['direct_parent'],
        'stage2_status': analysis['lineage']['stage2_status'],
        'authoritative_reading': analysis['authoritative_reading'],
        'new_core_files': [
            f'STAGE1_BOUNDED_READER_RUNTIME_EMULATOR_{VERSION.upper()}_REPORT.md',
            f'stage1_bounded_reader_runtime_emulator_{VERSION}_analysis.json',
            f'READER_RUNTIME_EMULATOR_SPEC_STAGE1_{VERSION}.md',
            f'READER_RUNTIME_STATE_MACHINES_STAGE1_{VERSION}.md',
            f'READER_RUNTIME_ACCEPTANCE_AND_FAILURE_GATES_STAGE1_{VERSION}.md',
            f'READER_RUNTIME_SELF_SUPERVISION_BOUNDARY_STAGE1_{VERSION}.md',
            f'READER_RUNTIME_TRACE_EXAMPLES_STAGE1_{VERSION}.json',
            f'READER_RUNTIME_EVENT_STREAMS_STAGE1_{VERSION}.json',
        ],
        'core_zips': [
            f'cell_sphere_core_stage1_restart_full_{VERSION}.zip',
            f'cell_sphere_core_stage1_handoff_bundle_{VERSION}.zip',
            f'cell_sphere_core_stage1_reports_only_{VERSION}.zip',
            f'cell_sphere_core_stage1_reanalysis_inputs_{VERSION}.zip',
        ],
        'tests': {
            'validate_script': f'validate_{VERSION}_outputs.py',
            'pytest_script': f'test_{VERSION}_bounded_reader_runtime_emulator.py',
            'expected_baseline_conversion_ratio': baseline_delta['conversion_ratio'],
            'expected_rotation_phi_cover_gain': rotation_delta['phi_cover_gain'],
            'expected_rotation_support_exit_reduction': rotation_delta['support_exit_reduction'],
        },
        'default_next_step': analysis['next_default_step'],
    }

    files = {
        ROOT / f'STAGE1_BOUNDED_READER_RUNTIME_EMULATOR_{VERSION.upper()}_REPORT.md': report,
        ROOT / f'READER_RUNTIME_EMULATOR_SPEC_STAGE1_{VERSION}.md': spec_doc,
        ROOT / f'READER_RUNTIME_STATE_MACHINES_STAGE1_{VERSION}.md': state_machines,
        ROOT / f'READER_RUNTIME_ACCEPTANCE_AND_FAILURE_GATES_STAGE1_{VERSION}.md': gates_doc,
        ROOT / f'READER_RUNTIME_SELF_SUPERVISION_BOUNDARY_STAGE1_{VERSION}.md': self_supervision_doc,
        ROOT / f'PROJECT_HANDOFF_STAGE1_{VERSION}.md': handoff,
        ROOT / f'NEXT_CHAT_BOOTSTRAP_{VERSION}.txt': bootstrap,
        ROOT / f'PHILOSOPHY_AND_DEFINITIONS_STAGE1_{VERSION}.md': philosophy,
        ROOT / f'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_{VERSION}.md': decision_log,
        ROOT / f'BACKUP_AND_REJECTED_PATHS_STAGE1_{VERSION}.md': backup_doc,
        ROOT / f'GLOBAL_OVERVIEW_APPENDIX_STAGE1_{VERSION}.md': overview,
        ROOT / f'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_{VERSION}.md': governance,
        ROOT / f'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_{VERSION}.md': residual_tax,
        ROOT / f'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_{VERSION}.md': geometric,
        ROOT / f'RESIDUAL_CONDITION_ATLAS_STAGE1_{VERSION}.md': atlas,
        ROOT / f'OUTPUT_FILE_TABLE_{VERSION}_BILINGUAL.md': output_table,
    }
    for path, content in files.items():
        write_text(path, content)

    write_json(ROOT / f'stage1_bounded_reader_runtime_emulator_{VERSION}_analysis.json', analysis)
    write_json(ROOT / f'READER_RUNTIME_TRACE_EXAMPLES_STAGE1_{VERSION}.json', traces)
    write_json(ROOT / f'READER_RUNTIME_EVENT_STREAMS_STAGE1_{VERSION}.json', events)
    write_json(ROOT / f'MANIFEST_{VERSION}.json', manifest)

    # mirror core outputs into output folder
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for name in [
        f'STAGE1_BOUNDED_READER_RUNTIME_EMULATOR_{VERSION.upper()}_REPORT.md',
        f'stage1_bounded_reader_runtime_emulator_{VERSION}_analysis.json',
        f'READER_RUNTIME_EMULATOR_SPEC_STAGE1_{VERSION}.md',
        f'READER_RUNTIME_STATE_MACHINES_STAGE1_{VERSION}.md',
        f'READER_RUNTIME_ACCEPTANCE_AND_FAILURE_GATES_STAGE1_{VERSION}.md',
        f'READER_RUNTIME_SELF_SUPERVISION_BOUNDARY_STAGE1_{VERSION}.md',
        f'READER_RUNTIME_TRACE_EXAMPLES_STAGE1_{VERSION}.json',
        f'READER_RUNTIME_EVENT_STREAMS_STAGE1_{VERSION}.json',
        f'PROJECT_HANDOFF_STAGE1_{VERSION}.md',
        f'OUTPUT_FILE_TABLE_{VERSION}_BILINGUAL.md',
        f'MANIFEST_{VERSION}.json',
    ]:
        src = ROOT / name
        dst = OUTPUT_DIR / name
        dst.write_bytes(src.read_bytes())

    # versioned docs and latest aliases
    versioned = {
        f'PROJECT_HANDOFF_STAGE1_{VERSION}.md': handoff,
        f'NEXT_CHAT_BOOTSTRAP_{VERSION}.txt': bootstrap,
        f'PHILOSOPHY_AND_DEFINITIONS_STAGE1_{VERSION}.md': philosophy,
        f'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_{VERSION}.md': decision_log,
        f'BACKUP_AND_REJECTED_PATHS_STAGE1_{VERSION}.md': backup_doc,
        f'GLOBAL_OVERVIEW_APPENDIX_STAGE1_{VERSION}.md': overview,
        f'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_{VERSION}.md': governance,
        f'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_{VERSION}.md': residual_tax,
        f'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_{VERSION}.md': geometric,
        f'RESIDUAL_CONDITION_ATLAS_STAGE1_{VERSION}.md': atlas,
        f'OUTPUT_FILE_TABLE_{VERSION}_BILINGUAL.md': output_table,
    }
    for name, content in versioned.items():
        write_text(DOCS_DIR / name, content)

    aliases = {
        'PROJECT_HANDOFF_STAGE1.md': handoff,
        'NEXT_CHAT_BOOTSTRAP.txt': bootstrap,
        'PHILOSOPHY_AND_DEFINITIONS_STAGE1.md': philosophy,
        'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1.md': decision_log,
        'BACKUP_AND_REJECTED_PATHS_STAGE1.md': backup_doc,
        'GLOBAL_OVERVIEW_APPENDIX.md': overview,
        'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1.md': governance,
        'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1.md': residual_tax,
        'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1.md': geometric,
        'RESIDUAL_CONDITION_ATLAS_STAGE1.md': atlas,
    }
    for name, content in aliases.items():
        write_text(DOCS_DIR / name, content)

    print('[OK] built v99 docs and analysis')


if __name__ == '__main__':
    main()
