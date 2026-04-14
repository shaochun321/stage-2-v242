from __future__ import annotations
from pathlib import Path
import json
from reader_baseline_outer_cliff_probing_v109 import get_trace

base = Path('/mnt/data')
trace = get_trace()
analysis = json.loads((base / 'stage1_baseline_outer_cliff_probing_audit_v109_analysis.json').read_text()) if (base / 'stage1_baseline_outer_cliff_probing_audit_v109_analysis.json').exists() else None
print('branch:', trace['branch_name'])
print('accepted band:', trace['frozen_reference_band']['accepted_band_from_v108'])
if analysis:
    print('status:', analysis['status'])
    print('reading:', analysis['authoritative_reading'])
