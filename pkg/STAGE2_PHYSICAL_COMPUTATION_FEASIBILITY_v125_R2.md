# STAGE2_PHYSICAL_COMPUTATION_FEASIBILITY_v125_R2

## Direct answer

Yes — a Stage-2 branch can remain a **physical computation system**, instead of collapsing into a purely symbolic or post-hoc audit stack.

The workable interpretation is:

- Stage-1 proves that the cell sphere body can produce structured, recoverable responses.
- Stage-2 extends that physical substrate into a **multi-region, multi-cell-type, multi-timescale system**.
- `R_k / Phi_k / O_k` should be reintroduced as **structure**, **coupling**, and **observability layers**, not just as external semantic verdicts.

## Recommended structural reinterpretation

### `O_k`
Treat `O_k` as an **observability layer**:
- region-level sensing windows
- channel aggregation objects
- body-tied interface atlases
- local or hierarchical measurement surfaces

Likely code anchors:
- `src/cell_sphere_core/sensing/mechanical_interface.py`
- `src/cell_sphere_core/analysis/interface_bundles.py`
- `src/cell_sphere_core/analysis/mirror_channel_atlas.py`
- `src/cell_sphere_core/analysis/process_summary_atlas.py`

### `Phi_k`
Treat `Phi_k` as a **structured transformation / relay layer**:
- region-to-region relay
- shell-to-shell handoff
- transformation families tied to actual couplings
- low-complexity structured readout paths that can still be audited

Likely code anchors:
- `src/cell_sphere_core/analysis/readout.py`
- `src/cell_sphere_core/analysis/process_calculator.py`
- `src/cell_sphere_core/analysis/interface_lineages.py`
- `src/cell_sphere_core/analysis/interface_topology.py`

### `R_k`
Treat `R_k` as a **residual / mismatch routing layer**:
- support-boundary mismatch carriers
- local conflict or miss accumulators
- routing or gating of unresolved differences
- region-level maturity diagnostics

Likely code anchors:
- `src/cell_sphere_core/analysis/phase_r.py`
- `src/cell_sphere_core/analysis/phase_r1.py`
- `src/cell_sphere_core/analysis/phase_r2.py`
- `src/cell_sphere_core/analysis/phase_r3.py`
- `src/cell_sphere_core/analysis/phase_r4.py`
- `src/cell_sphere_core/analysis/phase_r5.py`

## What would make it like a multi-region neural system

The key is **not** to imitate neurons cosmetically. The key is to introduce new physical structure:

1. multiple metacell classes with different local state variables
2. explicit intra-region and inter-region edge classes
3. region-specific material or damping profiles
4. local observability fields tied to body state
5. structured relay and residual pathways
6. eventually a bounded action or consequence loop

## Where to implement it

### New metacell structure
- `src/cell_sphere_core/cells/state.py`
- `src/cell_sphere_core/tissue/material_profiles.py`

### New link classes / graph structure
- `src/cell_sphere_core/aggregate/neighbors.py`
- `src/cell_sphere_core/aggregate/topology.py`
- `src/cell_sphere_core/tissue/foam_network.py`
- `src/cell_sphere_core/mechanics/forces_internal.py`

### Region-level sensing / observability
- `src/cell_sphere_core/sensing/mechanical_interface.py`
- `src/cell_sphere_core/analysis/interface_bundles.py`
- `src/cell_sphere_core/analysis/interface_network.py`

### Structured relay / mode recovery
- `src/cell_sphere_core/analysis/readout.py`
- `src/cell_sphere_core/analysis/process_calculator.py`
- `src/cell_sphere_core/analysis/mirror_shell_interface.py`
- `src/cell_sphere_core/analysis/mirror_channel_atlas.py`

## Discipline

This is only viable if Stage-2 stays a **parallel branch**.
It should not be allowed to retroactively redefine the Stage-1 success criterion.
