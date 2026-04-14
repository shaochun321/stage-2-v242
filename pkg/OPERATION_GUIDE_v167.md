# Operation Guide v167

## What v167 is

v167 extends the Stage-1 mainline implementation profile by adding an
**activation propagation chain map**.

It does **not** add a new system layer.
It does **not** expand the audit stack.
It does **not** change Stage-2 gate logic.

It only clarifies how the dominant activation component evolves across:

- `mechanical_sensor`
- `process_state`
- `external_readout`
- `interface_network`

## Main files

- `STAGE1_ACTIVATION_PROPAGATION_CHAIN_MAP_v167.md`
- `outputs/stage1_activation_propagation_chain_v167/stage1_activation_propagation_chain_report_v167.json`
- `outputs/stage1_activation_propagation_chain_v167/stage1_activation_propagation_chain_summary_v167.json`

## Run

```bash
PYTHONPATH=src python scripts/run_stage1_activation_propagation_chain_v167.py
```

## Test

```bash
PYTHONPATH=src pytest -q tests/test_stage1_activation_propagation_chain_v167.py
```

## What to read first

1. `STAGE1_ACTIVATION_COMPONENT_PROFILE_v166.md`
2. `STAGE1_ACTIVATION_PROPAGATION_CHAIN_MAP_v167.md`
3. `outputs/stage1_activation_propagation_chain_v167/stage1_activation_propagation_chain_summary_v167.json`
