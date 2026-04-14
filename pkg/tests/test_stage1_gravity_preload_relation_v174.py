import json
from pathlib import Path

def test_v174_summary_exists_and_has_working_conclusion():
    p = Path('/mnt/data/stage1_gravity_preload_relation_summary_v174.json')
    assert p.exists()
    data = json.loads(p.read_text(encoding='utf-8'))
    assert data['gravity_relation_assessment']['supports_gravity_preload_background'] is True
    assert data['gravity_relation_assessment']['supports_gravity_as_primary_reader_driver'] is False
