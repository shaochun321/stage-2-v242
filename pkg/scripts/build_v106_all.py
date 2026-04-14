from __future__ import annotations

from pathlib import Path
import json
import shutil
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'src'
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from reader_baseline_support_exit_shrink_v106 import build_analysis
from analyze_v106_baseline_support_exit_shrink_micro_branch import main as write_core_outputs

VERSION = 'v106'


def write_text(path: Path, text: str) -> None:
    path.write_text(text, encoding='utf-8')


def ensure_core_docs() -> None:
    data = build_analysis()
    center = data['support_exit_shrink_centerline']
    write_text(ROOT / f'PROJECT_HANDOFF_STAGE1_{VERSION}.md', f'''# PROJECT HANDOFF STAGE1 {VERSION}\n\nCurrent scope remains baseline-only.\n\nWhat {VERSION} did:\n- froze the v105 accepted competition band as reference;\n- ran a support-exit shrink micro-branch at the accepted centerline;\n- confirmed that the band did not widen, but the center became denser.\n\nKey result:\n- center phi-cover: {center['after']['phi_cover_ratio']}\n- center semantic error: {center['after']['semantic_error_ratio']}\n- center support-exit: {center['after']['support_exit_ratio']}\n- center stable windows: {center['after']['stable_cover_windows']}\n\nAuthoritative next step:\nRun v107 baseline-only accepted-band widening audit.\n''')
    write_text(ROOT / f'NEXT_CHAT_BOOTSTRAP_{VERSION}.txt', 'Continue from v106. Keep Stage 2 closed. Treat v106 as centerline densification without band widening, and test whether the accepted band can widen without bringing semantic miss back.\n')
    write_text(ROOT / f'PHILOSOPHY_AND_DEFINITIONS_STAGE1_{VERSION}.md', '# Philosophy and Definitions v106\n\nv106 keeps the same governing boundary: semantic correctness must remain primary; support-exit may be studied only after semantic miss is held at zero inside the accepted band.\n')
    write_text(ROOT / f'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_{VERSION}.md', '# Decision Log and Route Changes v106\n\n- Accepted band from v105 retained as frozen comparator.\n- v106 studies centerline densification only.\n- No band widening claim is allowed in this version.\n')
    write_text(ROOT / f'BACKUP_AND_REJECTED_PATHS_STAGE1_{VERSION}.md', '# Backup and Rejected Paths v106\n\nRejected for v106:\n- expanding to new objects;\n- reopening rotation;\n- claiming global baseline repair.\nChosen path:\n- baseline-only support-exit shrink micro-branch.\n')
    write_text(ROOT / f'GLOBAL_OVERVIEW_APPENDIX_STAGE1_{VERSION}.md', '# Global Overview Appendix v106\n\nv106 adds one narrow result: the accepted baseline hard-wall branch can be made denser at its center, but the accepted band does not widen.\n')
    write_text(ROOT / f'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_{VERSION}.md', '# Readout Governance and Anti-Patch Illusion v106\n\nA local improvement in support-exit is not evidence of global repair. v106 records only centerline densification.\n')
    write_text(ROOT / f'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_{VERSION}.md', '# Residual Taxonomy and Relation Hypotheses v106\n\nResidual reading in v106: hard-wall semantic miss is not the active bottleneck at the accepted centerline; support-exit is.\n')
    write_text(ROOT / f'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_{VERSION}.md', '# Geometric Canonicalization and Residual Relation Hypotheses v106\n\nv106 suggests the geometry of the accepted band is still narrow, but its center can be thickened without reintroducing semantic miss.\n')
    write_text(ROOT / f'RESIDUAL_CONDITION_ATLAS_STAGE1_{VERSION}.md', '# Residual Condition Atlas v106\n\nAccepted centerline: semantic_miss=0, support_exit reduced.\nBand edge: semantic_miss=0, support_exit unchanged.\nBeyond band: semantic_miss returns.\n')
    files = [
        ('完整项目续航版 zip v106', 'cell_sphere_core_stage1_restart_full_v106.zip'),
        ('交接精简包 zip v106', 'cell_sphere_core_stage1_handoff_bundle_v106.zip'),
        ('仅报告包 zip v106', 'cell_sphere_core_stage1_reports_only_v106.zip'),
        ('可复分析输入包 zip v106', 'cell_sphere_core_stage1_reanalysis_inputs_v106.zip'),
        ('项目交接文档 v106', f'PROJECT_HANDOFF_STAGE1_{VERSION}.md'),
        ('续聊引导文本 v106', f'NEXT_CHAT_BOOTSTRAP_{VERSION}.txt'),
        ('理念与定义文档 v106', f'PHILOSOPHY_AND_DEFINITIONS_STAGE1_{VERSION}.md'),
        ('路线变更与决策日志 v106', f'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_{VERSION}.md'),
        ('后备方案与被否决路径 v106', f'BACKUP_AND_REJECTED_PATHS_STAGE1_{VERSION}.md'),
        ('Global Overview 附录 v106', f'GLOBAL_OVERVIEW_APPENDIX_STAGE1_{VERSION}.md'),
        ('读出治理 / 反补丁幻觉文档 v106', f'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_{VERSION}.md'),
        ('残差分类与关系假说 v106', f'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_{VERSION}.md'),
        ('几何规范化与残差关系假说 v106', f'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_{VERSION}.md'),
        ('残差条件图谱 v106', f'RESIDUAL_CONDITION_ATLAS_STAGE1_{VERSION}.md'),
        ('manifest v106', f'MANIFEST_{VERSION}.json'),
        ('这轮新报告 v106', 'STAGE1_BASELINE_SUPPORT_EXIT_SHRINK_MICRO_BRANCH_V106_REPORT.md'),
        ('这轮分析 JSON v106', 'stage1_baseline_support_exit_shrink_micro_branch_v106_analysis.json'),
        ('support-exit 收缩说明 v106', 'BASELINE_SUPPORT_EXIT_SHRINK_EXPLANATION_STAGE1_v106.md'),
        ('support-exit 分支轨迹 JSON v106', 'BASELINE_SUPPORT_EXIT_SHRINK_BRANCH_TRACE_STAGE1_v106.json'),
        ('这轮分析脚本 v106', 'analyze_v106_baseline_support_exit_shrink_micro_branch.py'),
        ('这轮一键构建脚本 v106', 'build_v106_all.py'),
        ('这轮输出校验脚本 v106', 'validate_v106_outputs.py'),
        ('这轮 pytest 测试脚本 v106', 'test_v106_baseline_support_exit_shrink_micro_branch.py'),
        ('运行时模块 v106', 'reader_baseline_support_exit_shrink_v106.py'),
    ]
    lines = ['# OUTPUT FILE TABLE V106 BILINGUAL', '', '| 中文名称 | File |', '|---|---|']
    for zh, fn in files:
        lines.append(f'| {zh} | {fn} |')
    write_text(ROOT / f'OUTPUT_FILE_TABLE_{VERSION}_BILINGUAL.md', '\n'.join(lines) + '\n')
    manifest = {
        'version': VERSION,
        'primary_report': 'STAGE1_BASELINE_SUPPORT_EXIT_SHRINK_MICRO_BRANCH_V106_REPORT.md',
        'primary_analysis_json': 'stage1_baseline_support_exit_shrink_micro_branch_v106_analysis.json',
        'stage2_open': False,
        'scope': 'baseline-only',
        'claim': 'centerline densification without band widening',
        'files': [fn for _, fn in files if not fn.endswith('.zip')],
    }
    write_text(ROOT / f'MANIFEST_{VERSION}.json', json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    write_text(ROOT / 'REANALYSIS_INPUTS_v106_README.md', '# Reanalysis Inputs v106\n\nThis package contains the v106 analysis json, branch trace, scripts, and v105 predecessor json needed to reproduce the v106 reading.\n')


def copy_top_level_artifacts() -> None:
    copies = {
        ROOT / 'tests' / 'test_v106_baseline_support_exit_shrink_micro_branch.py': ROOT / 'test_v106_baseline_support_exit_shrink_micro_branch.py',
        ROOT / 'src' / 'reader_baseline_support_exit_shrink_v106.py': ROOT / 'reader_baseline_support_exit_shrink_v106.py',
    }
    for src, dst in copies.items():
        shutil.copy2(src, dst)


def sync_docs_dirs() -> None:
    docs = ROOT / 'docs'
    outputs = ROOT / 'outputs'
    scripts = ROOT / 'scripts'
    src = ROOT / 'src'
    tests = ROOT / 'tests'
    for d in (docs, outputs, scripts, src, tests):
        d.mkdir(exist_ok=True)
    doc_files = [
        f'PROJECT_HANDOFF_STAGE1_{VERSION}.md',
        f'NEXT_CHAT_BOOTSTRAP_{VERSION}.txt',
        f'PHILOSOPHY_AND_DEFINITIONS_STAGE1_{VERSION}.md',
        f'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_{VERSION}.md',
        f'BACKUP_AND_REJECTED_PATHS_STAGE1_{VERSION}.md',
        f'GLOBAL_OVERVIEW_APPENDIX_STAGE1_{VERSION}.md',
        f'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_{VERSION}.md',
        f'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_{VERSION}.md',
        f'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_{VERSION}.md',
        f'RESIDUAL_CONDITION_ATLAS_STAGE1_{VERSION}.md',
        f'OUTPUT_FILE_TABLE_{VERSION}_BILINGUAL.md',
        f'MANIFEST_{VERSION}.json',
        'BASELINE_SUPPORT_EXIT_SHRINK_EXPLANATION_STAGE1_v106.md',
    ]
    output_files = [
        'STAGE1_BASELINE_SUPPORT_EXIT_SHRINK_MICRO_BRANCH_V106_REPORT.md',
        'stage1_baseline_support_exit_shrink_micro_branch_v106_analysis.json',
        'BASELINE_SUPPORT_EXIT_SHRINK_BRANCH_TRACE_STAGE1_v106.json',
    ]
    for name in doc_files:
        shutil.copy2(ROOT / name, docs / name)
    for name in output_files:
        shutil.copy2(ROOT / name, outputs / name)
    for name in [
        'analyze_v106_baseline_support_exit_shrink_micro_branch.py',
        'build_v106_all.py',
        'validate_v106_outputs.py',
    ]:
        shutil.copy2(ROOT / name, scripts / name)
    # root and src/tests paths are already canonical in the restart_full workspace
    # so only copy when the destination differs.
    src_dst = src / 'reader_baseline_support_exit_shrink_v106.py'
    test_dst = tests / 'test_v106_baseline_support_exit_shrink_micro_branch.py'
    if (ROOT / 'src' / 'reader_baseline_support_exit_shrink_v106.py').resolve() != src_dst.resolve():
        shutil.copy2(ROOT / 'src' / 'reader_baseline_support_exit_shrink_v106.py', src_dst)
    if (ROOT / 'tests' / 'test_v106_baseline_support_exit_shrink_micro_branch.py').resolve() != test_dst.resolve():
        shutil.copy2(ROOT / 'tests' / 'test_v106_baseline_support_exit_shrink_micro_branch.py', test_dst)


def zip_dir(zip_path: Path, root_dir: Path, include: list[Path] | None = None) -> None:
    with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
        if include is None:
            for path in sorted(root_dir.rglob('*')):
                if path == zip_path or path.suffix == '.zip':
                    continue
                zf.write(path, path.relative_to(root_dir))
        else:
            seen = set()
            for path in include:
                if path.is_dir():
                    for sub in sorted(path.rglob('*')):
                        if sub.suffix == '.zip':
                            continue
                        rel = sub.relative_to(root_dir)
                        if rel not in seen:
                            zf.write(sub, rel)
                            seen.add(rel)
                elif path.exists():
                    if path.suffix == '.zip':
                        continue
                    rel = path.relative_to(root_dir)
                    if rel not in seen:
                        zf.write(path, rel)
                        seen.add(rel)


def make_zips() -> None:
    zip_dir(ROOT / f'cell_sphere_core_stage1_restart_full_{VERSION}.zip', ROOT)
    handoff_include = [
        ROOT / f'PROJECT_HANDOFF_STAGE1_{VERSION}.md',
        ROOT / f'NEXT_CHAT_BOOTSTRAP_{VERSION}.txt',
        ROOT / f'PHILOSOPHY_AND_DEFINITIONS_STAGE1_{VERSION}.md',
        ROOT / f'DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_{VERSION}.md',
        ROOT / f'BACKUP_AND_REJECTED_PATHS_STAGE1_{VERSION}.md',
        ROOT / f'GLOBAL_OVERVIEW_APPENDIX_STAGE1_{VERSION}.md',
        ROOT / f'READOUT_GOVERNANCE_AND_ANTI_PATCH_ILLUSION_STAGE1_{VERSION}.md',
        ROOT / f'RESIDUAL_TAXONOMY_AND_RELATION_HYPOTHESES_STAGE1_{VERSION}.md',
        ROOT / f'GEOMETRIC_CANONICALIZATION_AND_RESIDUAL_RELATION_HYPOTHESES_STAGE1_{VERSION}.md',
        ROOT / f'RESIDUAL_CONDITION_ATLAS_STAGE1_{VERSION}.md',
        ROOT / f'OUTPUT_FILE_TABLE_{VERSION}_BILINGUAL.md',
        ROOT / f'MANIFEST_{VERSION}.json',
        ROOT / 'STAGE1_BASELINE_SUPPORT_EXIT_SHRINK_MICRO_BRANCH_V106_REPORT.md',
        ROOT / 'stage1_baseline_support_exit_shrink_micro_branch_v106_analysis.json',
        ROOT / 'BASELINE_SUPPORT_EXIT_SHRINK_EXPLANATION_STAGE1_v106.md',
        ROOT / 'BASELINE_SUPPORT_EXIT_SHRINK_BRANCH_TRACE_STAGE1_v106.json',
        ROOT / 'analyze_v106_baseline_support_exit_shrink_micro_branch.py',
        ROOT / 'build_v106_all.py',
        ROOT / 'validate_v106_outputs.py',
        ROOT / 'test_v106_baseline_support_exit_shrink_micro_branch.py',
        ROOT / 'reader_baseline_support_exit_shrink_v106.py',
    ]
    zip_dir(ROOT / f'cell_sphere_core_stage1_handoff_bundle_{VERSION}.zip', ROOT, handoff_include)
    reports_include = [p for p in handoff_include if p.suffix in {'.md', '.json', '.txt'}]
    zip_dir(ROOT / f'cell_sphere_core_stage1_reports_only_{VERSION}.zip', ROOT, reports_include)
    reanalysis_include = [
        ROOT / 'stage1_baseline_support_exit_shrink_micro_branch_v106_analysis.json',
        ROOT / 'BASELINE_SUPPORT_EXIT_SHRINK_BRANCH_TRACE_STAGE1_v106.json',
        ROOT / 'REANALYSIS_INPUTS_v106_README.md',
        ROOT / 'analyze_v106_baseline_support_exit_shrink_micro_branch.py',
        ROOT / 'reader_baseline_support_exit_shrink_v106.py',
        ROOT / 'stage1_baseline_competition_variants_stress_audit_v105_analysis.json',
    ]
    zip_dir(ROOT / f'cell_sphere_core_stage1_reanalysis_inputs_{VERSION}.zip', ROOT, reanalysis_include)


def main() -> None:
    write_core_outputs()
    ensure_core_docs()
    copy_top_level_artifacts()
    sync_docs_dirs()
    make_zips()
    print('[OK] built v106 artifacts and zip bundles')


if __name__ == '__main__':
    main()
