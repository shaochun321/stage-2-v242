# PROJECT_STRUCTURE_AND_EXECUTION_LAYERS_STAGE1_v121

## Layer 1: full-core layer

This layer includes the actual `cell_sphere_core` source tree, historical scripts, and historical tests.
Its job is to preserve the real project body:

- `src/cell_sphere_core/...`
- `scripts/...`
- `tests/...`
- historical `outputs/...`

## Layer 2: frozen-ledger branch layer

This layer contains the derived observed-slice reader/chart audits from v116 onward.
It is allowed, but is explicitly subordinate to the full-core layer.

## Layer 3: audit and migration layer

This layer contains handoff docs, manifests, local reproduction guides, and current workspace check scripts.

## v121 refinement

v121 adds one more explicit guarantee:

- the package is not only structurally full-core again,
- it now also records what was **actually executed** from the full-core side,
- and what was only **collected / classified / localized**.

So the execution claims are now split into:

1. **collectable historical suite**,
2. **representative full-core execution verified**,
3. **current branch chain runnable**.
