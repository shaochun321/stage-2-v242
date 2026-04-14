# STAGE1 TRANSLATION SIGN SOURCE SEMANTIC DIVERGENCE AUDIT V124 REPORT

## Bottom line

The split is **not** that "the test still cannot run".
The split is that the historical translation-sign-source audit **can now run**, but under regenerated current full-core conditions it no longer reproduces the historical causal reading `outer_shell_dominance_change` and instead returns `undetermined`.

That means the project is no longer facing a filesystem problem here. It is facing a **semantic divergence between two audit worlds**.

## What divergence means here

In plain terms:

- historical expectation: the audit should identify a dominant source `outer_shell_dominance_change`
- current regenerated result: the same audit path runs, but cannot isolate that dominant source and returns `undetermined`

So "divergence" means:

> the same protocol, on the regenerated current full-core world, no longer yields the same semantic conclusion that the historical world encoded.

## How the project got here

1. The historical source-audit expectation lived downstream of a repeatability output tree that was not continuously preserved in later migration-focused packages.
2. V119-V121 re-anchored the full-core workspace, restoring code and making the historical path structurally runnable again.
3. V122 mapped the blocker cleanly: `outputs/process_summary_repeatability_r1` was missing, so the source-audit could not yet be used as evidence of semantic change.
4. V123 regenerated:
   - `process_summary_repeatability_r1`
   - `process_summary_family_polarity_calibration_r1`
   - `process_summary_translation_sign_source_audit_r1`
5. Once regenerated, the source-audit no longer failed for missing directories. It failed because the inferred source was `undetermined`, not `outer_shell_dominance_change`.

## Version trace

- **V121**: blocked by missing output tree
- **V122**: blocker mapped cleanly, still not auditable semantically
- **V123**: first direct observation of semantic non-reproduction
- **V124**: semantic divergence named explicitly and separated from filesystem failure

## What can be claimed honestly

We **can** say:
- the earliest auditable manifestation of the split is **V123**
- the split is real at the semantic level, not just at the file level

We **cannot** say honestly:
- the exact hidden earlier version where the causal world first changed

Why not?
Because this specific audit path was not continuously executed across every intermediate version. The earliest version where the split becomes observable with current evidence is V123.

## Why this matters

If this distinction is not written down, future migrations will flatten two very different situations into one:

- missing historical outputs
- regenerated outputs that no longer imply the same historical semantic claim

V124 exists to prevent that collapse.
