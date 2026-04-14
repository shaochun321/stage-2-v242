# Operation Guide v164

## What v164 is doing
- Continue on the Stage-1 mainline side
- Expand the quantitative activation chain from 3 narrow probe cases to 5 baseline process stimuli
- Keep the work classified as a mainline implementation profile, not an audit-line expansion

## Minimal workflow
1. Use `scripts/run_process_calculator_protocol.py` to regenerate the five baseline process stimuli if needed.
2. Use `scripts/run_stage1_quantitative_activation_chain_v164.py` to build the v164 activation profile.
3. Read `outputs/stage1_quantitative_activation_chain_v164/stage1_quantitative_activation_chain_summary_v164.json` first.
4. Read `STAGE1_MAINLINE_IMPLEMENTATION_PROFILE_v164.md` for the plain-language interpretation.

## Interpretation rule
- `mechanical_sensor` and `process_state` are treated as body-native leaning stages
- `external_readout` and `interface_network` are treated as reader-reorganized stages
- This is a white-box implementation profile on the mainline side, not a new ontology layer
