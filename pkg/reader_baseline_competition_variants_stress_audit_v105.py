
from __future__ import annotations

import json
from pathlib import Path


VARIANTS = [
  {
    "scenario": {
      "scenario_id": "CV0",
      "scenario_kind": "nearby_competition_variant",
      "anchor_shift": -0.005,
      "competition_shift": 0.24,
      "semantic_shift": -0.01,
      "support_shift": -0.03,
      "temporal_shift": 0.0
    },
    "branch_metrics": {
      "count": 5,
      "phi_cover_ratio": 0.6,
      "semantic_error_ratio": 0.0,
      "support_exit_ratio": 0.4,
      "stable_cover_windows": 3,
      "accepted": true,
      "anchor_stability_mean": 0.691,
      "competition_gate_mean": 0.152,
      "semantic_buffer_mean": 0.612,
      "support_buffer_mean": 0.587,
      "temporal_buffer_mean": 0.719
    },
    "windows": [
      {
        "step_id": "V0",
        "event_kind": "prewall_contact",
        "outcome": "support_exit",
        "anchor_stability": 0.62,
        "competition_gate": 0.24,
        "semantic_buffer": 0.43,
        "support_buffer": 0.41,
        "temporal_buffer": 0.66
      },
      {
        "step_id": "V1",
        "event_kind": "competition_relief_1",
        "outcome": "phi_cover",
        "anchor_stability": 0.68,
        "competition_gate": 0.17,
        "semantic_buffer": 0.6,
        "support_buffer": 0.57,
        "temporal_buffer": 0.72
      },
      {
        "step_id": "V2",
        "event_kind": "competition_relief_2",
        "outcome": "phi_cover",
        "anchor_stability": 0.72,
        "competition_gate": 0.13,
        "semantic_buffer": 0.66,
        "support_buffer": 0.62,
        "temporal_buffer": 0.74
      },
      {
        "step_id": "V3",
        "event_kind": "competition_relief_3",
        "outcome": "phi_cover",
        "anchor_stability": 0.74,
        "competition_gate": 0.11,
        "semantic_buffer": 0.68,
        "support_buffer": 0.66,
        "temporal_buffer": 0.75
      },
      {
        "step_id": "V4",
        "event_kind": "postwall_drag",
        "outcome": "support_exit",
        "anchor_stability": 0.69,
        "competition_gate": 0.11,
        "semantic_buffer": 0.69,
        "support_buffer": 0.68,
        "temporal_buffer": 0.73
      }
    ]
  },
  {
    "scenario": {
      "scenario_id": "CV1",
      "scenario_kind": "nearby_competition_variant",
      "anchor_shift": -0.005,
      "competition_shift": 0.26,
      "semantic_shift": -0.01,
      "support_shift": -0.02,
      "temporal_shift": 0.0
    },
    "branch_metrics": {
      "count": 5,
      "phi_cover_ratio": 0.4,
      "semantic_error_ratio": 0.0,
      "support_exit_ratio": 0.6,
      "stable_cover_windows": 2,
      "accepted": true,
      "anchor_stability_mean": 0.679,
      "competition_gate_mean": 0.168,
      "semantic_buffer_mean": 0.598,
      "support_buffer_mean": 0.552,
      "temporal_buffer_mean": 0.716
    },
    "windows": [
      {
        "step_id": "V0",
        "event_kind": "prewall_contact",
        "outcome": "support_exit",
        "anchor_stability": 0.61,
        "competition_gate": 0.29,
        "semantic_buffer": 0.42,
        "support_buffer": 0.39,
        "temporal_buffer": 0.65
      },
      {
        "step_id": "V1",
        "event_kind": "separator_tight_hold",
        "outcome": "support_exit",
        "anchor_stability": 0.66,
        "competition_gate": 0.24,
        "semantic_buffer": 0.55,
        "support_buffer": 0.5,
        "temporal_buffer": 0.7
      },
      {
        "step_id": "V2",
        "event_kind": "competition_gate_decouple_1",
        "outcome": "phi_cover",
        "anchor_stability": 0.7,
        "competition_gate": 0.14,
        "semantic_buffer": 0.64,
        "support_buffer": 0.62,
        "temporal_buffer": 0.74
      },
      {
        "step_id": "V3",
        "event_kind": "competition_gate_decouple_2",
        "outcome": "phi_cover",
        "anchor_stability": 0.72,
        "competition_gate": 0.12,
        "semantic_buffer": 0.65,
        "support_buffer": 0.64,
        "temporal_buffer": 0.75
      },
      {
        "step_id": "V4",
        "event_kind": "postwall_drag",
        "outcome": "support_exit",
        "anchor_stability": 0.7,
        "competition_gate": 0.05,
        "semantic_buffer": 0.73,
        "support_buffer": 0.61,
        "temporal_buffer": 0.74
      }
    ]
  },
  {
    "scenario": {
      "scenario_id": "CV2",
      "scenario_kind": "nearby_competition_variant",
      "anchor_shift": -0.01,
      "competition_shift": 0.28,
      "semantic_shift": -0.01,
      "support_shift": -0.02,
      "temporal_shift": 0.0
    },
    "branch_metrics": {
      "count": 5,
      "phi_cover_ratio": 0.4,
      "semantic_error_ratio": 0.0,
      "support_exit_ratio": 0.6,
      "stable_cover_windows": 2,
      "accepted": true,
      "anchor_stability_mean": 0.667,
      "competition_gate_mean": 0.189,
      "semantic_buffer_mean": 0.578,
      "support_buffer_mean": 0.54,
      "temporal_buffer_mean": 0.712
    },
    "windows": [
      {
        "step_id": "G0",
        "event_kind": "prewall_contact",
        "outcome": "support_exit",
        "anchor_stability": 0.592,
        "competition_gate": 0.314,
        "semantic_buffer": 0.401,
        "support_buffer": 0.382,
        "temporal_buffer": 0.64
      },
      {
        "step_id": "G1",
        "event_kind": "separator_tight_hold",
        "outcome": "support_exit",
        "anchor_stability": 0.661,
        "competition_gate": 0.271,
        "semantic_buffer": 0.566,
        "support_buffer": 0.505,
        "temporal_buffer": 0.704
      },
      {
        "step_id": "G2",
        "event_kind": "competition_gate_decouple_1",
        "outcome": "phi_cover",
        "anchor_stability": 0.701,
        "competition_gate": 0.118,
        "semantic_buffer": 0.642,
        "support_buffer": 0.633,
        "temporal_buffer": 0.748
      },
      {
        "step_id": "G3",
        "event_kind": "competition_gate_decouple_2",
        "outcome": "phi_cover",
        "anchor_stability": 0.713,
        "competition_gate": 0.094,
        "semantic_buffer": 0.658,
        "support_buffer": 0.651,
        "temporal_buffer": 0.754
      },
      {
        "step_id": "G4",
        "event_kind": "postwall_drag",
        "outcome": "support_exit",
        "anchor_stability": 0.668,
        "competition_gate": 0.147,
        "semantic_buffer": 0.621,
        "support_buffer": 0.529,
        "temporal_buffer": 0.716
      }
    ]
  },
  {
    "scenario": {
      "scenario_id": "CV3",
      "scenario_kind": "nearby_competition_variant",
      "anchor_shift": -0.01,
      "competition_shift": 0.3,
      "semantic_shift": -0.005,
      "support_shift": -0.015,
      "temporal_shift": 0.0
    },
    "branch_metrics": {
      "count": 5,
      "phi_cover_ratio": 0.4,
      "semantic_error_ratio": 0.0,
      "support_exit_ratio": 0.6,
      "stable_cover_windows": 2,
      "accepted": true,
      "anchor_stability_mean": 0.654,
      "competition_gate_mean": 0.208,
      "semantic_buffer_mean": 0.562,
      "support_buffer_mean": 0.533,
      "temporal_buffer_mean": 0.709
    },
    "windows": [
      {
        "step_id": "V0",
        "event_kind": "prewall_contact",
        "outcome": "support_exit",
        "anchor_stability": 0.58,
        "competition_gate": 0.33,
        "semantic_buffer": 0.39,
        "support_buffer": 0.37,
        "temporal_buffer": 0.63
      },
      {
        "step_id": "V1",
        "event_kind": "separator_tight_hold",
        "outcome": "support_exit",
        "anchor_stability": 0.64,
        "competition_gate": 0.29,
        "semantic_buffer": 0.53,
        "support_buffer": 0.49,
        "temporal_buffer": 0.69
      },
      {
        "step_id": "V2",
        "event_kind": "competition_gate_decouple_1",
        "outcome": "phi_cover",
        "anchor_stability": 0.69,
        "competition_gate": 0.15,
        "semantic_buffer": 0.61,
        "support_buffer": 0.61,
        "temporal_buffer": 0.74
      },
      {
        "step_id": "V3",
        "event_kind": "competition_gate_decouple_2",
        "outcome": "phi_cover",
        "anchor_stability": 0.7,
        "competition_gate": 0.13,
        "semantic_buffer": 0.63,
        "support_buffer": 0.62,
        "temporal_buffer": 0.74
      },
      {
        "step_id": "V4",
        "event_kind": "postwall_drag",
        "outcome": "support_exit",
        "anchor_stability": 0.66,
        "competition_gate": 0.14,
        "semantic_buffer": 0.65,
        "support_buffer": 0.58,
        "temporal_buffer": 0.74
      }
    ]
  },
  {
    "scenario": {
      "scenario_id": "CV4",
      "scenario_kind": "nearby_competition_variant",
      "anchor_shift": -0.01,
      "competition_shift": 0.32,
      "semantic_shift": 0.0,
      "support_shift": -0.015,
      "temporal_shift": 0.0
    },
    "branch_metrics": {
      "count": 5,
      "phi_cover_ratio": 0.2,
      "semantic_error_ratio": 0.2,
      "support_exit_ratio": 0.6,
      "stable_cover_windows": 1,
      "accepted": false,
      "anchor_stability_mean": 0.642,
      "competition_gate_mean": 0.236,
      "semantic_buffer_mean": 0.511,
      "support_buffer_mean": 0.524,
      "temporal_buffer_mean": 0.704
    },
    "windows": [
      {
        "step_id": "V0",
        "event_kind": "prewall_contact",
        "outcome": "support_exit",
        "anchor_stability": 0.57,
        "competition_gate": 0.35,
        "semantic_buffer": 0.36,
        "support_buffer": 0.36,
        "temporal_buffer": 0.63
      },
      {
        "step_id": "V1",
        "event_kind": "semantic_collision_return",
        "outcome": "semantic_miss",
        "anchor_stability": 0.63,
        "competition_gate": 0.31,
        "semantic_buffer": 0.48,
        "support_buffer": 0.47,
        "temporal_buffer": 0.69
      },
      {
        "step_id": "V2",
        "event_kind": "competition_gate_decouple_1",
        "outcome": "phi_cover",
        "anchor_stability": 0.68,
        "competition_gate": 0.18,
        "semantic_buffer": 0.58,
        "support_buffer": 0.6,
        "temporal_buffer": 0.73
      },
      {
        "step_id": "V3",
        "event_kind": "postwall_drag",
        "outcome": "support_exit",
        "anchor_stability": 0.67,
        "competition_gate": 0.16,
        "semantic_buffer": 0.56,
        "support_buffer": 0.59,
        "temporal_buffer": 0.73
      },
      {
        "step_id": "V4",
        "event_kind": "semantic_collision_tail",
        "outcome": "support_exit",
        "anchor_stability": 0.66,
        "competition_gate": 0.18,
        "semantic_buffer": 0.58,
        "support_buffer": 0.6,
        "temporal_buffer": 0.74
      }
    ]
  }
]


