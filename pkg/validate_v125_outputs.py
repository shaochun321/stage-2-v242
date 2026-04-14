from __future__ import annotations
from pathlib import Path
import json

def _root() -> Path:
    here = Path(__file__).resolve().parent
    if (here / 'outputs').exists():
        return here
    fallback = Path('/mnt/data')
    if (fallback / 'outputs').exists():
        return fallback
    return here


REQUIRED = [
    'STAGE1_TRANSLATION_SIGN_SOURCE_EVIDENCE_FIELD_DIVERGENCE_AUDIT_V125_REPORT.md',
    'stage1_translation_sign_source_evidence_field_divergence_audit_v125_analysis.json',
    'TRANSLATION_SIGN_SOURCE_EVIDENCE_FIELD_DIVERGENCE_EXPLANATION_STAGE1_v125.md',
    'TRANSLATION_SIGN_SOURCE_EVIDENCE_FIELD_DIVERGENCE_MATHEMATICAL_NOTE_STAGE1_v125.md',
    'TRANSLATION_SIGN_SOURCE_EVIDENCE_FIELD_DIVERGENCE_TRACE_STAGE1_v125.json',
    'PROJECT_HANDOFF_STAGE1_v125.md',
    'START_HERE_STAGE1_v125.md',
    'PROJECT_STRUCTURE_AND_EXECUTION_LAYERS_STAGE1_v125.md',
    'WORKSPACE_MIGRATION_AND_LOCAL_REPRO_GUIDE_STAGE1_v125.md',
    'OUTPUT_FILE_TABLE_v125_BILINGUAL.md',
    'MANIFEST_v125.json',
]

def main() -> None:
    root = _root()
    missing = [name for name in REQUIRED if not (root / name).exists()]
    if missing:
        raise SystemExit('Missing: ' + ', '.join(missing))
    analysis = json.loads((root / 'stage1_translation_sign_source_evidence_field_divergence_audit_v125_analysis.json').read_text(encoding='utf-8'))
    assert analysis['authoritative_reading']['divergence_kind'] == 'preserved_shell_shift_with_collapsed_family_inversion'
    print('OK')

if __name__ == '__main__':
    main()
