import json
from pathlib import Path
print(json.loads(Path('/mnt/data/stage1_baseline_local_basin_asymmetry_audit_v111_analysis.json').read_text())['authoritative_reading'])
