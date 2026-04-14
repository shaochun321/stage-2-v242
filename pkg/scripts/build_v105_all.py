from pathlib import Path
from reader_baseline_competition_variants_stress_audit_v105 import write_outputs

base = Path('/mnt/data')
write_outputs(base)
print('build_v105_all: OK')
