import json
from pathlib import Path
base = Path('/mnt/data')
path = base / 'stage1_baseline_competition_gate_decoupling_micro_branch_v104_analysis.json'
data = json.loads(path.read_text())
print(data['authoritative_reading'])
