from __future__ import annotations
import shutil, subprocess, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
for d in [BASE/'docs', BASE/'outputs', BASE/'scripts', BASE/'src', BASE/'tests', BASE/'ws']:
    d.mkdir(exist_ok=True)

py = sys.executable
subprocess.run([py, str(BASE/'analyze_v116_baseline_quarter_step_local_basin_probing_audit.py')], cwd=BASE, check=True)
subprocess.run([py, str(BASE/'analyze_v117_baseline_local_basin_breakpoint_localization_audit.py')], cwd=BASE, check=True)
subprocess.run([py, str(BASE/'analyze_v118_baseline_breakpoint_stability_under_subgrid_perturbation_audit.py')], cwd=BASE, check=True)

copies = {
    'docs': [
        'STAGE1_BASELINE_BREAKPOINT_STABILITY_UNDER_SUBGRID_PERTURBATION_AUDIT_V118_REPORT.md',
        'WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v118.md',
        'HISTORY_OPERATIONS_AND_BRANCH_NAVIGATION_STAGE1_v118.md',
        'BASELINE_BREAKPOINT_STABILITY_UNDER_SUBGRID_PERTURBATION_EXPLANATION_STAGE1_v118.md',
        'BASELINE_BREAKPOINT_STABILITY_UNDER_SUBGRID_PERTURBATION_MATHEMATICAL_NOTE_STAGE1_v118.md',
    ],
    'outputs': [
        'stage1_baseline_quarter_step_local_basin_probing_audit_v116_analysis.json',
        'stage1_baseline_local_basin_breakpoint_localization_audit_v117_analysis.json',
        'stage1_baseline_breakpoint_stability_under_subgrid_perturbation_audit_v118_analysis.json',
        'BASELINE_BREAKPOINT_STABILITY_UNDER_SUBGRID_PERTURBATION_TRACE_STAGE1_v118.json',
    ],
    'scripts': [
        'analyze_v116_baseline_quarter_step_local_basin_probing_audit.py',
        'analyze_v117_baseline_local_basin_breakpoint_localization_audit.py',
        'analyze_v118_baseline_breakpoint_stability_under_subgrid_perturbation_audit.py',
        'validate_v116_outputs.py',
        'validate_v117_outputs.py',
        'validate_v118_outputs.py',
        'run_current_workspace_checks_v118.py',
        'build_v118_all.py',
    ],
    'src': [
        'reader_baseline_quarter_step_local_basin_probing_v116.py',
        'reader_baseline_local_basin_breakpoint_localization_v117.py',
        'reader_baseline_breakpoint_stability_under_subgrid_perturbation_v118.py',
    ],
    'tests': [
        'test_v116_baseline_quarter_step_local_basin_probing_audit.py',
        'test_v117_baseline_local_basin_breakpoint_localization_audit.py',
        'test_v118_baseline_breakpoint_stability_under_subgrid_perturbation_audit.py',
    ],
    'ws': [
        'STAGE1_BASELINE_BREAKPOINT_STABILITY_UNDER_SUBGRID_PERTURBATION_AUDIT_V118_REPORT.md',
        'stage1_baseline_breakpoint_stability_under_subgrid_perturbation_audit_v118_analysis.json',
        'PROJECT_HANDOFF_STAGE1_v118.md',
        'NEXT_CHAT_BOOTSTRAP_v118.txt',
        'WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v118.md',
        'HISTORY_OPERATIONS_AND_BRANCH_NAVIGATION_STAGE1_v118.md',
        'OUTPUT_FILE_TABLE_v118_BILINGUAL.md',
        'MANIFEST_v118.json',
        'analyze_v118_baseline_breakpoint_stability_under_subgrid_perturbation_audit.py',
        'build_v118_all.py',
        'validate_v118_outputs.py',
        'run_current_workspace_checks_v118.py',
        'reader_baseline_breakpoint_stability_under_subgrid_perturbation_v118.py',
        'test_v118_baseline_breakpoint_stability_under_subgrid_perturbation_audit.py',
    ]
}
for bucket, names in copies.items():
    target = BASE / bucket
    for name in names:
        src = BASE / name
        dst = target / name
        if src.resolve() != dst.resolve():
            shutil.copy2(src, dst)
print('build_v118_all: OK')
