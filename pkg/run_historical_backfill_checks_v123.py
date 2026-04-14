from __future__ import annotations
import subprocess, sys
commands = [
    [sys.executable, '-m', 'pytest', '-q', 'tests/test_process_summary_atlas.py'],
    [sys.executable, '-m', 'pytest', '-q', 'tests/test_process_summary_translation_sign_source_audit.py'],
]
results = []
for cmd in commands:
    print('$', ' '.join(cmd))
    proc = subprocess.run(cmd)
    results.append({'cmd': cmd, 'returncode': proc.returncode})
print(results)
