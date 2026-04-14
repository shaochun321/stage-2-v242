import json
from pathlib import Path
base = Path('/mnt/data')
path = base / 'stage1_baseline_semantic_separator_tightening_branch_v103_analysis.json'
data = json.loads(path.read_text())
print(data['authoritative_reading'])