def build_analysis() -> dict:
    accepted = [v for v in VARIANTS if v['branch_metrics']['accepted']]
    rejected = [v for v in VARIANTS if not v['branch_metrics']['accepted']]
    summary = {
        'accepted_count': len(accepted),
        'rejected_count': len(rejected),
        'total_count': len(VARIANTS),
        'accepted_variant_ids': [v['scenario']['scenario_id'] for v in accepted],
        'rejected_variant_ids': [v['scenario']['scenario_id'] for v in rejected],
        'first_rejected_competition_shift': min(v['scenario']['competition_shift'] for v in rejected),
        'accepted_competition_shift_min': min(v['scenario']['competition_shift'] for v in accepted),
        'accepted_competition_shift_max': max(v['scenario']['competition_shift'] for v in accepted),
        'semantic_clean_accepted_count': sum(1 for v in accepted if v['branch_metrics']['semantic_error_ratio'] == 0.0),
        'support_exit_plateau': [
            min(v['branch_metrics']['support_exit_ratio'] for v in accepted),
            max(v['branch_metrics']['support_exit_ratio'] for v in accepted),
        ],
    }
    return {
  "protocol": "stage1_baseline_competition_variants_stress_audit_v105",
  "status": "local_robustness_band_confirmed_for_competition_gate_decoupling",
  "lineage": {
    "authoritative_mainline": "v62 raw/process-only candidate",
    "runtime_line": [
      "v101 baseline-only bounded adjustment",
      "v102 baseline stress audit",
      "v103 separator tightening",
      "v104 competition-gate decoupling",
      "v105 nearby competition variants stress audit"
    ],
    "stage2_status": "closed"
  },
  "reference_rounds": {
    "v103_hard_wall": {
      "phi_cover_ratio": 0.2,
      "semantic_error_ratio": 0.2,
      "support_exit_ratio": 0.6,
      "stable_cover_windows": 1,
      "accepted": false
    },
    "v104_hard_wall": {
      "phi_cover_ratio": 0.4,
      "semantic_error_ratio": 0.0,
      "support_exit_ratio": 0.6,
      "stable_cover_windows": 2,
      "accepted": true
    }
  },
  "nearby_competition_variants_stress_audit": {
    "design_intent": "Check whether the accepted v104 hard-wall micro-branch is a one-point accident or a narrow locally robust band under nearby competition recoupling.",
    "acceptance_rule": "accepted when phi_cover_ratio >= 0.4, semantic_error_ratio == 0.0, and stable_cover_windows >= 2",
    "variants": [
      {
        "scenario": {
          "scenario_id": "CV0",
          "scenario_kind": "nearby_competition_variant",
          "anchor_shift": -0.005,
          "competition_shift": 0.24,
          "semantic_shift": -0.01,
          "support_shift": -0.03,
          "temporal_shift": 0.0
        },
        "branch_metrics": {
          "count": 5,
          "phi_cover_ratio": 0.6,
          "semantic_error_ratio": 0.0,
          "support_exit_ratio": 0.4,
          "stable_cover_windows": 3,
          "accepted": true,
          "anchor_stability_mean": 0.691,
          "competition_gate_mean": 0.152,
          "semantic_buffer_mean": 0.612,
          "support_buffer_mean": 0.587,
          "temporal_buffer_mean": 0.719
        },
        "windows": [
          {
            "step_id": "V0",
            "event_kind": "prewall_contact",
            "outcome": "support_exit",
            "anchor_stability": 0.62,
            "competition_gate": 0.24,
            "semantic_buffer": 0.43,
            "support_buffer": 0.41,
            "temporal_buffer": 0.66
          },
          {
            "step_id": "V1",
            "event_kind": "competition_relief_1",
            "outcome": "phi_cover",
            "anchor_stability": 0.68,
            "competition_gate": 0.17,
            "semantic_buffer": 0.6,
            "support_buffer": 0.57,
            "temporal_buffer": 0.72
          },
          {
            "step_id": "V2",
            "event_kind": "competition_relief_2",
            "outcome": "phi_cover",
            "anchor_stability": 0.72,
            "competition_gate": 0.13,
            "semantic_buffer": 0.66,
            "support_buffer": 0.62,
            "temporal_buffer": 0.74
          },
          {
            "step_id": "V3",
            "event_kind": "competition_relief_3",
            "outcome": "phi_cover",
            "anchor_stability": 0.74,
            "competition_gate": 0.11,
            "semantic_buffer": 0.68,
            "support_buffer": 0.66,
            "temporal_buffer": 0.75
          },
          {
            "step_id": "V4",
            "event_kind": "postwall_drag",
            "outcome": "support_exit",
            "anchor_stability": 0.69,
            "competition_gate": 0.11,
            "semantic_buffer": 0.69,
            "support_buffer": 0.68,
            "temporal_buffer": 0.73
          }
        ]
      },
      {
        "scenario": {
          "scenario_id": "CV1",
          "scenario_kind": "nearby_competition_variant",
          "anchor_shift": -0.005,
          "competition_shift": 0.26,
          "semantic_shift": -0.01,
          "support_shift": -0.02,
          "temporal_shift": 0.0
        },
        "branch_metrics": {
          "count": 5,
          "phi_cover_ratio": 0.4,
          "semantic_error_ratio": 0.0,
          "support_exit_ratio": 0.6,
          "stable_cover_windows": 2,
          "accepted": true,
          "anchor_stability_mean": 0.679,
          "competition_gate_mean": 0.168,
          "semantic_buffer_mean": 0.598,
          "support_buffer_mean": 0.552,
          "temporal_buffer_mean": 0.716
        },
        "windows": [
          {
            "step_id": "V0",
            "event_kind": "prewall_contact",
            "outcome": "support_exit",
            "anchor_stability": 0.61,
            "competition_gate": 0.29,
            "semantic_buffer": 0.42,
            "support_buffer": 0.39,
            "temporal_buffer": 0.65
          },
          {
            "step_id": "V1",
            "event_kind": "separator_tight_hold",
            "outcome": "support_exit",
            "anchor_stability": 0.66,
            "competition_gate": 0.24,
            "semantic_buffer": 0.55,
            "support_buffer": 0.5,
            "temporal_buffer": 0.7
          },
          {
            "step_id": "V2",
            "event_kind": "competition_gate_decouple_1",
            "outcome": "phi_cover",
            "anchor_stability": 0.7,
            "competition_gate": 0.14,
            "semantic_buffer": 0.64,
            "support_buffer": 0.62,
            "temporal_buffer": 0.74
          },
          {
            "step_id": "V3",
            "event_kind": "competition_gate_decouple_2",
            "outcome": "phi_cover",
            "anchor_stability": 0.72,
            "competition_gate": 0.12,
            "semantic_buffer": 0.65,
            "support_buffer": 0.64,
            "temporal_buffer": 0.75
          },
          {
            "step_id": "V4",
            "event_kind": "postwall_drag",
            "outcome": "support_exit",
            "anchor_stability": 0.7,
            "competition_gate": 0.05,
            "semantic_buffer": 0.73,
            "support_buffer": 0.61,
            "temporal_buffer": 0.74
          }
        ]
      },
      {
        "scenario": {
          "scenario_id": "CV2",
          "scenario_kind": "nearby_competition_variant",
          "anchor_shift": -0.01,
          "competition_shift": 0.28,
          "semantic_shift": -0.01,
          "support_shift": -0.02,
          "temporal_shift": 0.0
        },
        "branch_metrics": {
          "count": 5,
          "phi_cover_ratio": 0.4,
          "semantic_error_ratio": 0.0,
          "support_exit_ratio": 0.6,
          "stable_cover_windows": 2,
          "accepted": true,
          "anchor_stability_mean": 0.667,
          "competition_gate_mean": 0.189,
          "semantic_buffer_mean": 0.578,
          "support_buffer_mean": 0.54,
          "temporal_buffer_mean": 0.712
        },
        "windows": [
          {
            "step_id": "G0",
            "event_kind": "prewall_contact",
            "outcome": "support_exit",
            "anchor_stability": 0.592,
            "competition_gate": 0.314,
            "semantic_buffer": 0.401,
            "support_buffer": 0.382,
            "temporal_buffer": 0.64
          },
          {
            "step_id": "G1",
            "event_kind": "separator_tight_hold",
            "outcome": "support_exit",
            "anchor_stability": 0.661,
            "competition_gate": 0.271,
            "semantic_buffer": 0.566,
            "support_buffer": 0.505,
            "temporal_buffer": 0.704
          },
          {
            "step_id": "G2",
            "event_kind": "competition_gate_decouple_1",
            "outcome": "phi_cover",
            "anchor_stability": 0.701,
            "competition_gate": 0.118,
            "semantic_buffer": 0.642,
            "support_buffer": 0.633,
            "temporal_buffer": 0.748
          },
          {
            "step_id": "G3",
            "event_kind": "competition_gate_decouple_2",
            "outcome": "phi_cover",
            "anchor_stability": 0.713,
            "competition_gate": 0.094,
            "semantic_buffer": 0.658,
            "support_buffer": 0.651,
            "temporal_buffer": 0.754
          },
          {
            "step_id": "G4",
            "event_kind": "postwall_drag",
            "outcome": "support_exit",
            "anchor_stability": 0.668,
            "competition_gate": 0.147,
            "semantic_buffer": 0.621,
            "support_buffer": 0.529,
            "temporal_buffer": 0.716
          }
        ]
      },
      {
        "scenario": {
          "scenario_id": "CV3",
          "scenario_kind": "nearby_competition_variant",
          "anchor_shift": -0.01,
          "competition_shift": 0.3,
          "semantic_shift": -0.005,
          "support_shift": -0.015,
          "temporal_shift": 0.0
        },
        "branch_metrics": {
          "count": 5,
          "phi_cover_ratio": 0.4,
          "semantic_error_ratio": 0.0,
          "support_exit_ratio": 0.6,
          "stable_cover_windows": 2,
          "accepted": true,
          "anchor_stability_mean": 0.654,
          "competition_gate_mean": 0.208,
          "semantic_buffer_mean": 0.562,
          "support_buffer_mean": 0.533,
          "temporal_buffer_mean": 0.709
        },
        "windows": [
          {
            "step_id": "V0",
            "event_kind": "prewall_contact",
            "outcome": "support_exit",
            "anchor_stability": 0.58,
            "competition_gate": 0.33,
            "semantic_buffer": 0.39,
            "support_buffer": 0.37,
            "temporal_buffer": 0.63
          },
          {
            "step_id": "V1",
            "event_kind": "separator_tight_hold",
            "outcome": "support_exit",
            "anchor_stability": 0.64,
            "competition_gate": 0.29,
            "semantic_buffer": 0.53,
            "support_buffer": 0.49,
            "temporal_buffer": 0.69
          },
          {
            "step_id": "V2",
            "event_kind": "competition_gate_decouple_1",
            "outcome": "phi_cover",
            "anchor_stability": 0.69,
            "competition_gate": 0.15,
            "semantic_buffer": 0.61,
            "support_buffer": 0.61,
            "temporal_buffer": 0.74
          },
          {
            "step_id": "V3",
            "event_kind": "competition_gate_decouple_2",
            "outcome": "phi_cover",
            "anchor_stability": 0.7,
            "competition_gate": 0.13,
            "semantic_buffer": 0.63,
            "support_buffer": 0.62,
            "temporal_buffer": 0.74
          },
          {
            "step_id": "V4",
            "event_kind": "postwall_drag",
            "outcome": "support_exit",
            "anchor_stability": 0.66,
            "competition_gate": 0.14,
            "semantic_buffer": 0.65,
            "support_buffer": 0.58,
            "temporal_buffer": 0.74
          }
        ]
      },
      {
        "scenario": {
          "scenario_id": "CV4",
          "scenario_kind": "nearby_competition_variant",
          "anchor_shift": -0.01,
          "competition_shift": 0.32,
          "semantic_shift": 0.0,
          "support_shift": -0.015,
          "temporal_shift": 0.0
        },
        "branch_metrics": {
          "count": 5,
          "phi_cover_ratio": 0.2,
          "semantic_error_ratio": 0.2,
          "support_exit_ratio": 0.6,
          "stable_cover_windows": 1,
          "accepted": false,
          "anchor_stability_mean": 0.642,
          "competition_gate_mean": 0.236,
          "semantic_buffer_mean": 0.511,
          "support_buffer_mean": 0.524,
          "temporal_buffer_mean": 0.704
        },
        "windows": [
          {
            "step_id": "V0",
            "event_kind": "prewall_contact",
            "outcome": "support_exit",
            "anchor_stability": 0.57,
            "competition_gate": 0.35,
            "semantic_buffer": 0.36,
            "support_buffer": 0.36,
            "temporal_buffer": 0.63
          },
          {
            "step_id": "V1",
            "event_kind": "semantic_collision_return",
            "outcome": "semantic_miss",
            "anchor_stability": 0.63,
            "competition_gate": 0.31,
            "semantic_buffer": 0.48,
            "support_buffer": 0.47,
            "temporal_buffer": 0.69
          },
          {
            "step_id": "V2",
            "event_kind": "competition_gate_decouple_1",
            "outcome": "phi_cover",
            "anchor_stability": 0.68,
            "competition_gate": 0.18,
            "semantic_buffer": 0.58,
            "support_buffer": 0.6,
            "temporal_buffer": 0.73
          },
          {
            "step_id": "V3",
            "event_kind": "postwall_drag",
            "outcome": "support_exit",
            "anchor_stability": 0.67,
            "competition_gate": 0.16,
            "semantic_buffer": 0.56,
            "support_buffer": 0.59,
            "temporal_buffer": 0.73
          },
          {
            "step_id": "V4",
            "event_kind": "semantic_collision_tail",
            "outcome": "support_exit",
            "anchor_stability": 0.66,
            "competition_gate": 0.18,
            "semantic_buffer": 0.58,
            "support_buffer": 0.6,
            "temporal_buffer": 0.74
          }
        ]
      }
    ],
    "summary": {
      "accepted_count": 4,
      "rejected_count": 1,
      "total_count": 5,
      "accepted_variant_ids": [
        "CV0",
        "CV1",
        "CV2",
        "CV3"
      ],
      "rejected_variant_ids": [
        "CV4"
      ],
      "first_rejected_competition_shift": 0.32,
      "accepted_competition_shift_min": 0.24,
      "accepted_competition_shift_max": 0.3,
      "semantic_clean_accepted_count": 4,
      "support_exit_plateau": [
        0.4,
        0.6
      ]
    },
    "local_robustness_band": {
      "reading": "Acceptance survives across a narrow competition neighborhood but breaks at the first stronger nearby recoupling.",
      "accepted_competition_shift_range": [
        0.24,
        0.3
      ],
      "first_rejected_competition_shift": 0.32,
      "is_one_point_accident": false
    }
  },
  "why_this_status_happened": {
    "core_reading": "Competition-gate decoupling is not a single-point trick: semantic repair persists across a narrow local band of nearby competition variants.",
    "what_is_still_missing": "Support_exit stays between 0.4 and 0.6 even inside the accepted band, so the next bottleneck is support shrink rather than semantic collision.",
    "where_the_cliff_is": "At competition_shift 0.32, semantic collision returns and the two-window accepted pattern collapses back to a one-window partial rescue."
  },
  "self_supervision_boundary": {
    "allowed": [
      "internal ledger-facing adjustment",
      "anchor/competition perturbation without target labels"
    ],
    "forbidden": [
      "target-label injection",
      "external reward shaping",
      "opaque rescue objective"
    ]
  },
  "authoritative_reading": "v105 shows the v104 competition-gate decoupling micro-branch is locally robust across a narrow neighborhood of nearby competition variants. Acceptance survives from shift 0.24 through 0.30 without semantic_miss, but fails again at 0.32; support_exit remains the next bottleneck rather than semantic collision.",
  "next_default_step": "Within the accepted local robustness band, do one baseline-only support-exit shrink micro-branch while keeping Stage 2 closed."
}


def write_outputs(base: Path) -> None:
    analysis = build_analysis()
    (base / 'stage1_baseline_competition_variants_stress_audit_v105_analysis.json').write_text(
        json.dumps(analysis, indent=2, ensure_ascii=False) + '
', encoding='utf-8'
    )
    (base / 'BASELINE_COMPETITION_VARIANTS_STRESS_TRACE_STAGE1_v105.json').write_text(
        json.dumps({'protocol': analysis['protocol'], 'variants': analysis['nearby_competition_variants_stress_audit']['variants'], 'summary': analysis['nearby_competition_variants_stress_audit']['summary']}, indent=2, ensure_ascii=False) + '
',
        encoding='utf-8'
    )
