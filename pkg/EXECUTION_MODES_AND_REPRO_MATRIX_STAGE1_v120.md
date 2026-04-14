# Execution modes and reproduction matrix (v120)

## Mode A: Full-core mode

Purpose:
- run or inspect `cell_sphere_core`
- execute historical/core tests
- work with interface bundles and original reader-side code

Canonical commands:
```bash
PYTHONPATH=src pytest -q tests
```

## Mode B: Frozen-ledger branch mode

Purpose:
- reproduce current branch-local audits
- inspect accepted bands, breakpoints, basin geometry, and local chart behavior
- avoid re-running the entire substrate when the audit target is chart-side attribution

Canonical commands:
```bash
python run_current_workspace_checks_v120.py
```

## Reproduction table

| Question | Mode | Why |
|---|---|---|
| Does the core repository still import and expose historical modules? | Full-core | Requires the body of the project |
| Do current branch audits reproduce their reported JSON and tests? | Frozen-ledger branch | Requires branch-local derived objects |
| Can this package stand in for the entire historical substrate evolution? | Neither fully | This package is a migration-ready working repository, not a perfect historical mirror |
| Can this package continue project construction in a new workspace? | Both together | That is the reason this v120 package exists |
