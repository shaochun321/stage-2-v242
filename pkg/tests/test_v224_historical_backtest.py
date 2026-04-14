from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.historical_backtest import build_historical_backtest
from cell_sphere_core.stage2.registries import registry_snapshot


def test_v224_registry_snapshot_has_historical_backtest() -> None:
    snap = registry_snapshot()
    assert snap['origin']['version'] == 'v224'
    assert snap['historical_backtest']['version'] == 'v224'


def test_v224_historical_backtest_identifies_active_hard_case() -> None:
    payload = build_historical_backtest(steps=4)
    assert payload['version'] == 'v224'
    hard = payload['cases']['H003']
    assert hard['stimulus_name'] == 'translation_x_neg_shell0_placeholder'
    assert hard['status'] == 'active_backtest_target'
    assert 'required_backfill::bottom' in hard['open_blockers']


def test_v224_build_script_writes_outputs(tmp_path: Path, monkeypatch) -> None:
    import scripts.run_v224_historical_backtest_parallel_execution as build

    monkeypatch.setattr(build, 'OUTDIR', tmp_path)
    build.main()
    payload = json.loads((tmp_path / 'stage2_historical_backtest_summary_v224.json').read_text(encoding='utf-8'))
    assert payload['version'] == 'v224'
    assert (tmp_path / 'v224_historical_backtest_store.sqlite').exists()
