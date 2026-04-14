# Decision Log and Route Changes — Stage 1 v119

## New route decision
- stop extending the trimmed v118 root as if it were a full project base
- restore the full-core workspace using v115 as the main base
- cross-check against v88
- reattach the active v116-v118 branch chain on the restored root

## Rejected path
- continuing to add branch-only reports on top of a root that no longer carried `cell_sphere_core` honestly


## v120 route change

- Reclassify v116-v119 branch work as **frozen-ledger branch audits**, not as replacements for the full-core repository.
- Preserve `src/cell_sphere_core/`, `scripts/`, and `tests/` as non-negotiable migration content.
- Add explicit two-mode execution guidance to avoid future workspace drift.
