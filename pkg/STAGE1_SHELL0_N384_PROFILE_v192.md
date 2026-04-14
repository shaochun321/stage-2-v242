# STAGE1 SHELL0 N384 PROFILE v192

## Purpose
Use **384 cells** as the primary scale and inspect the `translation_x_pos / translation_x_neg` branches for **seed 7 / seed 8** to locate where the shell0 problem first becomes a shell-indexed object.

## What was actually run
- scale: `num_cells=384`
- cases: `translation_x_pos`, `translation_x_neg`
- seeds: `7`, `8`
- pipeline: `sensor_trace -> motion_state/process_state -> readout -> interface_network -> mirror_shell_interface`

## Headline
At n=384, outer-band mechanical peaks remain outer-band, process/readout remain translation-like, readout introduces virtual shells, and mirror-shell/interface exposes real shell-indexed shell0-vs-outer polarity partition.

## Core quantitative findings
- cases total: `4`
- all runs reached `max_shell_index = 3`: `True`
- all runs had outer-band force peak (`band 3`): `True`
- all runs had outer-band sag peak (`band 3`): `True`
- mean shell0 axial flux: `0.163969`
- mean outer-shell axial flux: `0.126095`
- shell0 axial dominance gap: `0.037874`
- shell0-vs-outer x-balance opposition mean: `0.585151`
- mixed process case count: `1`
- mixed readout case count: `1`

## Per-case table
| seed | case | process active classes | readout active classes | shell0 axial | outer axial | shell0 x-balance | outer x-balance | shell0-outer opposition |
|---|---|---|---|---:|---:|---:|---:|---:|
| seed7 | translation_x_pos | translation,translation,translation,translation,translation | translation,translation,translation,translation,translation | 0.1701 | 0.1285 | 0.4931 | -0.0806 | 0.5736 |
| seed7 | translation_x_neg | translation,translation,translation,translation,translation | translation,translation,translation,translation,translation | 0.1681 | 0.1266 | -0.4910 | 0.0873 | 0.5783 |
| seed8 | translation_x_pos | mixed,translation,translation,translation,translation | mixed,translation,translation,translation,translation | 0.1553 | 0.1228 | 0.5026 | -0.0592 | 0.5619 |
| seed8 | translation_x_neg | translation,translation,translation,translation,translation | translation,translation,translation,translation,translation | 0.1624 | 0.1265 | -0.5048 | 0.1220 | 0.6268 |

## Interpretation
1. **Mechanical peaks stay outer-band** at n=384. The strongest active `band_force_density` and `band_sag` both remain in band 3, so shell0 is **not** being directly produced as a bottom-layer “force peak”.
2. **Process/readout still stay translation-like** in almost all active frames. Only `seed8 / translation_x_pos` shows one mixed frame before returning to translation.
3. **Readout is the first layer that names shells**, but these are still virtual role shells (`shell_0_reference`, `shell_1_translation`, `shell_2_rotation`, `shell_3_transition`).
4. **Mirror-shell/interface is the first layer that exposes a measured shell-indexed split**: shell0 keeps the strongest axial flux, while shell0 and outer shell carry opposite x-balance signs.
5. The shell0 problem at n=384 therefore looks less like “bottom layer collapsed into shell0” and more like: **outer-band mechanical drive -> translation-like process/readout -> shell-indexed polarity partition in shell-interface**.

## Stopline use
This v192 result is intended to keep the project out of infinite upstream digging:
- it confirms **384** as the relevant shell0-sensitive scale;
- it localizes the first strong shell-indexed split to the **mirror-shell/interface** layer;
- it does **not** yet justify rewriting the bottom physical generator.
