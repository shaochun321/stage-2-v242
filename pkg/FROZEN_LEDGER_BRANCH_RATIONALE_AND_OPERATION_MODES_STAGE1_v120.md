# Frozen-ledger branch rationale and operation modes (v120)

## Position

This project now explicitly supports **two execution modes** under a single full-core workspace:

1. **Full-core mode**
   - Use `cell_sphere_core`, interface bundles, historical scripts, and historical tests.
   - Use when the goal is to exercise the original system substrate, regenerate responses, or audit compatibility against core behavior.
2. **Frozen-ledger branch mode**
   - Use frozen branch analysis objects and derived readers for local geometry, basin, or chart-level audits.
   - Use when the goal is to isolate reader/chart evolution while holding previously generated response ledgers fixed.

The branch mode is not narrated as a replacement for the core. It is an **isolation chamber** for auditing chart/reader changes under controlled, fixed ledgers.

## Why frozen-ledger mode is allowed

Frozen-ledger mode is allowed for one narrow reason: it isolates the partial derivative of the observer/chart side from reintroduced substrate variability. If the response ledger changes at the same time as the chart, audit conclusions become attribution-ambiguous.

This means frozen-ledger mode is justified when the question is of the form:
- What is the current accepted band?
- Where are the breakpoints?
- Does midpoint or quarter-step probing preserve the same local object?
- Are support-exit changes caused by chart/reader modifications rather than a regenerated substrate?

It is not justified for claims of:
- full system regeneration,
- substrate capacity,
- hardware realism,
- unrestricted generalization,
- complete project reproduction from first principles.

## Hard boundary

Frozen-ledger branch mode must always be narrated as:
- derived,
- branch-local,
- observed-slice only,
- subordinate to the full-core repository.

It must never be narrated as the full project body.

## Operational rule

When creating future migration packages:
- Always keep `src/cell_sphere_core/`, `scripts/`, and `tests/` in the workspace.
- Add branch-local readers and audits on top of the core repository.
- Provide one explicit root entrypoint explaining the two modes and their commands.
- Keep branch tests separate from core tests.
