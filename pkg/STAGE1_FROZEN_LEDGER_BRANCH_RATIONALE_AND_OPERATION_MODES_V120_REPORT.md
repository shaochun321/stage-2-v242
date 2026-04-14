# Stage 1 frozen-ledger branch rationale and operation modes — v120 report

## Executive summary

v120 formalizes the coexistence of two execution modes in one migration-ready workspace:
- a full-core mode preserving the body of the project, and
- a frozen-ledger branch mode for controlled chart/reader audits.

The key correction is conceptual and operational: frozen-ledger branch work is permitted, but only as a derived audit branch that does not replace the core repository.

## Main result

The workspace now supports:
- importing `cell_sphere_core`,
- collecting the historical/core test tree,
- reproducing the current v116-v119 branch-local audit chain,
- and explaining why branch-local reproduction can be legitimate without pretending it is a full substrate rerun.
