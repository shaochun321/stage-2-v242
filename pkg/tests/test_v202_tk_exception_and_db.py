from __future__ import annotations

import json
import sqlite3
from pathlib import Path

from src.cell_sphere_core.stage2.registries import registry_snapshot
from src.cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from src.cell_sphere_core.stage2.substrate_db import record_stage2_run


def test_v202_registries_include_layer_policy_and_tk_exception():
    snap = registry_snapshot()
    assert snap['substrate']['version'] == 'v202'
    assert snap['origin']['version'] == 'v202'
    assert snap['semantic']['version'] == 'v202'
    assert snap['residual']['version'] == 'v202'
    assert snap['layer_policy']['status'] == 'frozen_above_tk'
    assert snap['tk_exception']['exceptions'][0]['id'] == 'TX001'


def test_v202_simulator_outputs_tk_exception_and_db(tmp_path: Path):
    sim = Stage2BranchSimulator()
    stimulus = sample_stimuli()['translation_x_neg_shell0_placeholder']
    result = sim.run(stimulus, steps=4)
    assert 'layer_policy' in result
    assert 'tk_exception' in result
    assert 'substrate_transition_trace' in result
    assert result['layer_policy']['upper_layers_status'] == 'frozen_above_tk'
    assert result['tk_exception']['exception_tag'].startswith('TK_')
    assert all('tk_exception' in row for row in result['substrate_trace'])
    db_path = tmp_path / 'tk.sqlite'
    record_stage2_run(db_path, 'case_a', result)
    conn = sqlite3.connect(db_path)
    try:
        run_count = conn.execute('select count(*) from runs').fetchone()[0]
        trace_count = conn.execute('select count(*) from substrate_trace').fetchone()[0]
        exc_count = conn.execute('select count(*) from tk_exceptions').fetchone()[0]
    finally:
        conn.close()
    assert run_count == 1
    assert trace_count == 4
    assert exc_count == 4
