# STAGE1_THREE_TRACK_GOVERNANCE_v125_R2

## Purpose

This file turns the current project interpretation into an enforceable workspace rule:

1. **Mainline** = cell sphere as a Stage-1 physical computation system.
2. **Audit line** = R_k / Phi_k / O_k and related maturity or boundary instruments.
3. **Stage-2 line** = parallel sandbox only.

The key discipline is simple:
**audit cannot overwrite the mainline; Stage-2 cannot retroactively redefine Stage-1.**

## Fixed anchors

- `v62` = comparator
- `v97` = boundary
- `v125` = current runnable full-core workspace

These anchors should not be silently rewritten.

## Mainline required items

- `src/cell_sphere_core/engine/main_loop.py`
- `src/cell_sphere_core/analysis/process_state.py`
- `src/cell_sphere_core/analysis/readout.py`
- `src/cell_sphere_core/analysis/interface_bundles.py`
- `src/cell_sphere_core/analysis/interface_lineages.py`
- `src/cell_sphere_core/analysis/interface_spectra.py`
- `src/cell_sphere_core/analysis/interface_temporal.py`
- `src/cell_sphere_core/analysis/interface_topology.py`
- `src/cell_sphere_core/analysis/process_calculator.py`
- `src/cell_sphere_core/analysis/interface_network.py`
- `src/cell_sphere_core/analysis/mirror_shell_interface.py`
- `src/cell_sphere_core/analysis/mirror_channel_atlas.py`
- `scripts/run_process_calculator_protocol.py`
- `scripts/run_mirror_shell_interface_protocol.py`

## Mainline risk modules

These remain part of the mainline, but must be treated as intervention-risk modules:

- `src/cell_sphere_core/analysis/interface_network.py`
- `src/cell_sphere_core/analysis/mirror_shell_interface.py`
- `src/cell_sphere_core/analysis/mirror_channel_atlas.py`

## Audit line

The audit line includes:

- `run_current_workspace_checks_v125.py`
- `analyze_v125_translation_sign_source_evidence_field_divergence_audit.py`
- `validate_v125_outputs.py`
- `test_v125_translation_sign_source_evidence_field_divergence_audit.py`
- `src/cell_sphere_core/analysis/phase_r*.py`
- `src/cell_sphere_core/analysis/process_summary_atlas.py`
- `scripts/run_phase_r_protocol.py`
- `scripts/run_mirror_channel_atlas_protocol.py`
- residual / canonicalization / appendix document families

Audit is allowed to:

- label maturity
- classify residuals or misses
- describe support or projection boundaries
- describe where historical semantics no longer regenerate cleanly

Audit is **not** allowed to:

- declare the Stage-1 mainline invalid by default
- become the only definition of workspace health
- block Stage-2 forever just because more audit depth is still possible

## Stage-1 sufficiency judgment

Current judgment:

- Stage-1 is **strong enough to be the only primary line**.
- Stage-1 is **strong enough to enter a closure phase**.
- Stage-1 is **not yet phrased as fully closed**, because governance boundaries still need enforcement.

## Stage-2 minimal entry definition

Stage-2 may open only if all of the following are respected:

1. `v125` stays the current runnable full-core workspace.
2. `v62` remains the comparator.
3. `v97` remains the boundary document.
4. audit stays an instrument, not a steering wheel.
5. Stage-2 has a **positive new task**, not just more Stage-1 doubt.

## Operational entry points

- Mainline checks: `run_stage1_mainline_checks_v125_r2.py`
- Audit checks: `run_stage1_audit_checks_v125_r2.py`
- Integrated build: `run_stage1_three_track_build_v125_r2.py`
