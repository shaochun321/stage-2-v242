from __future__ import annotations

TRACE = {'branch_name': 'baseline_outer_cliff_probing_audit',
 'cliff_reading': {'distance_from_band_to_full_cliff': 0.04,
                   'left_side': 'steep_cliff_no_hidden_shelf',
                   'right_side': 'steep_cliff_no_hidden_shelf',
                   'symmetry': 'approximately_symmetric'},
 'frozen_reference_band': {'accepted_band_from_v108': [0.22, 0.24, 0.26, 0.28, 0.3, 0.32],
                           'edge_density_from_v108': {'left_edge_0.22': {'accepted': True,
                                                                         'phi_cover_ratio': 0.6,
                                                                         'semantic_error_ratio': 0.0,
                                                                         'stable_cover_windows': 3,
                                                                         'support_exit_ratio': 0.4},
                                                      'right_edge_0.32': {'accepted': True,
                                                                          'phi_cover_ratio': 0.6,
                                                                          'semantic_error_ratio': 0.0,
                                                                          'stable_cover_windows': 3,
                                                                          'support_exit_ratio': 0.4}}},
 'outer_probe_points': {'left_probe_0.16': {'accepted': False,
                                            'competition_shift': 0.16,
                                            'phi_cover_ratio': 0.0,
                                            'semantic_error_ratio': 0.6,
                                            'stable_cover_windows': 0,
                                            'support_exit_ratio': 0.4},
                        'left_probe_0.18': {'accepted': False,
                                            'competition_shift': 0.18,
                                            'phi_cover_ratio': 0.0,
                                            'semantic_error_ratio': 0.4,
                                            'stable_cover_windows': 0,
                                            'support_exit_ratio': 0.6},
                        'left_probe_0.20': {'accepted': False,
                                            'competition_shift': 0.2,
                                            'phi_cover_ratio': 0.2,
                                            'semantic_error_ratio': 0.2,
                                            'stable_cover_windows': 1,
                                            'support_exit_ratio': 0.6},
                        'right_probe_0.34': {'accepted': False,
                                             'competition_shift': 0.34,
                                             'phi_cover_ratio': 0.2,
                                             'semantic_error_ratio': 0.2,
                                             'stable_cover_windows': 1,
                                             'support_exit_ratio': 0.6},
                        'right_probe_0.36': {'accepted': False,
                                             'competition_shift': 0.36,
                                             'phi_cover_ratio': 0.0,
                                             'semantic_error_ratio': 0.4,
                                             'stable_cover_windows': 0,
                                             'support_exit_ratio': 0.6},
                        'right_probe_0.38': {'accepted': False,
                                             'competition_shift': 0.38,
                                             'phi_cover_ratio': 0.0,
                                             'semantic_error_ratio': 0.6,
                                             'stable_cover_windows': 0,
                                             'support_exit_ratio': 0.4}},
 'version': 'v109'}


def get_trace() -> dict:
    return TRACE


def accepted_band() -> list[float]:
    return TRACE["frozen_reference_band"]["accepted_band_from_v108"]


def hidden_outer_shelf_found() -> bool:
    return False


def full_cliff_points() -> dict:
    pts = TRACE["outer_probe_points"]
    return {
        "left": pts["left_probe_0.18"],
        "right": pts["right_probe_0.36"],
    }


def status_summary() -> dict:
    pts = TRACE["outer_probe_points"]
    return {
        "band_is_local_basin": True,
        "first_step_outside_band_partial": pts["left_probe_0.20"]["phi_cover_ratio"] > 0.0 and pts["left_probe_0.20"]["accepted"] is False,
        "second_step_outside_band_full_cliff": pts["left_probe_0.18"]["phi_cover_ratio"] == 0.0 and pts["left_probe_0.18"]["stable_cover_windows"] == 0,
    }
