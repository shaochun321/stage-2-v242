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


def main() -> None:
    root = _root()
    out = root / 'stage1_translation_sign_source_evidence_field_divergence_audit_v125_analysis.json'
    payload = json.loads(out.read_text(encoding='utf-8'))
    print(json.dumps(payload['authoritative_reading'], indent=2))

if __name__ == '__main__':
    main()
