from __future__ import annotations

ANALYSIS = {
  'protocol': 'stage1_baseline_breakpoint_stability_under_subgrid_perturbation_audit_v118',
  'status': 'exact_breakpoints_remain_uniquely_anchored_under_subgrid_perturbation',
  'lineage': {
    'authoritative_mainline': 'v62 raw/process-only candidate unchanged',
    'runtime_line': 'v103-v118 baseline-only local-basin refinement line',
    'stage2': 'closed'
  },
  'reference_rounds': ['v116', 'v117'],
  'breakpoint_stability_under_subgrid_perturbation_audit': {
    'center': 0.27,
    'left_breakpoint': 0.26,
    'right_breakpoint': 0.28,
    'subgrid_step': 0.005,
    'left_neighborhood': [0.255, 0.26, 0.265],
    'right_neighborhood': [0.275, 0.28, 0.285],
    'local_value_map': {
      '0.250': 0.835,
      '0.255': 0.9175,
      '0.260': 1.0,
      '0.265': 1.0,
      '0.270': 1.0,
      '0.275': 1.0,
      '0.280': 1.0,
      '0.285': 0.9175,
      '0.290': 0.835
    },
    'left_candidates': [
      {'x': 0.255, 'left_slope': 16.5, 'right_slope': 16.5, 'jump_magnitude': 0.0, 'is_breakpoint': False},
      {'x': 0.260, 'left_slope': 16.5, 'right_slope': 0.0, 'jump_magnitude': 16.5, 'is_breakpoint': True},
      {'x': 0.265, 'left_slope': 0.0, 'right_slope': 0.0, 'jump_magnitude': 0.0, 'is_breakpoint': False}
    ],
    'right_candidates': [
      {'x': 0.275, 'left_slope': 0.0, 'right_slope': 0.0, 'jump_magnitude': 0.0, 'is_breakpoint': False},
      {'x': 0.280, 'left_slope': 0.0, 'right_slope': -16.5, 'jump_magnitude': 16.5, 'is_breakpoint': True},
      {'x': 0.285, 'left_slope': -16.5, 'right_slope': -16.5, 'jump_magnitude': 0.0, 'is_breakpoint': False}
    ],
    'left_unique_argmax_x': 0.26,
    'right_unique_argmax_x': 0.28,
    'left_unique_margin': 16.5,
    'right_unique_margin': 16.5,
    'subgrid_breakpoint_stability_supported': True,
    'reading': {
      'localized_breakpoints': 'quarter-step perturbations do not move the breakpoint locations away from x=0.26 and x=0.28',
      'jump_functional': 'within each +-0.005 neighborhood, the slope-jump functional has a unique maximizer exactly at the previously localized breakpoint',
      'implication': 'the breakpoint pair is not an artifact of coarse sampling; it remains uniquely anchored at quarter-step resolution'
    }
  },
  'mathematical_translation': {
    'jump_functional': 'J(c)=|s_+(c)-s_-(c)| where s_-(c)=(d(c)-d(c-0.005))/0.005 and s_+(c)=(d(c+0.005)-d(c))/0.005.',
    'left_values': 'J(0.255)=0, J(0.260)=16.5, J(0.265)=0.',
    'right_values': 'J(0.275)=0, J(0.280)=16.5, J(0.285)=0.',
    'implication': 'the subgrid breakpoint localization is stable and unique on both sides'
  },
  'authoritative_reading': 'v118 shows the current baseline local-basin breakpoints are stable under subgrid perturbation: on each +-0.005 neighborhood, the slope-jump functional has a unique maximizer exactly at x=0.26 and x=0.28. The piecewise-affine basin therefore remains rigidly anchored under quarter-step breakpoint probing, rather than drifting inside the subgrid bracket.',
  'next_default_step': 'Run v119 baseline-only local-basin plateau-rigidity audit while keeping the v118 subgrid breakpoint stability reading frozen as reference.'
}

def get_analysis() -> dict:
    return ANALYSIS
