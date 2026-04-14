# TRANSLATION SIGN SOURCE VERSION TRACE STAGE1 v124

## Earliest directly supported timeline

### V121
- translation-sign-source path still blocked by missing `outputs/process_summary_repeatability_r1`
- therefore semantic comparison is not yet possible

### V122
- blocker is mapped cleanly in the historical-output backfill audit
- still not a semantic result, because the source-audit path remains output-dependent

### V123
- repeatability and polarity calibration are regenerated successfully
- source-audit directory is generated too
- audit runs and returns:
  - `inferred_primary_source = undetermined`
  - contract failure: unable to isolate a dominant translation sign inversion source
- this is the **first directly supported version where semantic divergence is observable**

### V124
- the meaning of that result is formalized: this is a semantic split between historical and regenerated current-world audit results

## Important boundary

V124 does **not** prove the causal world first changed exactly at V123.
It proves only that **V123 is the first version where the split becomes directly auditable with the evidence now present in the workspace.**
