from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import TYPE_CHECKING, Any, Dict

from .registries import load_historical_backtest_registry

if TYPE_CHECKING:
    from .simulator import Stage2BranchSimulator


def evaluate_historical_case(case_spec: Dict[str, Any], result: Dict[str, Any]) -> Dict[str, Any]:
    expected_label = case_spec['expected_semantic_label']
    actual_label = result['semantic_projection']['semantic_label']
    semantic_match = actual_label == expected_label

    expected_whole = bool(case_spec['expected_whole_trajectory_required'])
    actual_whole = bool(result['semantic_standard_candidate']['trajectory_capacity']['whole_trajectory_required'])
    whole_match = actual_whole == expected_whole

    expected_release = case_spec['expected_release_mode']
    actual_release = result['stage2_scaling_gate']['release_mode']
    release_match = actual_release == expected_release

    expected_issue = case_spec['primary_issue_board']
    actual_issue = result['trajectory_standard_binding'].get('issue_board_label', 'none') if result['trajectory_standard_binding'].get('issue_board_required') else 'none'
    issue_match = actual_issue == expected_issue

    blockers = list(result['trajectory_release_binding'].get('release_blockers', []))
    required_axes = list(result['trajectory_backfill_binding'].get('required_axes', []))
    unresolved = not (semantic_match and whole_match and release_match and issue_match)
    if required_axes:
        blockers = blockers + [f'required_backfill::{axis}' for axis in required_axes]
    status = 'resolved' if not unresolved else 'active_backtest_target'

    return {
        'case_id': case_spec['case_id'],
        'stimulus_name': case_spec['stimulus_name'],
        'status': status,
        'semantic_match': semantic_match,
        'whole_trajectory_match': whole_match,
        'release_match': release_match,
        'issue_board_match': issue_match,
        'expected': {
            'semantic_label': expected_label,
            'whole_trajectory_required': expected_whole,
            'release_mode': expected_release,
            'issue_board': expected_issue,
        },
        'actual': {
            'semantic_label': actual_label,
            'whole_trajectory_required': actual_whole,
            'release_mode': actual_release,
            'issue_board': actual_issue,
            'trajectory_binding_score': result['trajectory_standard_binding'].get('trajectory_binding_score'),
            'binding_score': result['trajectory_backfill_binding'].get('binding_score'),
            'progress_ratio': result['trajectory_release_binding'].get('progress_ratio'),
            'eligible_release_ceiling': result['trajectory_release_binding'].get('eligible_release_ceiling'),
        },
        'required_axes': required_axes,
        'open_blockers': blockers,
        'simple_summary': _plain_summary(case_spec, result, semantic_match, whole_match),
    }


def _plain_summary(case_spec: Dict[str, Any], result: Dict[str, Any], semantic_match: bool, whole_match: bool) -> str:
    name = case_spec['stimulus_name']
    if semantic_match and whole_match:
        return f'{name} 当前与历史预期一致。'
    if not semantic_match and whole_match:
        return f'{name} 的语义结果和历史预期不一致，但整轨需求判断保持一致。'
    if semantic_match and not whole_match:
        return f'{name} 的标签看似对齐，但整轨/瞬时要求已经发生漂移。'
    return f'{name} 的标签和整轨要求都没有回到历史预期，需要继续回测和补链路。'


def build_historical_backtest(simulator: 'Stage2BranchSimulator | None' = None, steps: int = 4) -> Dict[str, Any]:
    from .simulator import Stage2BranchSimulator, sample_stimuli
    registry = load_historical_backtest_registry()
    sim = simulator or Stage2BranchSimulator()
    stimuli = sample_stimuli()
    cases: Dict[str, Any] = {}
    active_targets = 0
    resolved = 0
    for case_spec in registry['historical_cases']:
        stimulus = stimuli[case_spec['stimulus_name']]
        result = sim.run(stimulus, steps=steps, stimulus_name=case_spec['stimulus_name'])
        item = evaluate_historical_case(case_spec, result)
        cases[case_spec['case_id']] = item
        if item['status'] == 'resolved':
            resolved += 1
        else:
            active_targets += 1
    return {
        'version': 'v224',
        'suite_contract': registry['suite_contract'],
        'cases': cases,
        'summary': {
            'historical_case_count': len(cases),
            'resolved_count': resolved,
            'active_backtest_target_count': active_targets,
            'coverage_score': round(resolved / max(1, len(cases)), 6),
            'plain_summary': '把已知 hard case 拉成历史回测台，避免新增结构后丢掉旧问题。',
        },
    }


def record_historical_backtest(db_path: str | Path, payload: Dict[str, Any]) -> Path:
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    try:
        conn.executescript(
            '''
            CREATE TABLE IF NOT EXISTS historical_backtest_runs (
                case_id TEXT PRIMARY KEY,
                stimulus_name TEXT,
                status TEXT,
                semantic_match INTEGER,
                whole_trajectory_match INTEGER,
                release_match INTEGER,
                issue_board_match INTEGER,
                payload_json TEXT
            );
            '''
        )
        for case in payload['cases'].values():
            conn.execute(
                'INSERT OR REPLACE INTO historical_backtest_runs(case_id, stimulus_name, status, semantic_match, whole_trajectory_match, release_match, issue_board_match, payload_json) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
                (
                    case['case_id'],
                    case['stimulus_name'],
                    case['status'],
                    1 if case['semantic_match'] else 0,
                    1 if case['whole_trajectory_match'] else 0,
                    1 if case['release_match'] else 0,
                    1 if case['issue_board_match'] else 0,
                    json.dumps(case, ensure_ascii=False),
                ),
            )
        conn.commit()
    finally:
        conn.close()
    return path
