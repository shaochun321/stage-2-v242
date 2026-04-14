# Stage-1 interface protocol report

## Decision

Proceed with the response-first project definition. The 64-cell standard sphere already produces stable, separable interface responses across three seeds for four minimal stimuli. The simple external decoder used here is only a nearest-centroid classifier over continuous interface features, yet it reaches perfect leave-one-seed-out classification on the current panel.

## Primary panel

- num_cells: 64
- seeds: 3
- cases: baseline, translation_x_pos, translation_x_neg, rotation_z_pos
- leave-one-seed-out accuracy: 1.000
- within-case mean distance: 11.220
- cross-case mean distance: 26.686

Interpretation: the response families are not collapsing into one cloud. Within-case distances are materially smaller than cross-case distances, so the interface layer is already carrying condition-specific structure.

## 96-cell side check

- baseline: projected to baseline
- rotation_z_pos: projected to rotation_z_pos
- translation_x_pos: projected to translation_x_neg

Interpretation: baseline and rotation_z_pos transfer cleanly to the 96-cell side check, but translation_x_pos projects toward the 64-cell translation_x_neg centroid. This is not a small detail. It means the mechanism exists at 64 cells, but sign robustness under scale change is still unresolved.

## Minimal refactor applied

- `scripts/run_gravity.py` now exposes `--rng-seed` and `--record-every`, so cross-seed and denser response audits no longer need ad-hoc inline code.
- Added `scripts/run_stage1_interface_protocol.py` to generate the standard 64-cell panel and the optional 96-cell side check.
- Added `scripts/analyze_stage1_interface_protocol.py` to extract continuous interface features and evaluate a simple external decoder.

## Hard conclusion

The project should continue, but only under the new response-first definition. The old signed-readout objective is now demoted to a secondary regression target. The current failure mode is no longer ‘there is no usable signal’. The real failure mode is narrower: sign and scale robustness are still not trustworthy enough to declare the physical response layer mature.