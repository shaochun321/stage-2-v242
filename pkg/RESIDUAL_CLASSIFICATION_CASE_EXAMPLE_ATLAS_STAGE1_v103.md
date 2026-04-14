# Residual Classification Case Example Atlas Stage1 v103

This file translates the residual classes into concrete project cases.

## E1 — semantic_miss
- source round: `v95 baseline_shell local_only`
- object: `baseline`
- plain language: 意思已经读错了，不只是没接住。
- why it matters: 这是比 support_exit 更重的残差，说明当前读法已经把 baseline 的核心意思读偏。
- numbers:
  - phi_cover_ratio: 0.0
  - semantic_error_ratio: 0.75
  - support_exit_ratio: 0.25

## E2 — support_exit
- source round: `v95 rotation_z_pos_early_soft local_only`
- object: `rotation_z_pos_early_soft`
- plain language: 意思不一定死了，但它从当前支撑区滑出去了。
- why it matters: 这说明 rotation 的问题更像桥没搭稳，而不是语义已经坏掉。
- numbers:
  - phi_cover_ratio: 0.0
  - semantic_error_ratio: 0.0
  - support_exit_ratio: 1.0

## E3 — conversion_without_cover_repair
- source round: `v99 baseline runtime emulator full_branch`
- object: `baseline`
- plain language: 看错的少了一些，但没有真正接住，只是把错误换了种形式。
- why it matters: 这是 baseline 很长一段时间的核心状态：负担在转移，但 cover 没打开。
- numbers:
  - phi_cover_ratio: 0.0
  - semantic_error_ratio: 0.25
  - support_exit_ratio: 0.75
  - conversion_ratio: 1.0

## E4 — partial_rescue
- source round: `v100 rotation support bridge branch`
- object: `rotation_z_pos_early_soft`
- plain language: 桥搭上了一半，局部开始能接住，但还没彻底稳。
- why it matters: 这证明 rotation 更吃支撑连续性，而不是语义重写。
- numbers:
  - phi_cover_ratio: 0.5
  - semantic_error_ratio: 0.0
  - support_exit_ratio: 0.5

## E5 — cover_window_opening
- source round: `v100 baseline cover repair branch`
- object: `baseline`
- plain language: 第一次打开了一个小窗口，但范围还太小。
- why it matters: 这是 baseline 从纯零 cover 走出来的第一步，但还不能叫修好。
- numbers:
  - phi_cover_ratio: 0.25
  - semantic_error_ratio: 0.0
  - support_exit_ratio: 0.75
  - stable_cover_windows: 1

## E6 — bounded_acceptance
- source round: `v101 baseline-only bounded adjustment`
- object: `baseline`
- plain language: 不是全修好，但已经有一段真实稳定带。
- why it matters: 这说明 baseline 不再是纯理论对象，而是开始出现可重复的 cover 区。
- numbers:
  - phi_cover_ratio: 0.4
  - semantic_error_ratio: 0.0
  - support_exit_ratio: 0.6
  - stable_cover_windows: 2

## E7 — hard_wall_collapse
- source round: `v102 hard_competition_wall`
- object: `baseline`
- plain language: 竞争墙一上来，窗口一起塌掉，还重新看错意思。
- why it matters: 这表明 baseline 的稳定带是真实但脆的。
- numbers:
  - phi_cover_ratio: 0.0
  - semantic_error_ratio: 0.4
  - support_exit_ratio: 0.6
  - stable_cover_windows: 0

## E8 — first_hard_wall_partial_rescue
- source round: `v103 baseline semantic separator tightening branch`
- object: `baseline`
- plain language: 硬墙没被打穿，但第一次在墙上挤出一个脆弱窗口。
- why it matters: 这说明 separator tightening 能削掉一部分 semantic miss，但单靠它还不够。
- numbers:
  - phi_cover_ratio: 0.2
  - semantic_error_ratio: 0.2
  - support_exit_ratio: 0.6
  - stable_cover_windows: 1
