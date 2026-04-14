# Unified split package manifest R12A

This split keeps the engineering baseline intact while moving the heaviest historical outputs into separate archives.

## Core package
- Includes source, scripts, tests, docs, governance files, stage2 branch, small/medium outputs, and unified validation summaries.
- Excludes the four heaviest historical output directories listed below.

## Separated heavy historical output archives
1. outputs/process_summary_repeatability_r1
2. outputs/mirror_temporal_bundle_protocol_r2
3. outputs/mirror_shell_interface_protocol_stage1_r2
4. outputs/process_calculator_protocol_stage1_r2

## Reason
The combined unified package slightly exceeds common download limits. Splitting these historical outputs keeps the core engineering package comfortably below the limit while preserving access to every output.
