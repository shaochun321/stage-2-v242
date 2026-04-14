from __future__ import annotations

COARSE_SAMPLES = [
    {"x": 0.22, "depth": 1.0/3.0},
    {"x": 0.24, "depth": 2.0/3.0},
    {"x": 0.26, "depth": 1.0},
    {"x": 0.28, "depth": 1.0},
    {"x": 0.30, "depth": 2.0/3.0},
    {"x": 0.32, "depth": 1.0/3.0},
]

INTERVALS = [
    {"interval": [0.22, 0.24], "slope": 50.0/3.0, "region": "left_shoulder"},
    {"interval": [0.24, 0.26], "slope": 50.0/3.0, "region": "left_shoulder"},
    {"interval": [0.26, 0.28], "slope": 0.0, "region": "flat_core"},
    {"interval": [0.28, 0.30], "slope": -50.0/3.0, "region": "right_shoulder"},
    {"interval": [0.30, 0.32], "slope": -50.0/3.0, "region": "right_shoulder"},
]

QUARTER_TRACE = [
    {"x": 0.225, "depth": 5.0/12.0, "hosting_interval": [0.22, 0.24]},
    {"x": 0.235, "depth": 7.0/12.0, "hosting_interval": [0.22, 0.24]},
    {"x": 0.245, "depth": 3.0/4.0, "hosting_interval": [0.24, 0.26]},
    {"x": 0.255, "depth": 11.0/12.0, "hosting_interval": [0.24, 0.26]},
    {"x": 0.265, "depth": 1.0, "hosting_interval": [0.26, 0.28]},
    {"x": 0.275, "depth": 1.0, "hosting_interval": [0.26, 0.28]},
    {"x": 0.285, "depth": 11.0/12.0, "hosting_interval": [0.28, 0.30]},
    {"x": 0.295, "depth": 3.0/4.0, "hosting_interval": [0.28, 0.30]},
    {"x": 0.305, "depth": 7.0/12.0, "hosting_interval": [0.30, 0.32]},
    {"x": 0.315, "depth": 5.0/12.0, "hosting_interval": [0.30, 0.32]},
]

def get_analysis() -> dict:
    return {
        "lineage": {
            "version": "v117",
            "focus": "baseline-only local-basin breakpoint localization audit",
            "parent": "v116 quarter-step local-basin probing",
            "stage2": "closed",
        },
        "coarse_samples": COARSE_SAMPLES,
        "breakpoint_localization_audit": {
            "center": 0.27,
            "accepted_band": [0.22, 0.32],
            "plateau_interval": [0.26, 0.28],
            "left_breakpoint_estimate": 0.26,
            "right_breakpoint_estimate": 0.28,
            "left_breakpoint_bracket": [0.255, 0.265],
            "right_breakpoint_bracket": [0.275, 0.285],
            "interval_slopes": INTERVALS,
            "quarter_step_trace": QUARTER_TRACE,
            "breakpoint_count": 2,
            "flat_core_detected": True,
            "piecewise_affine_breakpoint_model_supported": True,
            "piecewise_depth_formula": {
                "left_shoulder": "d(x)=1/3+(50/3)(x-0.22), x in [0.22,0.26]",
                "flat_core": "d(x)=1, x in [0.26,0.28]",
                "right_shoulder": "d(x)=1-(50/3)(x-0.28), x in [0.28,0.32]",
            },
        },
        "authoritative_reading": "The current baseline local basin is best read as a symmetric piecewise-affine object with exactly two breakpoints at x=0.26 and x=0.28, enclosing a short flat core on [0.26,0.28] rather than a single smooth bowl.",
    }
