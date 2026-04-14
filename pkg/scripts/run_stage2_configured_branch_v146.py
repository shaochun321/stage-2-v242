#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path

from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli

OUTPUT_DIR = Path("outputs/stage2_configured_branch_v146")
DEFAULT_CONFIG = Path("stage2_branch/configs/stage2_default_config_v146.json")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default=str(DEFAULT_CONFIG))
    parser.add_argument("--steps", type=int, default=5)
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    results = {}
    for name, stimulus in sample_stimuli().items():
        simulator = Stage2BranchSimulator(config_path=args.config)
        results[name] = simulator.run(stimulus, steps=args.steps)
    config_name = Path(args.config).stem
    output_path = OUTPUT_DIR / f"{config_name}_results.json"
    output_path.write_text(json.dumps(results, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "config": args.config, "output": str(output_path)}, indent=2))


if __name__ == "__main__":
    main()
