
from pathlib import Path
import json
from reader_baseline_competition_variants_stress_audit_v105 import build_analysis

base = Path('/mnt/data')
analysis = build_analysis()
(base / 'stage1_baseline_competition_variants_stress_audit_v105_analysis.json').write_text(json.dumps(analysis, indent=2, ensure_ascii=False) + '
', encoding='utf-8')
(base / 'BASELINE_COMPETITION_VARIANTS_STRESS_TRACE_STAGE1_v105.json').write_text(json.dumps({'protocol': analysis['protocol'], 'variants': analysis['nearby_competition_variants_stress_audit']['variants'], 'summary': analysis['nearby_competition_variants_stress_audit']['summary']}, indent=2, ensure_ascii=False) + '
', encoding='utf-8')
print(analysis['authoritative_reading'])
