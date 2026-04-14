# STAGE1 Translation-Sign-Source Evidence-Field Divergence Audit v125

## Status

This audit answers a narrower question than v124: not merely whether the historical source-audit meaning diverged, but **which evidence field first stopped supporting the old causal reading**.

## Cold conclusion

The historical reading `outer_shell_dominance_change` no longer fails because shell evidence disappeared. It fails because the field `family_wide_inversion_detected` has collapsed to `false` while `outer_shell_shift_detected` remains `true`.

That is, the old source rule dies on the **inversion side**, not on the **shell-shift side**.

## Historical expectation

The historical test `tests/test_process_summary_translation_sign_source_audit.py` expected:

- `contracts.passed == True`
- `inferred_primary_source == "outer_shell_dominance_change"`
- `family_wide_inversion_detected == True`
- `outer_shell_shift_detected == True`

## Current regenerated result

The regenerated current-world audit returns:

- `contracts.passed == False`
- `inferred_primary_source == "undetermined"`
- `family_wide_inversion_detected == false`
- `outer_shell_shift_detected == true`
- `axis_drift_detected == false`
- `active_mode_drift_detected == false`

## Field-by-field read

- `family_wide_inversion_detected`: **diverged**
- `outer_shell_shift_detected`: **preserved**
- `axis_drift_detected`: not asserted historically and currently false
- `active_mode_drift_detected`: not asserted historically and currently false

## Quantitative summary

- seeds audited: 2
- seeds with family-wide inversion: 0
- seeds with outer-shell shift across both translation cases: 1
- seeds with axis drift: 0
- seeds with active-mode drift: 0

## Why the old inference dies

The source-analysis code only emits `outer_shell_dominance_change` when both conditions hold:

1. `family_wide_inversion_detected == True`
2. `outer_shell_shift_detected == True`

In the regenerated current world, condition (2) still holds, but condition (1) does not. Therefore the rule does not fire, and the result falls back to `undetermined`.

## Interpretation

This means the semantic split is now more localized than v124 stated:

- not a missing-directory problem
- not an axis-drift problem
- not an active-mode-drift problem
- specifically an **evidence-field collapse of family-wide inversion under preserved shell-shift evidence**

## Earliest auditable manifestation

The earliest version that can be honestly cited as the first auditable manifestation remains **v123**. v125 does not move the change-point earlier; it only localizes the mechanism of divergence more precisely.
