from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.analysis.quantitative_activation import (
    build_quantitative_activation_chain,
    summarize_activation_chains,
)

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "outputs" / "stage1_information_flow_probe_v148" / "stage1_information_flow_probe_v148.json"
OUTDIR = ROOT / "outputs" / "stage1_quantitative_activation_chain_v163"


def main() -> None:
    data = json.loads(SOURCE.read_text())
    chains = [build_quantitative_activation_chain(name, payload) for name, payload in data["cases"].items()]
    summary = summarize_activation_chains(chains)
    report = {
        "suite": "stage1_quantitative_activation_chain_v163",
        "source_probe": str(SOURCE.relative_to(ROOT)),
        "chains": chains,
        "summary": summary,
    }
    OUTDIR.mkdir(parents=True, exist_ok=True)
    (OUTDIR / "stage1_quantitative_activation_chain_report_v163.json").write_text(json.dumps(report, indent=2, ensure_ascii=False))
    (OUTDIR / "stage1_quantitative_activation_chain_summary_v163.json").write_text(json.dumps(summary, indent=2, ensure_ascii=False))
    md = ROOT / "STAGE1_QUANTITATIVE_ACTIVATION_CHAIN_PROTOTYPE_v163.md"
    md.write_text(
        "# Stage-1 Quantitative Activation Chain Prototype v163\n\n"
        "This prototype reframes Stage-1 as a bounded quantitative activation pipeline rather than an immediate semantic recovery task.\n\n"
        "## Working definition\n"
        "Activation is treated as a packet with: level, persistence, focus, and location-kind.\n"
        "The intent is not exact semantics, but enough retained activation for a downstream system to assign symbols later.\n\n"
        f"## Summary\n- cases_total: {summary['cases_total']}\n"
        f"- coarse_level_preserved_cases: {summary['coarse_level_preserved_cases']}\n"
        f"- coarse_persistence_preserved_cases: {summary['coarse_persistence_preserved_cases']}\n"
        f"- location_loss_pattern: {summary['location_loss_pattern']}\n"
    )
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
