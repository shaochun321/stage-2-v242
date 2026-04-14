# STAGE1_CONCEPT_MODULE_TAG_MAP_v125_R2

This file gives a practical answer to one question:
**when a new problem appears, which idea and which code region does it most likely touch?**

## Fast tags

### `[PHYSICAL-SUBSTRATE]`
Meaning:
- matter-first body
- cell sphere / foam mesh / force dynamics

Primary modules:
- `src/cell_sphere_core/engine/main_loop.py`
- `src/cell_sphere_core/aggregate/seed.py`
- `src/cell_sphere_core/aggregate/neighbors.py`
- `src/cell_sphere_core/tissue/foam_network.py`
- `src/cell_sphere_core/mechanics/forces_external.py`
- `src/cell_sphere_core/mechanics/forces_internal.py`

### `[PROCESS-STATE]`
Meaning:
- structured response exists
- stability / transition / dominant axis features

Primary modules:
- `src/cell_sphere_core/analysis/process_state.py`
- `src/cell_sphere_core/analysis/metrics.py`
- `src/cell_sphere_core/analysis/scoring.py`

### `[LOW-COMPLEXITY-READOUT]`
Meaning:
- low-complexity recoverability
- current `Phi_main`-side operational readout

Primary modules:
- `src/cell_sphere_core/analysis/readout.py`
- `src/cell_sphere_core/analysis/process_calculator.py`
- `scripts/run_process_calculator_protocol.py`

### `[INTERFACE-BUNDLES]`
Meaning:
- interface bundles as structured measurement surfaces

Primary modules:
- `src/cell_sphere_core/analysis/interface_bundles.py`
- `src/cell_sphere_core/sensing/mechanical_interface.py`

### `[MULTI-SHELL-NETWORK]`
Meaning:
- shell/sector organization
- topology, spectra, temporal spread, family groupings

Primary modules:
- `src/cell_sphere_core/analysis/interface_network.py`
- `src/cell_sphere_core/analysis/interface_lineages.py`
- `src/cell_sphere_core/analysis/interface_spectra.py`
- `src/cell_sphere_core/analysis/interface_temporal.py`
- `src/cell_sphere_core/analysis/interface_topology.py`

### `[MIRROR-SHELL]`
Meaning:
- mirrored shell mode recovery
- directional partition / shell strength / dominant mode

Primary modules:
- `src/cell_sphere_core/analysis/mirror_shell_interface.py`
- `scripts/run_mirror_shell_interface_protocol.py`

### `[OBSERVABILITY-ATLAS]`
Meaning:
- `O_k`-side atlas / anchor / origin / handoff questions

Primary modules:
- `src/cell_sphere_core/analysis/mirror_channel_atlas.py`
- `src/cell_sphere_core/analysis/process_summary_atlas.py`
- `scripts/run_mirror_channel_atlas_protocol.py`

### `[RESIDUAL-AUDIT]`
Meaning:
- `R_k`-side residual, miss, maturity, support-boundary classification

Primary modules:
- `src/cell_sphere_core/analysis/phase_r.py`
- `src/cell_sphere_core/analysis/phase_r1.py`
- `src/cell_sphere_core/analysis/phase_r2.py`
- `src/cell_sphere_core/analysis/phase_r3.py`
- `src/cell_sphere_core/analysis/phase_r4.py`
- `src/cell_sphere_core/analysis/phase_r5.py`
- `scripts/run_phase_r_protocol.py`

### `[CURRENT-V125-DIVERGENCE]`
Meaning:
- why v125 currently fronts semantic divergence instead of only mainline health

Primary modules:
- `run_current_workspace_checks_v125.py`
- `analyze_v125_translation_sign_source_evidence_field_divergence_audit.py`
- `validate_v125_outputs.py`

### `[CORE-VS-BRANCH-GOVERNANCE]`
Meaning:
- mainline vs audit vs branch boundaries

Primary documents:
- `PHILOSOPHY_AND_DEFINITIONS_STAGE1_v120.md`
- `PROJECT_STRUCTURE_AND_EXECUTION_LAYERS_STAGE1_v125.md`
- `PROJECT_HANDOFF_STAGE1_v125.md`
- `DECISION_LOG_AND_ROUTE_CHANGES_STAGE1_v125.md`
- `STAGE1_THREE_TRACK_GOVERNANCE_v125_R2.md`

### `[STAGE2-BRANCH]`
Meaning:
- multi-region physical computation expansion
- new metacell types and couplings

Primary modules:
- `src/cell_sphere_core/cells/state.py`
- `src/cell_sphere_core/tissue/material_profiles.py`
- `src/cell_sphere_core/aggregate/topology.py`
- `src/cell_sphere_core/tissue/foam_network.py`
- `src/cell_sphere_core/sensing/mechanical_interface.py`
- `STAGE2_PHYSICAL_COMPUTATION_FEASIBILITY_v125_R2.md`

## Risk labels

The following modules stay in the mainline but should always carry a risk label in discussions:

- `[MAINLINE-RISK] src/cell_sphere_core/analysis/interface_network.py`
- `[MAINLINE-RISK] src/cell_sphere_core/analysis/mirror_shell_interface.py`
- `[MAINLINE-RISK] src/cell_sphere_core/analysis/mirror_channel_atlas.py`

## Practical use

When a new problem appears, do this in order:

1. ask which tag fits the symptom best
2. inspect the listed primary modules first
3. only then decide whether the issue is mainline, audit, governance, or Stage-2
4. do not let a later audit symptom automatically rewrite the mainline ontology
