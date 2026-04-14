from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "outputs" / "stage1_quantitative_activation_chain_v164" / "stage1_quantitative_activation_chain_report_v164.json"
SUMMARY = ROOT / "outputs" / "stage1_quantitative_activation_chain_v164" / "stage1_quantitative_activation_chain_summary_v164.json"


def test_v164_report_exists_and_covers_five_cases() -> None:
    assert REPORT.exists()
    data = json.loads(REPORT.read_text())
    assert data["suite"] == "stage1_quantitative_activation_chain_v164"
    assert len(data["chains"]) == 5
    for chain in data["chains"]:
        assert len(chain["packets"]) == 4
        assert chain["summary"]["reader_reorganization_boundary"] == "external_readout"


def test_v164_summary_marks_reader_reorganization() -> None:
    summary = json.loads(SUMMARY.read_text())
    assert summary["cases_total"] == 5
    assert summary["reader_reorganized_cases"] == 5
    assert "mechanical_sensor/process_state" in summary["body_native_to_reader_boundary"]
