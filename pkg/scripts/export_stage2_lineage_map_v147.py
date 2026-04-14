#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.config import load_stage2_config

OUTPUT_DIR = Path("outputs/stage2_lineage_v147")
DEFAULT_CONFIG = Path("stage2_branch/configs/stage2_default_config_v146.json")


def main() -> None:
    config = load_stage2_config(DEFAULT_CONFIG)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    lineage = {
        "cells": [],
        "regions": config.get("region_lineage", {}),
    }
    for entry in config["cells"]:
        lineage["cells"].append(
            {
                "name": entry["name"],
                "kind": entry["kind"],
                "region": entry["region"],
                "lineage": entry.get("lineage", {}),
            }
        )
    output_path = OUTPUT_DIR / "stage2_lineage_map_v147.json"
    output_path.write_text(json.dumps(lineage, indent=2), encoding="utf-8")
    print(json.dumps({"status": "ok", "output": str(output_path)}, indent=2))


if __name__ == "__main__":
    main()
