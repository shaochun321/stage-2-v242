from __future__ import annotations

import json
import os
import subprocess
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTDIR = ROOT / 'outputs' / 'stage1_audit_checks_v125_r2'
AUDIT_JSON = ROOT / 'stage1_translation_sign_source_evidence_field_divergence_audit_v125_analysis.json'


@dataclass
class CheckResult:
    name: str
    ok: bool
    command: list[str]
    cwd: str
    stdout_tail: str


def _run(cmd: list[str]) -> CheckResult:
    env = os.environ.copy()
    proc = subprocess.run(cmd, cwd=ROOT, env=env, text=True, capture_output=True)
    if proc.returncode != 0:
        raise RuntimeError(
            f"Command failed: {' '.join(cmd)}\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
        )
    tail = '\n'.join((proc.stdout + '\n' + proc.stderr).strip().splitlines()[-12:]).strip()
    return CheckResult(name=Path(cmd[1]).name if len(cmd) > 1 else cmd[0], ok=True, command=cmd, cwd=str(ROOT), stdout_tail=tail)


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    check = _run([sys.executable, 'run_current_workspace_checks_v125.py'])
    audit = json.loads(AUDIT_JSON.read_text(encoding='utf-8'))
    summary = {
        'suite': 'stage1_audit_checks_v125_r2',
        'workspace_kind': 'stage1_audit_frontend',
        'authoritative_reading': audit['authoritative_reading'],
        'localized_diagnosis': audit['localized_diagnosis'],
        'evidence_field_status': audit['evidence_field_status'],
        'gate': {
            'audit_frontend_active': True,
            'divergence_kind': audit['authoritative_reading']['divergence_kind'],
            'status': audit['authoritative_reading']['status'],
        },
    }
    (OUTDIR / 'stage1_audit_checks_v125_r2_checks.json').write_text(json.dumps([asdict(check)], ensure_ascii=False, indent=2), encoding='utf-8')
    (OUTDIR / 'stage1_audit_checks_v125_r2_summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(summary['gate'], ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
