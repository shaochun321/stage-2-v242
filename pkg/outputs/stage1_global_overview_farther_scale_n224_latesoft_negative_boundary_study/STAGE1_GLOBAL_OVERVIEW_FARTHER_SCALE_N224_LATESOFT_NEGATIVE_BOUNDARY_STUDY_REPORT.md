# Stage-1 farther-scale N224 late-soft negative-translation boundary study

This study asks a narrow question: does the unique `N224 / seed 9 / translation_x_neg_late_soft -> baseline` residual admit a **clean seen-scale-only boundary restoration** inside the current five-key gate family?

## Selection discipline
- audit only; no new threshold selection
- no target-scale tuning
- no new farther-scale veto family
- use the v30 residual-audit outputs as the factual source of the residual geometry

## Support features checked against seen `translation_x_neg_late_soft` support
- ['overview_translation_energy_peak_abs', 'overview_translation_quad_xx_mean', 'overview_event_energy_peak_abs', 'temporal_agg_rotation_mid_to_late_peak_ratio', 'overview_translation_dipole_x_mean']

## Result
- residual gate margin at N224: `0.098254`
- comparison gate margin at N192: `-1.753483`
- number of checked support features outside seen support at N224: `5` / `5`
- sign remains coherent toward `translation_x_neg`: `True`
- clean boundary restoration inside current gate family: `False`

## Support comparison
- `overview_translation_energy_peak_abs`
  - seen range: `[0.305771, 0.857212]`
  - N192 value: `0.572978` (inside_seen_support)
  - N224 residual value: `0.251964` (below_seen_min)
  - N224 support margin: `-0.053807`
  - N192 -> N224 delta: `-0.321014`
- `overview_translation_quad_xx_mean`
  - seen range: `[0.526289, 1.174637]`
  - N192 value: `0.904995` (inside_seen_support)
  - N224 residual value: `0.387782` (below_seen_min)
  - N224 support margin: `-0.138506`
  - N192 -> N224 delta: `-0.517212`
- `overview_event_energy_peak_abs`
  - seen range: `[0.606468, 1.684299]`
  - N192 value: `0.939133` (inside_seen_support)
  - N224 residual value: `0.516483` (below_seen_min)
  - N224 support margin: `-0.089985`
  - N192 -> N224 delta: `-0.422650`
- `temporal_agg_rotation_mid_to_late_peak_ratio`
  - seen range: `[0.289779, 1.252141]`
  - N192 value: `0.580260` (inside_seen_support)
  - N224 residual value: `1.812979` (above_seen_max)
  - N224 support margin: `0.560839`
  - N192 -> N224 delta: `1.232720`
- `overview_translation_dipole_x_mean`
  - seen range: `[0.270735, 0.623073]`
  - N192 value: `0.384578` (inside_seen_support)
  - N224 residual value: `0.200455` (below_seen_min)
  - N224 support margin: `-0.070280`
  - N192 -> N224 delta: `-0.184123`

## Sign persistence
- N192 neg/pos sign-distance ratio: `0.004217`
- N224 residual neg/pos sign-distance ratio: `0.095803`
- Reading: the residual is still sign-coherent toward `translation_x_neg`; the failure happens before the sign branch is reached.

## Interpretation
- The residual is not a rotation-leak event and not a sign collapse.
- It exits seen `translation_x_neg_late_soft` support on multiple gate axes at once.
- Therefore a clean seen-scale-only repair **inside the current five-key gate family** is not supported by evidence.
- The next honest branch is to test a **sign-aware gate fallback** or a **richer temporal/trace gate basis**, rather than invent another farther-scale veto.

## Mainline impact
- keep the overview-first mainline unchanged
- keep the current farther-scale separator unchanged
- do not promote another patch-style farther-scale rule yet
- next authoritative task: sign-aware gate-fallback study for the N224 late-soft negative residual
