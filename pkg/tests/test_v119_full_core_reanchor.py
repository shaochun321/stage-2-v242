from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'src'
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))


def test_core_tree_present() -> None:
    assert (ROOT / 'src/cell_sphere_core/__init__.py').exists()
    assert (ROOT / 'src/cell_sphere_core/analysis/interface_bundles.py').exists()
    assert (ROOT / 'src/cell_sphere_core/tissue/foam_network.py').exists()


def test_core_import_smoke() -> None:
    import cell_sphere_core  # type: ignore
    from cell_sphere_core.analysis import interface_bundles  # type: ignore
    assert cell_sphere_core is not None
    assert hasattr(interface_bundles, 'CHANNEL_NAMES')
    assert len(interface_bundles.CHANNEL_NAMES) >= 5


def test_analysis_json_claims_restored_core() -> None:
    data = json.loads((ROOT / 'stage1_full_core_reanchor_v119_analysis.json').read_text(encoding='utf-8'))
    assert data['status'] == 'full_core_base_restored_from_v115_with_v118_branch_chain_reanchored'
    assert all(data['core_presence'].values())
    assert all(data['branch_chain_presence'].values())


def test_compatibility_files_present() -> None:
    assert (ROOT / 'analyze_v71_phi_k_and_rk_cross_family_transfer.py').exists()
    assert (ROOT / 'reader_probe_snapshots_v98.py').exists()
    assert (ROOT / 'reader_runtime_emulator_v99.py').exists()


def test_root_navigation_files_present() -> None:
    assert (ROOT / 'START_HERE_STAGE1_v119.md').exists()
    assert (ROOT / 'PROJECT_STRUCTURE_AND_EXECUTION_LAYERS_STAGE1_v119.md').exists()


def test_no_legacy_ws_wrapper() -> None:
    assert not (ROOT / 'ws').exists()
