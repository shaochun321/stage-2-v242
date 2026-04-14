from __future__ import annotations
import subprocess, sys
COMMANDS = [
    [sys.executable, 'validate_v122_outputs.py'],
    [sys.executable, 'validate_v123_outputs.py'],
    [sys.executable, 'run_current_workspace_checks_v122.py'],
    [sys.executable, 'analyze_v123_historical_output_backfill_execution_audit.py'],
]
for cmd in COMMANDS:
    print('$', ' '.join(cmd))
    subprocess.run(cmd, check=True)
print('current workspace checks: OK')
