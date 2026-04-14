# Stage-1 Global Overview Temporal Candidate

## Verdict
`candidate_not_promoted`

## Fixed candidate
- gate keys: ['temporal_translation_dipole_norm_peak_abs', 'temporal_translation_energy_peak_abs', 'temporal_rotation_energy_peak_abs']
- nontranslation key: ['temporal_rotation_energy_peak_abs']
- sign key: ['temporal_translation_x_at_translation_peak']

## Result on richer-profile N160 panel
- overall: `0.900`
- translation: `1.000`

## Interpretation
- Temporal global overview fixes the early-sharp translation sign failures that motivated this branch.
- But it introduces a new failure mode: baseline leaks into the translation branch.
- Therefore time-aware overview alone is not a sufficient replacement for the current overview candidate.
- The next cleaner step is not “more timing features”, but a field-decomposition style overview layer (HHD-lite / divergence-vs-circulation split).

## Errors
- seed 7 `baseline`: true `baseline`, predicted `translation_x_neg` (stage-1 `translation`)
- seed 8 `baseline`: true `baseline`, predicted `translation_x_pos` (stage-1 `translation`)
