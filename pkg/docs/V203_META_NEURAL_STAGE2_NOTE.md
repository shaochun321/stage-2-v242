# V203 Stage-2 Meta-Neural Preparation Note

This note records the v203 decision to begin building the Stage-2 meta-neural system while keeping the formal conceptual axes constrained to `T_k`, `O_k`, `P_k`, and `R_k`.

## Design constraints

- Do not create any new formal layer above `T_k`.
- Treat the meta-neural system as a Stage-2 implementation detail, not a new ontology.
- Keep `T_k` on exception-aware handling and allow local freeze when serial deepening pressure rises.
- Keep meta-neural polarity disabled for now.
- Keep memristive behavior deferred and not enabled.

## Chosen v203 minimal basis

- **Meta-neural cell body**: leaky inductive pulse integrator with refractory reset.
- **Meta-neural link**: static weighted delayed pulse link.
- **Meta-neural matrix**: diffusive reactive support matrix.
- **Mirror units**: bounded mirror pools attached to meta-neural units for capture and storage.

## Immediate target

The immediate target is not sensitivity differentiation or polarity. The target is to size the Stage-2 carrier so that its total information capacity can satisfy the effective unit information load projected from `T_k` or `O_k`.
