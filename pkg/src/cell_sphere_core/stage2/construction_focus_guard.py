from __future__ import annotations
from typing import Any, Dict, List
from .registries import load_focus_registry

def build_construction_focus_guard(info_chain: Dict[str, Any], backfill: Dict[str, Any], governance: Dict[str, Any], material_operator: Dict[str, Any], scaling_gate: Dict[str, Any], queue: List[Dict[str, Any]], direct_chain: Dict[str, Any] | None = None, trajectory_binding: Dict[str, Any] | None = None, trajectory_backfill_binding: Dict[str, Any] | None = None, trajectory_release_binding: Dict[str, Any] | None = None, semantic_chain_archive: Dict[str, Any] | None = None, degradation_promotion: Dict[str, Any] | None = None) -> Dict[str, Any]:
    reg = load_focus_registry()
    contract = reg.get('focus_contract', {})
    max_share = float(contract.get('supportive_repair_max_share', 0.35))
    max_repairs = int(contract.get('allowed_supportive_repairs_per_cycle', 3))
    primary_target_size = int(contract.get('primary_issue_board_target_size', 3))
    alignment_score = float(info_chain.get('alignment_score', 0.0))
    operator_alignment = float(material_operator.get('operator_alignment_score', 0.0))
    overdelegation = float(material_operator.get('overdelegation_risk', 0.0))
    direct_chain = direct_chain or {}
    archive_summary = (semantic_chain_archive or {}).get('summary', {})
    trajectory_binding = trajectory_binding or {}
    trajectory_backfill_binding = trajectory_backfill_binding or {}
    trajectory_release_binding = trajectory_release_binding or {}
    direct_chain_score = float(direct_chain.get('chain_alignment_score', 1.0))
    task_count = int(backfill.get('task_count', 0))
    backfill_strength = float(backfill.get('backfill_strength', 0.0))
    promotion_allowed = bool(governance.get('promotion_allowed', False))
    primary_pressure = max(0.0, 1.0-alignment_score)+max(0.0,0.72-operator_alignment)+overdelegation+0.25*task_count+0.75*backfill_strength+(0.25 if not promotion_allowed else 0.0)
    supportive_priority = sum(float(row.get('priority',0.0)) for row in queue if row.get('patch') != 'monitor_only')
    supportive_share = 0.0 if (primary_pressure + supportive_priority) <= 0 else supportive_priority / (primary_pressure + supportive_priority)
    issue_board=[]
    if task_count>0:
        critical=[row for row in backfill.get('tasks',[]) if row.get('priority_lane')=='critical']
        issue_board.append({'track':'information_chain_backfill','reason':'信息链还没补齐，需要先补最关键缺口。','weight':round(0.55+min(0.35, backfill_strength),6),'open_items':len(critical) if critical else task_count})
    if (not promotion_allowed) or alignment_score<0.72:
        issue_board.append({'track':'reader_audit_governance','reason':'读取器和审计层还没有完全放行。','weight':round(0.45+max(0.0,0.72-alignment_score),6),'open_items':len(governance.get('blockers',[])) or 1})
    if overdelegation>0.0 or operator_alignment<0.72:
        issue_board.append({'track':'material_operator_discipline','reason':'Stage-2 的物质承载还需要继续收权和对齐。','weight':round(max(0.32, overdelegation+max(0.0,0.72-operator_alignment)),6),'open_items':1})
    if direct_chain and (direct_chain.get('status') != 'chain-bound' or direct_chain_score < 0.72):
        issue_board.append({'track':'direct_chain_binding','reason':'Stage-1 底层到 Stage-2 的直达承载链还不够清楚或不够稳。','weight':round(max(0.34, max(0.0,0.72-direct_chain_score)),6),'open_items':len(direct_chain.get('blockers',[])) or 1})
    degradation_promotion = degradation_promotion or {}
    if degradation_promotion.get('temporary_mainline_promotion') and degradation_promotion.get('promoted_track'):
        issue_board.append(dict(degradation_promotion['promoted_track']))
    if trajectory_binding.get('issue_board_required') and trajectory_binding.get('issue_board_track'):
        issue_board.append(dict(trajectory_binding['issue_board_track']))
    if trajectory_backfill_binding.get('issue_board_required') and trajectory_backfill_binding.get('issue_board_track'):
        issue_board.append(dict(trajectory_backfill_binding['issue_board_track']))
    if trajectory_release_binding.get('whole_trajectory_required') and trajectory_release_binding.get('release_blockers'):
        issue_board.append({'track':'trajectory_release_progress','reason':'整轨必需 case 的 required axes backfill 进度还不够，release 升级不能只看总体 alignment。','weight':round(max(0.41, 1.0-float(trajectory_release_binding.get('progress_ratio',0.0))),6),'open_items':len(trajectory_release_binding.get('uncleared_axes',[])) or len(trajectory_release_binding.get('critical_open_tasks',[])) or 1})
    if archive_summary and (archive_summary.get('transition_ambiguity_count', 0) or archive_summary.get('disappearance_risk_count', 0) or float(archive_summary.get('archive_completeness_score', 1.0)) < 0.96):
        issue_board.append({'track':'semantic_chain_archive','reason':'O/P/R/T 语义链条的跨版本档案还需要继续补细，避免符号无痕消失。','weight':round(max(0.26, 1.0-float(archive_summary.get('archive_completeness_score', 1.0))), 6),'open_items':int(archive_summary.get('transition_ambiguity_count', 0) + archive_summary.get('disappearance_risk_count', 0) or 1)})
    if degradation_promotion.get('temporary_mainline_promotion'):
        primary_pressure += 0.28
    issue_board=sorted(issue_board,key=lambda row:(-row['weight'],row['track']))[:primary_target_size]
    dominant_driver = issue_board[0]['track'] if issue_board else 'monitor_only'
    self_repair_clamped = supportive_share > max_share
    allowed_supportive_repairs = min(max_repairs, max(1, int(round(max_repairs * (1.0 - max(0.0, supportive_share - max_share))))))
    if not issue_board:
        allowed_supportive_repairs = min(max_repairs, 2)
    release_contract = reg.get('release_upgrade_contract', {})
    release_tier = str(scaling_gate.get('release_tier', 'hold'))
    upgrade = release_contract.get('hold_to_bounded_progress_low' if release_tier=='hold' else 'bounded_progress_low_to_high', {})
    needed_alignment_gain = round(max(0.0, float(upgrade.get('min_alignment_gain',0.0)) - max(0.0, alignment_score - 0.58)),6)
    needed_operator_gain = round(max(0.0, float(upgrade.get('min_operator_gain',0.0)) - max(0.0, operator_alignment - 0.56)),6)
    needed_task_drop = max(0, task_count - int(upgrade.get('max_open_task_drop_required', task_count)))
    release_upgrade_path = {'from_tier':release_tier,'target_hint':'bounded-progress-low' if release_tier=='hold' else 'bounded-progress-high','needed_alignment_gain':needed_alignment_gain,'needed_operator_gain':needed_operator_gain,'needed_task_drop':needed_task_drop,'summary':str(upgrade.get('summary','先补链路和 operator drift，再谈放大。'))}
    supportive_issue_board=[{'residual_id':row['residual_id'],'patch':row['patch'],'priority':row['priority'],'role':'supportive_only'} for row in sorted(queue,key=lambda row:(-float(row.get('priority',0.0)), row.get('residual_id','')))[:allowed_supportive_repairs] if float(row.get('priority',0.0))>0 and row.get('patch')!='monitor_only']
    simple_summary='项目主线仍然是补信息链、守 reader/audit、收紧 Stage-2 承载；修复机制只能做辅助。'
    if self_repair_clamped:
        simple_summary='当前修复动作过多，已被压回辅助位置，先按主问题板推进。'
    return {'version':reg['version'],'focus_mode':'construction-led','dominant_driver':dominant_driver,'primary_issue_board':issue_board,'supportive_issue_board':supportive_issue_board,'supportive_repair_share':round(supportive_share,6),'supportive_repair_max_share':max_share,'self_repair_clamped':self_repair_clamped,'allowed_supportive_repairs_per_cycle':allowed_supportive_repairs,'release_upgrade_path':release_upgrade_path,'simple_summary':simple_summary,'self_repair_primary_allowed':bool(contract.get('self_repair_primary_allowed',False))}
