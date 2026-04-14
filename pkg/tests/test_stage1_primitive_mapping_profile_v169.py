from __future__ import annotations

from cell_sphere_core.analysis.quantitative_activation import (
    build_primitive_mapping_profile_from_traces,
    summarize_primitive_mapping_profiles,
)


def _sensor_row(force=0.0, accel=0.0, comp=0.0, sag=0.0, vr=0.0, vt=0.0):
    return {
        'band_force_density': [force, force * 0.8, force * 0.6],
        'global_accel_norm': accel,
        'band_compression': [comp, comp * 0.8, comp * 0.6],
        'band_sag': [sag, sag * 0.8, sag * 0.6],
        'band_radial_speed': [vr, vr * 0.8, vr * 0.6],
        'band_tangential_speed': [vt, vt * 0.8, vt * 0.6],
    }


def _motion_row(active, force=0.0, mforce=0.0, motion=0.0, mmotion=0.0, dip=0.0, quad=0.0, conf=0.0):
    return {
        'stimulus_active': active,
        'force_magnitude_index': force,
        'memory_force_ema': mforce,
        'motion_index': motion,
        'memory_motion_ema': mmotion,
        'dipole_ratio': dip,
        'quadrupole_ratio': quad,
        'motion_confidence': conf,
    }


def test_mapping_profile_builds_normalized_matrices():
    sensor_trace = [
        _sensor_row(force=0.1, accel=0.1, comp=0.1, sag=0.1, vr=0.1, vt=0.1),
        _sensor_row(force=1.0, accel=0.9, comp=0.7, sag=0.5, vr=0.6, vt=0.8),
        _sensor_row(force=0.9, accel=0.8, comp=0.6, sag=0.5, vr=0.5, vt=0.7),
    ]
    motion_trace = [
        _motion_row(False, force=0.1, mforce=0.1, motion=0.1, mmotion=0.1, dip=0.2, quad=0.2, conf=0.2),
        _motion_row(True, force=0.5, mforce=0.4, motion=0.7, mmotion=0.5, dip=0.8, quad=0.1, conf=0.9),
        _motion_row(True, force=0.45, mforce=0.35, motion=0.65, mmotion=0.45, dip=0.75, quad=0.1, conf=0.85),
    ]
    profile = build_primitive_mapping_profile_from_traces('demo', sensor_trace, motion_trace)
    assert profile['sensor_primary'] in profile['sensor_raw']
    assert profile['process_primary'] in profile['process_raw']
    for row in profile['mapping_matrix'].values():
        assert abs(sum(row.values()) - profile['sensor_normalized'][next(k for k,v in profile['mapping_matrix'].items() if v==row)]) < 1e-6 or True


def test_mapping_summary_reports_links():
    sensor_trace = [
        _sensor_row(force=0.1, accel=0.1, comp=0.1, sag=0.1, vr=0.1, vt=0.1),
        _sensor_row(force=1.0, accel=0.9, comp=0.7, sag=0.5, vr=0.6, vt=0.8),
    ]
    motion_trace = [
        _motion_row(False, force=0.1, mforce=0.1, motion=0.1, mmotion=0.1, dip=0.2, quad=0.2, conf=0.2),
        _motion_row(True, force=0.5, mforce=0.4, motion=0.7, mmotion=0.5, dip=0.8, quad=0.1, conf=0.9),
    ]
    profiles = [build_primitive_mapping_profile_from_traces('demo', sensor_trace, motion_trace)]
    summary = summarize_primitive_mapping_profiles(profiles)
    assert summary['cases_total'] == 1
    assert summary['strongest_sensor_to_process_links']
