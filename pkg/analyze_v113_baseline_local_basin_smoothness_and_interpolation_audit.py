from __future__ import annotations
import json
from pathlib import Path
from reader_baseline_local_basin_smoothness_and_interpolation_v113 import load_analysis

if __name__ == '__main__':
    data = load_analysis()
    print(data['authoritative_reading'])
