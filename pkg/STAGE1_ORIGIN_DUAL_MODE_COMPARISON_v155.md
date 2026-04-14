# STAGE1_ORIGIN_DUAL_MODE_COMPARISON_v155

This protocol compares two origin definitions on the same chain: `inner_anchor_center` and `global_centroid`. Everything else stays fixed: seed, scale, stimulus, dt, envelope settings.

## Main result

Changing origin does not act like a harmless display shift. It perturbs the geometric decomposition upstream, then propagates into readout channels and shell centroids downstream. In several cases it is strong enough to flip the active-window process/readout class from `translation` to `rotation`.

## Case table

- scale=55 seed_7 translation_x_pos: origin_shift=0.0079, process rotation -> rotation, readout rotation -> rotation, interface translation -> translation, translation_delta=-0.0769, centroid_delta=0.0125, alignment_gap_delta=-0.0876.
- scale=55 seed_7 translation_x_neg: origin_shift=0.0071, process translation -> rotation, readout translation -> rotation, interface translation -> rotation, translation_delta=-0.0944, centroid_delta=0.0356, alignment_gap_delta=-0.1432.
- scale=55 seed_8 translation_x_pos: origin_shift=0.0030, process rotation -> rotation, readout translation -> rotation, interface translation -> translation, translation_delta=0.0006, centroid_delta=0.0484, alignment_gap_delta=-0.0215.
- scale=55 seed_8 translation_x_neg: origin_shift=0.0142, process translation -> mixed, readout translation -> rotation, interface translation -> translation, translation_delta=-0.0751, centroid_delta=0.1411, alignment_gap_delta=-0.1661.
- scale=384 seed_7 translation_x_pos: origin_shift=0.0106, process translation -> rotation, readout translation -> rotation, interface translation -> translation, translation_delta=-0.0923, centroid_delta=0.1391, alignment_gap_delta=-0.3657.
- scale=384 seed_7 translation_x_neg: origin_shift=0.0130, process translation -> rotation, readout translation -> rotation, interface translation -> translation, translation_delta=-0.1035, centroid_delta=0.1720, alignment_gap_delta=-0.4168.
- scale=384 seed_8 translation_x_pos: origin_shift=0.0095, process translation -> rotation, readout translation -> rotation, interface translation -> translation, translation_delta=-0.0585, centroid_delta=0.0585, alignment_gap_delta=-0.2034.
- scale=384 seed_8 translation_x_neg: origin_shift=0.0129, process translation -> rotation, readout translation -> translation, interface translation -> translation, translation_delta=-0.0654, centroid_delta=0.0528, alignment_gap_delta=-0.2081.

## Interpretation

- At 55 cells, the origin choice can already change the active-window process/readout verdict for translation cases, especially `translation_x_neg`.
- At 384 cells, the interface verdict stays more stable than process/readout, but the upstream class still flips in many cases and shell centroids shift substantially. This means the larger regime is not origin-invariant; it is only more interface-stable.
- Therefore origin is part of the chain semantics. Once origin changes, radial projection, band attribution, shell centroid, and channel balance all change together.