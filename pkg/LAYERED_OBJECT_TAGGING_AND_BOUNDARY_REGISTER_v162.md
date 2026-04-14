# Layered Object Tagging and Boundary Register v162

This iteration formalizes the previously discussed distinction between:
- bottom_native
- projection_defined
- protocol_constructed
- audit_adjudicated

and attaches an orthogonal `origin_sensitive` label. The goal is not to ban upper-layer-defined objects, but to keep them explicitly labeled so they are not mistaken for native substrate facts.

Default interpretation rules:
- `bottom_native`: may serve as native Stage-1 evidence.
- `projection_defined`: must stay chart-aware and origin-aware.
- `protocol_constructed`: may support Stage-2 blueprinting but should preserve construction lineage.
- `audit_adjudicated`: should default to placeholder-ledger or governance use unless separately re-grounded.
