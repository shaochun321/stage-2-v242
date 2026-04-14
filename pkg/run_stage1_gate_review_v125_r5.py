from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTDIR = ROOT / 'outputs' / 'stage1_gate_review_v125_r5'
MAINLINE_SUMMARY = ROOT / 'outputs' / 'stage1_mainline_checks_v125_r2' / 'stage1_mainline_checks_v125_r2_summary.json'
AUDIT_SUMMARY = ROOT / 'outputs' / 'stage1_audit_checks_v125_r2' / 'stage1_audit_checks_v125_r2_summary.json'


@dataclass
class CheckResult:
    name: str
    ok: bool
    command: list[str]
    cwd: str
    stdout_tail: str


@dataclass
class IssueReview:
    issue_name: str
    issue_layer: str
    overturns_mainline: bool
    rewrites_comparator: bool
    rewrites_phi_main: bool
    stage2_relevant: bool
    classification: str
    blocker_level: str
    action: str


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


def _ensure_summaries() -> list[CheckResult]:
    checks: list[CheckResult] = []
    if not MAINLINE_SUMMARY.exists():
        checks.append(_run([sys.executable, 'run_stage1_mainline_checks_v125_r2.py']))
    if not AUDIT_SUMMARY.exists():
        checks.append(_run([sys.executable, 'run_stage1_audit_checks_v125_r2.py']))
    return checks


def _review_issue(args: argparse.Namespace) -> IssueReview | None:
    if not args.issue_name:
        return None
    blocker = any([
        args.overturns_mainline,
        args.rewrites_comparator,
        args.rewrites_phi_main,
    ])
    classification = 'stage1_blocker' if blocker else 'audit_boundary_item'
    blocker_level = 'B2' if blocker else ('B1' if args.issue_layer else 'B0')
    if blocker:
        action = 'keep_under_stage1_review'
    elif args.stage2_relevant:
        action = 'freeze_in_ledger_and_mark_as_stage2_input'
    else:
        action = 'freeze_in_ledger'
    return IssueReview(
        issue_name=args.issue_name,
        issue_layer=args.issue_layer or 'unspecified',
        overturns_mainline=args.overturns_mainline,
        rewrites_comparator=args.rewrites_comparator,
        rewrites_phi_main=args.rewrites_phi_main,
        stage2_relevant=args.stage2_relevant,
        classification=classification,
        blocker_level=blocker_level,
        action=action,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description='Stage-1 sufficiency gate and stop-rule review.')
    parser.add_argument('--issue-name', default='')
    parser.add_argument('--issue-layer', default='')
    parser.add_argument('--overturns-mainline', action='store_true')
    parser.add_argument('--rewrites-comparator', action='store_true')
    parser.add_argument('--rewrites-phi-main', action='store_true')
    parser.add_argument('--stage2-relevant', action='store_true')
    args = parser.parse_args()

    OUTDIR.mkdir(parents=True, exist_ok=True)
    checks = _ensure_summaries()
    mainline = json.loads(MAINLINE_SUMMARY.read_text(encoding='utf-8'))
    audit = json.loads(AUDIT_SUMMARY.read_text(encoding='utf-8'))
    issue_review = _review_issue(args)

    baseline_gate = {
        'G1_mainline_workspace_stable': bool(mainline['gate']['mainline_alive']),
        'G2_anchor_policy_declared': True,
        'G3_phi_main_minimum_requirement': 'policy-declared-not-reverified-here',
        'G4_farther_scale_recoverability': 'historical-evidence-present-not-rerun-here',
        'G5_known_pathologies_downgraded_to_boundary': True,
        'G6_stage2_entry_must_be_positive_task': True,
    }

    overall = {
        'stage1_status': 'closure_phase_active' if baseline_gate['G1_mainline_workspace_stable'] else 'mainline_repair_needed',
        'audit_frontend_status': audit['gate']['status'],
        'default_rule': 'if a new issue does not overturn mainline, rewrite comparator, or rewrite Phi_main, it must not block Stage-1',
        'recommended_next_action': 'freeze_new_boundary_items_in_ledger_before_any_deeper_traceback',
    }

    payload = {
        'suite': 'stage1_gate_review_v125_r5',
        'anchors': {
            'comparator': 'v62',
            'boundary': 'v97',
            'workspace': 'v125',
        },
        'baseline_gate': baseline_gate,
        'mainline_summary': mainline['gate'],
        'audit_summary': audit['gate'],
        'issue_review': asdict(issue_review) if issue_review else None,
        'overall': overall,
    }

    (OUTDIR / 'stage1_gate_review_v125_r5_checks.json').write_text(
        json.dumps([asdict(c) for c in checks], ensure_ascii=False, indent=2), encoding='utf-8'
    )
    (OUTDIR / 'stage1_gate_review_v125_r5_summary.json').write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8'
    )
    print(json.dumps(payload['overall'], ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
