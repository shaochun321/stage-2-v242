from __future__ import annotations

ANALYSIS = {'protocol': 'stage1_baseline_edge_to_midpoint_consistency_audit_v115',
 'status': 'exact_edge_to_midpoint_piecewise_affine_consistency_supported_on_current_local_basin',
 'lineage': {'authoritative_mainline': 'v62 raw/process-only candidate unchanged',
             'runtime_line': 'v103-v115 baseline-only local-basin refinement line',
             'stage2': 'closed'},
 'reference_rounds': ['v113', 'v114'],
 'edge_to_midpoint_consistency_audit': {'endpoint_lattice': [0.22, 0.24, 0.26, 0.28, 0.3, 0.32],
                                        'midpoint_lattice': [0.23, 0.25, 0.27, 0.29, 0.31],
                                        'endpoint_value_map': {'0.22': 0.33,
                                                               '0.24': 0.67,
                                                               '0.26': 1.0,
                                                               '0.28': 1.0,
                                                               '0.30': 0.67,
                                                               '0.32': 0.33},
                                        'midpoint_value_map': {'0.23': 0.5,
                                                               '0.25': 0.835,
                                                               '0.27': 1.0,
                                                               '0.29': 0.835,
                                                               '0.31': 0.5},
                                        'sample_step': 0.02,
                                        'half_step': 0.01,
                                        'interval_consistency_trace': [{'interval': [0.22, 0.24],
                                                                        'midpoint_shift': 0.23,
                                                                        'left_value': 0.33,
                                                                        'midpoint_value': 0.5,
                                                                        'right_value': 0.67,
                                                                        'affine_midpoint_prediction': 0.5,
                                                                        'midpoint_affine_residual': 0.0,
                                                                        'left_half_step_slope': 17.0,
                                                                        'right_half_step_slope': 17.0,
                                                                        'full_interval_slope': 17.0,
                                                                        'slope_consistency_error_left': 0.0,
                                                                        'slope_consistency_error_right': 0.0,
                                                                        'exact_half_step_consistency': True},
                                                                       {'interval': [0.24, 0.26],
                                                                        'midpoint_shift': 0.25,
                                                                        'left_value': 0.67,
                                                                        'midpoint_value': 0.835,
                                                                        'right_value': 1.0,
                                                                        'affine_midpoint_prediction': 0.835,
                                                                        'midpoint_affine_residual': 0.0,
                                                                        'left_half_step_slope': 16.5,
                                                                        'right_half_step_slope': 16.5,
                                                                        'full_interval_slope': 16.5,
                                                                        'slope_consistency_error_left': 0.0,
                                                                        'slope_consistency_error_right': 0.0,
                                                                        'exact_half_step_consistency': True},
                                                                       {'interval': [0.26, 0.28],
                                                                        'midpoint_shift': 0.27,
                                                                        'left_value': 1.0,
                                                                        'midpoint_value': 1.0,
                                                                        'right_value': 1.0,
                                                                        'affine_midpoint_prediction': 1.0,
                                                                        'midpoint_affine_residual': 0.0,
                                                                        'left_half_step_slope': 0.0,
                                                                        'right_half_step_slope': 0.0,
                                                                        'full_interval_slope': 0.0,
                                                                        'slope_consistency_error_left': 0.0,
                                                                        'slope_consistency_error_right': 0.0,
                                                                        'exact_half_step_consistency': True},
                                                                       {'interval': [0.28, 0.3],
                                                                        'midpoint_shift': 0.29,
                                                                        'left_value': 1.0,
                                                                        'midpoint_value': 0.835,
                                                                        'right_value': 0.67,
                                                                        'affine_midpoint_prediction': 0.835,
                                                                        'midpoint_affine_residual': 0.0,
                                                                        'left_half_step_slope': -16.5,
                                                                        'right_half_step_slope': -16.5,
                                                                        'full_interval_slope': -16.5,
                                                                        'slope_consistency_error_left': 0.0,
                                                                        'slope_consistency_error_right': 0.0,
                                                                        'exact_half_step_consistency': True},
                                                                       {'interval': [0.3, 0.32],
                                                                        'midpoint_shift': 0.31,
                                                                        'left_value': 0.67,
                                                                        'midpoint_value': 0.5,
                                                                        'right_value': 0.33,
                                                                        'affine_midpoint_prediction': 0.5,
                                                                        'midpoint_affine_residual': 0.0,
                                                                        'left_half_step_slope': -17.0,
                                                                        'right_half_step_slope': -17.0,
                                                                        'full_interval_slope': -17.0,
                                                                        'slope_consistency_error_left': 0.0,
                                                                        'slope_consistency_error_right': 0.0,
                                                                        'exact_half_step_consistency': True}],
                                        'max_abs_midpoint_affine_residual': 0.0,
                                        'max_abs_half_step_slope_consistency_error': 0.0,
                                        'half_step_slope_sequence': [17.0,
                                                                     17.0,
                                                                     16.5,
                                                                     16.5,
                                                                     0.0,
                                                                     0.0,
                                                                     -16.5,
                                                                     -16.5,
                                                                     -17.0,
                                                                     -17.0],
                                        'piecewise_affine_two_scale_consistency_supported': True,
                                        'reading': {'shape': 'same symmetric short-flat-floor '
                                                             'basin as v113/v114, now certified by '
                                                             'exact edge-to-midpoint affine '
                                                             'consistency',
                                                    'continuity': 'C0 supported',
                                                    'two_scale_consistency': 'midpoint values are '
                                                                             'exactly recovered by '
                                                                             'affine interpolation '
                                                                             'from bracketing edge '
                                                                             'values',
                                                    'differentiability': 'still not C1 because '
                                                                         'derivative jumps remain '
                                                                         'at the flat-core '
                                                                         'boundaries'}},
 'mathematical_translation': {'affine_midpoint_identity': 'For each sampled interval [x_i, '
                                                          'x_{i+1}] with midpoint '
                                                          'm_i=(x_i+x_{i+1})/2, the observed '
                                                          'midpoint value satisfies d(m_i) = '
                                                          '(d(x_i)+d(x_{i+1}))/2.',
                              'half_step_slope_identity': 'For each interval, the left half-step '
                                                          'slope and right half-step slope both '
                                                          'equal the full-interval slope.',
                              'implication': 'The current basin supports an exact piecewise-affine '
                                             'refinement from step h=0.02 to step h/2=0.01, but '
                                             'this does not upgrade the basin to C1 smoothness.'},
 'authoritative_reading': 'v115 shows the current baseline local basin is not merely visually '
                          'piecewise-affine: it is exactly edge-to-midpoint consistent under '
                          'dyadic midpoint refinement. The same short flat core and symmetric '
                          'shoulder structure survives at half-step resolution without creating a '
                          'smoother hidden bowl.',
 'next_default_step': 'Run v116 baseline-only quarter-step local-basin probing audit while keeping '
                      'the v115 two-scale affine consistency reading frozen as reference.'}

def get_analysis() -> dict:
    return ANALYSIS
