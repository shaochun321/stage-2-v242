# Project handoff — Stage 1 v120

## Status

v120 is a **structure-and-rationale consolidation release**.
It does not replace v119 full-core reanchor. It clarifies how the full-core repository and frozen-ledger branch are allowed to coexist in one migration-ready workspace.

## What changed

- Added an explicit frozen-ledger branch rationale.
- Added a two-mode execution matrix.
- Added a stronger root entrypoint.
- Kept the full-core repository intact.
- Kept v116-v119 branch audits intact.
- Added a v120 workspace check script.

## What did not change

- No new basin geometry claim beyond v119.
- No new substrate theorem.
- No claim that frozen-ledger mode replaces the full-core body.

## Current recommendation

Use this v120 package as the new migration root for future workspaces.
