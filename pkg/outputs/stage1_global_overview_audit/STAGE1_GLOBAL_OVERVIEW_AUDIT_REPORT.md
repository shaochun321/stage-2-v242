# Stage-1 global overview prototype audit

This audit does not replace the existing readout stack. It adds a parallel overview layer built from global bundle integrals and low-order angular moments, then tests whether a low-complexity overview-only readout can hold semantic equivalence across scale.

## Best overview feature sets selected on seen scales only

- gate keys: overview_polarity_dipole_norm_peak_abs, overview_translation_quad_xx_mean (seen-scale LOO=1.000)
- nontranslation keys: overview_event_energy_peak_abs (seen-scale LOO=1.000)
- sign keys: overview_translation_dipole_x_mean (seen-scale LOO=1.000)

## Full readout results

- seen-scale overall: 1.000
- seen-scale translation: 1.000
- N160 overall: 0.929
- N160 translation: 1.000

## Current interpretation

If this prototype holds useful accuracy with low-complexity overview variables, it supports the project hypothesis that a missing global overview layer is a real architectural gap. If it fails cleanly, that is still useful because it means the project cannot skip local/profile-specific handling so easily.
