from __future__ import annotations
from pathlib import Path
import json
BASE = Path('.') if Path('stage1_historical_output_backfill_execution_audit_v123_analysis.json').exists() else Path('/mnt/data')
analysis = json.loads((BASE/'stage1_historical_output_backfill_execution_audit_v123_analysis.json').read_text())
print(analysis['authoritative_reading'])
