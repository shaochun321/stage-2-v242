from __future__ import annotations

import json
import re
import sqlite3
from pathlib import Path
from typing import Any, Dict, List, Tuple

from .registries import load_semantic_chain_archive_registry

_VERSION_RE = re.compile(r"_v(\d+)\.json$")


def _project_root() -> Path:
    return Path(__file__).resolve().parents[3]


def _registry_dir() -> Path:
    return _project_root() / 'registry'


def _sorted_versions(prefix: str) -> List[Tuple[int, Path]]:
    rows: List[Tuple[int, Path]] = []
    for path in _registry_dir().glob(f'{prefix}_v*.json'):
        m = _VERSION_RE.search(path.name)
        if m:
            rows.append((int(m.group(1)), path))
    rows.sort(key=lambda pair: pair[0])
    return rows


def _family_spec() -> Dict[str, Tuple[str, str]]:
    return {
        'T_k': ('substrate_tk', 'substrates'),
        'O_k': ('origin_ok', 'objects'),
        'P_k': ('semantic_pk', 'programs'),
        'R_k': ('residual_rk', 'residuals'),
    }


def _target_field(entry: Dict[str, Any]) -> List[str]:
    if 'recursive_transfer_targets' in entry:
        return list(entry.get('recursive_transfer_targets', []))
    if 'transfer_targets' in entry:
        return list(entry.get('transfer_targets', []))
    return []


def _payload_brief(entry: Dict[str, Any]) -> Dict[str, Any]:
    brief: Dict[str, Any] = {}
    for key in (
        'name',
        'origin_layer',
        'semantic_goal',
        'residual_type',
        'trace_kind',
        'symptom_layer',
        'stage2_takeover_candidate',
        'stage2_receiver',
        'sampling_face',
    ):
        if key in entry:
            brief[key] = entry[key]
    return brief


def build_semantic_chain_archive() -> Dict[str, Any]:
    policy = load_semantic_chain_archive_registry()
    spec = _family_spec()
    entities: List[Dict[str, Any]] = []
    summary: Dict[str, Any] = {
        'active_count': {},
        'archived_count': {},
        'transition_ambiguity_count': 0,
        'underdetailed_count': 0,
        'disappearance_risk_count': 0,
    }

    for family, (prefix, list_key) in spec.items():
        versions = _sorted_versions(prefix)
        if not versions:
            summary['active_count'][family] = 0
            summary['archived_count'][family] = 0
            continue
        current_version = f'v{versions[-1][0]}'
        all_version_ids = [f'v{num}' for num, _ in versions]
        family_map: Dict[str, Dict[str, Any]] = {}
        for num, path in versions:
            payload = json.loads(path.read_text(encoding='utf-8'))
            for entry in payload.get(list_key, []):
                eid = entry['id']
                row = family_map.setdefault(
                    eid,
                    {
                        'semantic_family': family,
                        'entity_id': eid,
                        'versions_present': [],
                        'detailed_version_log': [],
                        'name_history': [],
                        'latest_transfer_targets': [],
                        'payload_key_union': set(),
                    },
                )
                version_name = f'v{num}'
                row['versions_present'].append(version_name)
                row['name_history'].append({'version': version_name, 'name': entry.get('name', eid)})
                row['detailed_version_log'].append(
                    {
                        'version': version_name,
                        'name': entry.get('name', eid),
                        'transfer_targets': _target_field(entry),
                        'payload_brief': _payload_brief(entry),
                    }
                )
                row['latest_transfer_targets'] = _target_field(entry)
                row['current_name'] = entry.get('name', eid)
                row['payload_key_union'].update(entry.keys())

        family_entities: List[Dict[str, Any]] = []
        for eid, row in sorted(family_map.items()):
            row['introduced_in'] = row['versions_present'][0]
            row['last_seen_in'] = row['versions_present'][-1]
            row['missing_between_first_and_last'] = [
                v for v in all_version_ids if row['introduced_in'] <= v <= row['last_seen_in'] and v not in row['versions_present']
            ]
            row['current_status'] = 'active' if row['last_seen_in'] == current_version else 'archived'
            row['payload_key_union'] = sorted(row['payload_key_union'])
            row['detail_level'] = 'detailed' if len(row['detailed_version_log']) >= 2 else 'minimal'
            row['transition_ambiguity'] = bool(row['missing_between_first_and_last'])
            row['disappearance_risk'] = row['current_status'] == 'archived' and not row['latest_transfer_targets']
            family_entities.append(row)

        entities.extend(family_entities)
        summary['active_count'][family] = sum(1 for row in family_entities if row['current_status'] == 'active')
        summary['archived_count'][family] = sum(1 for row in family_entities if row['current_status'] == 'archived')
        summary['transition_ambiguity_count'] += sum(1 for row in family_entities if row['transition_ambiguity'])
        summary['underdetailed_count'] += sum(1 for row in family_entities if row['detail_level'] != 'detailed')
        summary['disappearance_risk_count'] += sum(1 for row in family_entities if row['disappearance_risk'])

    total = max(1, len(entities))
    completeness_penalty = (
        summary['transition_ambiguity_count'] + summary['underdetailed_count'] + summary['disappearance_risk_count']
    ) / total
    summary['archive_completeness_score'] = round(max(0.0, 1.0 - completeness_penalty), 6)
    summary['plain_summary'] = '把 O_k / P_k / R_k / T_k 当成语义链条来留档，避免任何符号在版本推进里无痕消失。'
    return {'version': policy['version'], 'policy': policy, 'summary': summary, 'entities': entities}


