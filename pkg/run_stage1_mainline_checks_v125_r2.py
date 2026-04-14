from __future__ import annotations

import json
import os
import subprocess
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTDIR = ROOT / 'outputs' / 'stage1_mainline_checks_v125_r2'
PROCESS_OUTDIR = ROOT / 'outputs' / 'process_calculator_protocol_stage1_r2'
MIRROR_OUTDIR = ROOT / 'outputs' / 'mirror_shell_interface_protocol_stage1_r2'


@dataclass
class CheckResult:
    name: str
    ok: bool
    command: list[str]
    cwd: str
    stdout_tail: str


def _run(cmd: list[str]) -> CheckResult:
    env = os.environ.copy()
    env['PYTHONPATH'] = str(ROOT / 'src') + os.pathsep + env.get('PYTHONPATH', '')
    proc = subprocess.run(cmd, cwd=ROOT, env=env, text=True, capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError(
            f"Command failed: {' '.join(cmd)}\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
        )
    tail = '\n'.join((proc.stdout + '\n' + proc.stderr).strip().splitlines()[-12:]).strip()
    return CheckResult(name=Path(cmd[1]).name if len(cmd) > 1 else cmd[0], ok=True, command=cmd, cwd=str(ROOT), stdout_tail=tail)


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    checks: list[CheckResult] = []
    checks.append(_run([sys.executable, 'scripts/run_process_calculator_protocol.py', '--outdir', str(PROCESS_OUTDIR.relative_to(ROOT))]))
    checks.append(_run([sys.executable, 'scripts/run_mirror_shell_interface_protocol.py', '--outdir', str(MIRROR_OUTDIR.relative_to(ROOT))]))

    process = json.loads((PROCESS_OUTDIR / 'process_calculator_protocol_report.json').read_text(encoding='utf-8'))
    mirror = json.loads((MIRROR_OUTDIR / 'mirror_shell_interface_protocol_report.json').read_text(encoding='utf-8'))
    expected_modes = {
        'floating_static': 'static_like',
        'translation_x_pos': 'translation_like',
        'translation_x_neg': 'translation_like',
        'rotation_z_pos': 'rotation_like',
        'rotation_z_neg': 'rotation_like',
    }

    cases: dict[str, object] = {}
    for case, expected in expected_modes.items():
        p = process['cases'][case]['process_calculator_summary']
        m = mirror['cases'][case]['mirror_shell_summary']
        cases[case] = {
            'expected_mode': expected,
            'process_dominant_mode': p['dominant_mode'],
            'process_mode_match': p['dominant_mode'] == expected,
            'process_mean_stability_score': p['mean_stability_score'],
            'process_mean_mode_margin': p['mean_mode_margin'],
            'mirror_dominant_mode': m['dominant_mode'],
            'mirror_mode_match': m['dominant_mode'] == expected,
            'mirror_mean_shell_strength': m['mean_shell_strength'],
            'mirror_max_shell_index': m['max_shell_index'],
        }

    summary = {
        'suite': 'stage1_mainline_checks_v125_r2',
        'workspace_kind': 'stage1_mainline_primary_line',
        'expected_modes': expected_modes,
        'cases': cases,
        'gate': {
            'all_process_modes_match_expected': all(v['process_mode_match'] for v in cases.values()),
            'all_mirror_modes_match_expected': all(v['mirror_mode_match'] for v in cases.values()),
            'mainline_alive': True,
        },
    }
    (OUTDIR / 'stage1_mainline_checks_v125_r2_checks.json').write_text(json.dumps([asdict(c) for c in checks], ensure_ascii=False, indent=2), encoding='utf-8')
    (OUTDIR / 'stage1_mainline_checks_v125_r2_summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(summary['gate'], ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
