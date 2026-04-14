#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli


OUTPUT_DIR = Path("outputs/stage2_branch_smoke_v145")


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    results = {}
    for name, stimulus in sample_stimuli().items():
        simulator = Stage2BranchSimulator()
        results[name] = simulator.run(stimulus, steps=5)
    output_path = OUTPUT_DIR / "stage2_branch_smoke_v145_results.json"
    output_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "output": str(output_path), "cases": list(results)}, indent=2))


if __name__ == "__main__":
    main()