def record_semantic_chain_archive(db_path: str | Path, archive: Dict[str, Any]) -> Path:
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    try:
        conn.executescript(
            '''
            CREATE TABLE IF NOT EXISTS archive_meta (
                version TEXT PRIMARY KEY,
                archive_completeness_score REAL,
                transition_ambiguity_count INTEGER,
                underdetailed_count INTEGER,
                disappearance_risk_count INTEGER,
                payload_json TEXT
            );
            CREATE TABLE IF NOT EXISTS archive_entities (
                semantic_family TEXT,
                entity_id TEXT,
                introduced_in TEXT,
                last_seen_in TEXT,
                current_status TEXT,
                current_name TEXT,
                versions_present_json TEXT,
                missing_between_json TEXT,
                latest_transfer_targets_json TEXT,
                detail_level TEXT,
                transition_ambiguity INTEGER,
                disappearance_risk INTEGER,
                payload_json TEXT,
                PRIMARY KEY (semantic_family, entity_id)
            );
            '''
        )
        summary = archive['summary']
        conn.execute(
            'INSERT OR REPLACE INTO archive_meta(version, archive_completeness_score, transition_ambiguity_count, underdetailed_count, disappearance_risk_count, payload_json) VALUES (?, ?, ?, ?, ?, ?)',
            (
                archive['version'],
                float(summary.get('archive_completeness_score', 0.0)),
                int(summary.get('transition_ambiguity_count', 0)),
                int(summary.get('underdetailed_count', 0)),
                int(summary.get('disappearance_risk_count', 0)),
                json.dumps(archive, ensure_ascii=False),
            ),
        )
        conn.executemany(
            'INSERT OR REPLACE INTO archive_entities(semantic_family, entity_id, introduced_in, last_seen_in, current_status, current_name, versions_present_json, missing_between_json, latest_transfer_targets_json, detail_level, transition_ambiguity, disappearance_risk, payload_json) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)',
            [
                (
                    row['semantic_family'],
                    row['entity_id'],
                    row['introduced_in'],
                    row['last_seen_in'],
                    row['current_status'],
                    row.get('current_name'),
                    json.dumps(row.get('versions_present', []), ensure_ascii=False),
                    json.dumps(row.get('missing_between_first_and_last', []), ensure_ascii=False),
                    json.dumps(row.get('latest_transfer_targets', []), ensure_ascii=False),
                    row.get('detail_level'),
                    1 if row.get('transition_ambiguity') else 0,
                    1 if row.get('disappearance_risk') else 0,
                    json.dumps(row, ensure_ascii=False),
                )
                for row in archive.get('entities', [])
            ],
        )
        conn.commit()
    finally:
        conn.close()
    return path
