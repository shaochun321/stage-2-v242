# Stage-1 Activation Transport Profile v165

This profile extends the v164 mainline implementation profile by splitting quantitative activation into more physical transport items.

## What is tracked
- amplitude: peak active deviation over inactive baseline
- persistence: fraction of active window above half-peak
- support: how broadly activation is distributed at that stage
- recovery: how strongly the stage relaxes after deactivation
- transport_efficiency: amplitude carried from the previous stage

## Main conclusion
- cases_total: 5
- amplitude_preserved_cases: 5
- persistence_preserved_cases: 2
- support_preserved_cases: 5
- reader_reorganized_cases: 5
- preserved_items: amplitude, persistence
- lossy_or_rewritten_items: support, location_kind
- chain_statement: body-native activation is best preserved as amplitude/persistence; support and location are compressed then reorganized upstream of external_readout
