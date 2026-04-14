# STAGE1_STEP_LINEAGE_MATRIX_v179

本版把 `v176` 完整核心包、`v178` handoff，以及 `step3/8/12/13/20/21/22/25` 组合成一张更完整的 step lineage matrix，并用代表性小跑补上实测锚点。

## 关键结论

- step12 代表性小跑仍显示显式 floor/contact，floor_contact_ratio=0.15。
- step25 的 floating_static 与 translation_x_pos 在代表性协议下都保持 floor_contact_ratio=0.0/0.0。
- 当前 stage_v176 的 translation_x_pos 单 case 也保持 floor_contact_ratio=0.0，且 readout/interface active counts={'translation': 5}/{'translation': 5}。
- step20 已可回填 STEP14–STEP20 报告段，允许对缺失的 step14–19 做报告级谱系重建。

## 谱系矩阵

| label | floor/contact | tangential | homeostasis | floating | readout | interface | shell_virtual | protocol | reports |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v125_baseline | Y | - | Y | Y | Y | Y | Y | Y | - |
| step3 | - | - | - | - | - | - | - | - | - |
| step8 | Y | - | - | - | - | - | - | - | - |
| step12 | Y | - | Y | - | - | - | - | - | - |
| step13 | Y | - | Y | - | - | - | - | - | - |
| step20 | Y | - | Y | Y | Y | Y | - | Y | 14-20 |
| step21 | Y | - | Y | Y | Y | Y | - | Y | 14-21 |
| step22 | Y | - | Y | Y | Y | Y | - | Y | 14-22 |
| step25 | Y | - | Y | Y | Y | Y | - | Y | 14-25 |
| stage_v176 | - | - | Y | - | Y | Y | Y | Y | - |

## 代表性实测锚点

```json
{
  "step3": {
    "run": "run_gravity N80 t_end=0.05 dt=0.001",
    "floor_contact_ratio": null,
    "sag_ratio": 0.09420121310384881,
    "near_sphere_score": null
  },
  "step12": {
    "run": "run_gravity N80 t_end=0.05 dt=0.001 max_steps=50",
    "floor_contact_ratio": 0.15,
    "sag_ratio": 0.17241508830336086,
    "homeostasis_enabled": true
  },
  "step25": {
    "run": "run_step25_protocol N55 t_end=0.2 dt=0.002",
    "floating_static_floor_contact_ratio": 0.0,
    "translation_x_pos_floor_contact_ratio": 0.0,
    "readout_active_counts_translation_x_pos": {
      "translation": 6
    },
    "interface_active_counts_translation_x_pos": {
      "translation": 6
    }
  },
  "stage_v176": {
    "run": "single-case translation_x_pos via _run_case N55 t_end=0.2 dt=0.002 seed=7",
    "translation_x_pos_floor_contact_ratio": 0.0,
    "readout_active_counts_translation_x_pos": {
      "translation": 5
    },
    "interface_active_counts_translation_x_pos": {
      "translation": 5
    },
    "process_calculator_active_summary": {
      "num_windows": 3,
      "dominant_mode": "translation_like",
      "mode_counts": {
        "translation_like": 3
      },
      "mean_stability_score": 1.0,
      "mean_mode_margin": 0.7157486219233672
    }
  },
  "recovered_report_ranges": {
    "step20": [
      14,
      20
    ],
    "step21": [
      14,
      21
    ],
    "step22": [
      14,
      22
    ],
    "step25": [
      14,
      25
    ]
  }
}
```

## 当前解释纪律

- 不再用 `ground vs floating` 二元法直接给所有语言定性。
- `preload / anti-sag / tangential support / shell-interface` 先视为：触地遗留、过渡语言、或 floating 稳定骨架三者之一。
- 当前最值钱的下一步是 matched rerun 和 lineage anchor matrix，而不是继续泛谈单个高层术语。