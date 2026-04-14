from pathlib import Path
from reader_baseline_competition_variants_stress_audit_v105 import write_outputs, build_analysis

base = Path('/mnt/data')
write_outputs(base)
print(build_analysis()['authoritative_reading'])
