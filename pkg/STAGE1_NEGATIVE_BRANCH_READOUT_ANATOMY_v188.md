# STAGE1 NEGATIVE BRANCH READOUT ANATOMY v188

## What this round does

v187 established that `rotation_z_neg` exhibits a seed-sensitive failure-layer flip under
`vestibular_rotation_tangential_gain_cut`:

- seed7 stayed **interface-first**
- seed8 became **readout-first**

v188 does not reopen the whole stack. It only decomposes the **negative-branch readout side** to answer:

1. Is the main readout weakness in `channelization`, `classification_margin`, or `shell_virtualization`?
2. Does that answer stay stable across seed7 and seed8?
3. Is there enough evidence to justify a bottom-structure rewrite now?

## Result

Across both seeds, the dominant readout subcomponent is:

- **classification_margin**

Mean readout drops under `vestibular_rotation_tangential_gain_cut`:

- `channelization`: modest
- `classification_margin`: strongest
- `shell_virtualization`: intermediate

This means the negative branch is not just “losing shells” in a generic way.
It is more specifically losing **readout discrimination margin** first.

## Engineering interpretation

Current best judgment:

- Do **not** rewrite the bottom structure first.
- Prioritize **negative-branch readout hardening**, especially classification margin robustness.
- Treat shell-role handling as secondary until margin hardening is tested.

## Why this matters

This narrows the repair surface again:

- v183-v184 answered **who is the direct driver**.
- v185-v186 answered **which branch and layer fail first**.
- v188 answers **which readout subcomponent is the most fragile inside the negative branch**.

That keeps the project out of the old “explain everything from the top” failure mode.
