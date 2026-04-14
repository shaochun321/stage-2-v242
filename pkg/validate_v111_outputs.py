import json
from pathlib import Path
base=Path('/mnt/data')
req=['STAGE1_BASELINE_LOCAL_BASIN_ASYMMETRY_AUDIT_V111_REPORT.md','stage1_baseline_local_basin_asymmetry_audit_v111_analysis.json','PROJECT_HANDOFF_STAGE1_v111.md','MANIFEST_v111.json','BASELINE_LOCAL_BASIN_GEOMETRY_MATHEMATICAL_NOTE_STAGE1_v111.md']
missing=[x for x in req if not (base/x).exists()]
assert not missing, missing
obj=json.loads((base/'stage1_baseline_local_basin_asymmetry_audit_v111_analysis.json').read_text())
a=obj['local_basin_asymmetry_audit']
assert abs(a['center_shift']-0.27)<1e-9
assert a['mirror_symmetric_within_tolerance'] is True
assert a['max_inner_pair_asymmetry_l1']==0.0
print('validate_v111_outputs: OK')
