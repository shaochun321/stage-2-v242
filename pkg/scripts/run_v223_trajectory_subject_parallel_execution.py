from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.semantic_chain_archive import build_semantic_chain_archive, record_semantic_chain_archive
from cell_sphere_core.stage2.semantic_family_surface import build_semantic_family_surface
from cell_sphere_core.stage2.simulator import Stage2BranchSimulator, sample_stimuli
from cell_sphere_core.stage2.substrate_db import record_stage2_run
from cell_sphere_core.stage2.trajectory_subject_record import build_trajectory_subject_record

OUTDIR = Path('outputs')


def main() -> None:
    simulator = Stage2BranchSimulator()
    OUTDIR.mkdir(parents=True, exist_ok=True)
    db_path = OUTDIR / 'v223_trajectory_subject_store.sqlite'
    cases = {}
    trajectory_subjects = {}
    archive = build_semantic_chain_archive()
    surface = build_semantic_family_surface()
    for name, stimulus in sample_stimuli().items():
        result = simulator.run(stimulus, steps=4, stimulus_name=name)
        record_stage2_run(db_path, name, result)
        subject = build_trajectory_subject_record(
            name,
            result['observed_metrics'],
            result['substrate_trace'],
            result['substrate_transition_trace'],
            result['information_chain_alignment'],
            result['semantic_standard_candidate'],
            result['trajectory_standard_binding'],
            archive,
            surface,
        )
        trajectory_subjects[name] = subject
        cases[name] = {
            'semantic_label': result['semantic_projection']['semantic_label'],
            'trajectory_subject_regime': subject['assessment']['regime'],
            'subject_clarity': subject['assessment']['subject_clarity'],
            'overlay_reification_risk': subject['assessment']['overlay_reification_risk'],
            'whole_trajectory_required': subject['assessment']['whole_trajectory_required'],
        }
    archive_db_path = OUTDIR / 'v223_semantic_chain_archive.sqlite'
    record_semantic_chain_archive(archive_db_path, archive)
    archive_json = OUTDIR / 'semantic_chain_archive_v223.json'
    archive_json.write_text(json.dumps(archive, indent=2, ensure_ascii=False), encoding='utf-8')
    surface_json = OUTDIR / 'semantic_family_surface_v223.json'
    surface_json.write_text(json.dumps(surface, indent=2, ensure_ascii=False), encoding='utf-8')
    subject_json = OUTDIR / 'trajectory_subject_record_v223.json'
    subject_json.write_text(json.dumps(trajectory_subjects, indent=2, ensure_ascii=False), encoding='utf-8')
    payload = {
        'version': 'v223',
        'db_path': str(db_path),
        'archive_db_path': str(archive_db_path),
        'archive_json_path': str(archive_json),
        'surface_json_path': str(surface_json),
        'subject_json_path': str(subject_json),
        'plain_language_overview': {
            'what_we_are_doing': '把整轨能量-信息主体明确记录下来；语义和符号只作为嵌入其上的可复现协议层。',
            'what_we_are_not_doing': '不把语义/符号直接升格为主体，也不把流型过早当成新的本体层。',
        },
        'archive_summary': archive['summary'],
        'family_surface_summary': surface['summary'],
        'cases': cases,
    }
    out = OUTDIR / 'stage2_trajectory_subject_summary_v223.json'
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(payload, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
