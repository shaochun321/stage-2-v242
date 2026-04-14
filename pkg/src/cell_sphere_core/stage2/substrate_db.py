from __future__ import annotations

import json
import sqlite3
from pathlib import Path
from typing import Any, Dict, Iterable


def init_substrate_db(db_path: str | Path) -> Path:
    path = Path(db_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)
    try:
        conn.executescript(
            '''
            CREATE TABLE IF NOT EXISTS runs (
                run_id TEXT PRIMARY KEY,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP,
                semantic_label TEXT,
                exception_status TEXT,
                freeze_recommended INTEGER,
                notes_json TEXT
            );
            CREATE TABLE IF NOT EXISTS substrate_trace (
                run_id TEXT,
                step_index INTEGER,
                sampled_fraction REAL,
                substrate_record_gap REAL,
                temporal_continuity REAL,
                state_information_mass REAL,
                exception_tag TEXT,
                payload_json TEXT
            );
            CREATE TABLE IF NOT EXISTS substrate_transition (
                run_id TEXT,
                source_step INTEGER,
                target_step INTEGER,
                information_retention_ratio REAL,
                information_leakage_ratio REAL,
                latent_remainder_ratio REAL,
                dominant_mode TEXT,
                payload_json TEXT
            );
            CREATE TABLE IF NOT EXISTS tk_exceptions (
                run_id TEXT,
                step_index INTEGER,
                exception_tag TEXT,
                exception_pressure REAL,
                status TEXT,
                handling TEXT,
                payload_json TEXT
            );
            CREATE TABLE IF NOT EXISTS meta_neural_runs (
                run_id TEXT PRIMARY KEY,
                projection TEXT,
                total_information_capacity REAL,
                capacity_margin REAL,
                mirror_pool_load_ratio REAL,
                recursive_weight_pressure REAL,
                pulse_inductance_match_score REAL,
                payload_json TEXT
            );
            CREATE TABLE IF NOT EXISTS information_chain_runs (
                run_id TEXT PRIMARY KEY,
                status TEXT,
                alignment_score REAL,
                incomplete_axes_json TEXT,
                payload_json TEXT
            );
            CREATE TABLE IF NOT EXISTS material_operator_runs (
                run_id TEXT PRIMARY KEY,
                projection TEXT,
                operator_alignment_score REAL,
                overdelegation_risk REAL,
                payload_json TEXT
            );
            CREATE TABLE IF NOT EXISTS information_chain_backfill_runs (
                run_id TEXT PRIMARY KEY,
                continuation_mode TEXT,
                task_count INTEGER,
                backfill_strength REAL,
                payload_json TEXT
            );
            CREATE TABLE IF NOT EXISTS sidecar_probe_runs (
                run_id TEXT PRIMARY KEY,
                expected_behavior TEXT,
                predicted_behavior TEXT,
                behavior_match_score REAL,
                masking_fragility REAL,
                payload_json TEXT
            );
            CREATE TABLE IF NOT EXISTS description_alignment_runs (
                run_id TEXT PRIMARY KEY,
                issue_board_label TEXT,
                promotion_lane TEXT,
                reader_audit_coverage REAL,
                payload_json TEXT
            );
            '''
        )
        conn.commit()
    finally:
        conn.close()
    return path


def _insert_many(conn: sqlite3.Connection, sql: str, rows: Iterable[tuple[Any, ...]]) -> None:
    conn.executemany(sql, list(rows))


def record_stage2_run(db_path: str | Path, run_id: str, result: Dict[str, Any]) -> Path:
    path = init_substrate_db(db_path)
    exception = result.get('tk_exception', {})
    conn = sqlite3.connect(path)
    try:
        conn.execute(
            'INSERT OR REPLACE INTO runs(run_id, semantic_label, exception_status, freeze_recommended, notes_json) VALUES (?, ?, ?, ?, ?)',
            (
                run_id,
                result.get('semantic_projection', {}).get('semantic_label'),
                exception.get('status'),
                1 if exception.get('freeze_recommended') else 0,
                json.dumps(result.get('layer_policy', {}), ensure_ascii=False),
            ),
        )
        _insert_many(
            conn,
            'INSERT INTO substrate_trace(run_id, step_index, sampled_fraction, substrate_record_gap, temporal_continuity, state_information_mass, exception_tag, payload_json) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
            [
                (
                    run_id,
                    int(entry['step_index']),
                    float(entry['sampled_fraction']),
                    float(entry['substrate_record_gap']),
                    float(entry['temporal_continuity']),
                    float(entry['state_information_mass']),
                    str(entry.get('tk_exception', {}).get('exception_tag', 'TK_NOMINAL')),
                    json.dumps(entry, ensure_ascii=False),
                )
                for entry in result.get('substrate_trace', [])
            ],
        )
        _insert_many(
            conn,
            'INSERT INTO substrate_transition(run_id, source_step, target_step, information_retention_ratio, information_leakage_ratio, latent_remainder_ratio, dominant_mode, payload_json) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
            [
                (
                    run_id,
                    int(entry['step_pair'][0]),
                    int(entry['step_pair'][1]),
                    float(entry['information_retention_ratio']),
                    float(entry['information_leakage_ratio']),
                    float(entry['latent_remainder_ratio']),
                    str(entry['dominant_mode']),
                    json.dumps(entry, ensure_ascii=False),
                )
                for entry in result.get('substrate_transition_trace', [])
            ],
        )
        _insert_many(
            conn,
            'INSERT INTO tk_exceptions(run_id, step_index, exception_tag, exception_pressure, status, handling, payload_json) VALUES (?, ?, ?, ?, ?, ?, ?)',
            [
                (
                    run_id,
                    int(entry['step_index']),
                    str(entry.get('tk_exception', {}).get('exception_tag', 'TK_NOMINAL')),
                    float(entry.get('tk_exception', {}).get('exception_pressure', 0.0)),
                    str(entry.get('tk_exception', {}).get('status', 'nominal')),
                    str(entry.get('tk_exception', {}).get('handling', 'normal_tk_tracking')),
                    json.dumps(entry.get('tk_exception', {}), ensure_ascii=False),
                )
                for entry in result.get('substrate_trace', [])
            ],
        )
        meta = result.get('meta_neural_system', {})
        if meta:
            conn.execute(
                'INSERT OR REPLACE INTO meta_neural_runs(run_id, projection, total_information_capacity, capacity_margin, mirror_pool_load_ratio, recursive_weight_pressure, pulse_inductance_match_score, payload_json) VALUES (?, ?, ?, ?, ?, ?, ?, ?)',
                (
                    run_id,
                    meta.get('meta_neural_projection'),
                    float(meta.get('total_information_capacity', 0.0)),
                    float(meta.get('capacity_margin', 0.0)),
                    float(meta.get('mirror_pool_load_ratio', 0.0)),
                    float(meta.get('recursive_weight_pressure', 0.0)),
                    float(meta.get('pulse_inductance_match_score', 0.0)),
                    json.dumps(meta, ensure_ascii=False),
                ),
            )
        info_chain = result.get('information_chain_alignment', {})
        if info_chain:
            conn.execute(
                'INSERT OR REPLACE INTO information_chain_runs(run_id, status, alignment_score, incomplete_axes_json, payload_json) VALUES (?, ?, ?, ?, ?)',
                (
                    run_id,
                    info_chain.get('status'),
                    float(info_chain.get('alignment_score', 0.0)),
                    json.dumps(info_chain.get('incomplete_axes', []), ensure_ascii=False),
                    json.dumps(info_chain, ensure_ascii=False),
                ),
            )
        operator = result.get('material_operator_carrier', {})
        if operator:
            conn.execute(
                'INSERT OR REPLACE INTO material_operator_runs(run_id, projection, operator_alignment_score, overdelegation_risk, payload_json) VALUES (?, ?, ?, ?, ?)',
                (
                    run_id,
                    operator.get('operator_projection'),
                    float(operator.get('operator_alignment_score', 0.0)),
                    float(operator.get('overdelegation_risk', 0.0)),
                    json.dumps(operator, ensure_ascii=False),
                ),
            )

        sidecar = result.get('sidecar_probe', {})
        if sidecar:
            behavior = sidecar.get('behavior_probe', {})
            masking = sidecar.get('masking_probe', {})
            conn.execute(
                'INSERT OR REPLACE INTO sidecar_probe_runs(run_id, expected_behavior, predicted_behavior, behavior_match_score, masking_fragility, payload_json) VALUES (?, ?, ?, ?, ?, ?)',
                (
                    run_id,
                    behavior.get('expected_behavior'),
                    behavior.get('predicted_behavior'),
                    float(behavior.get('semantic_behavior_match_score', 0.0)),
                    float(masking.get('fragility_score', 0.0)),
                    json.dumps(sidecar, ensure_ascii=False),
                ),
            )
        description_alignment = result.get('description_alignment', {})
        if description_alignment:
            conn.execute(
                'INSERT OR REPLACE INTO description_alignment_runs(run_id, issue_board_label, promotion_lane, reader_audit_coverage, payload_json) VALUES (?, ?, ?, ?, ?)',
                (
                    run_id,
                    description_alignment.get('issue_board_label'),
                    description_alignment.get('promotion_lane'),
                    float(description_alignment.get('reader_audit_coverage', 0.0)),
                    json.dumps(description_alignment, ensure_ascii=False),
                ),
            )

        backfill = result.get('information_chain_backfill', {})
        if backfill:
            conn.execute(
                'INSERT OR REPLACE INTO information_chain_backfill_runs(run_id, continuation_mode, task_count, backfill_strength, payload_json) VALUES (?, ?, ?, ?, ?)',
                (
                    run_id,
                    backfill.get('continuation_mode'),
                    int(backfill.get('task_count', 0)),
                    float(backfill.get('backfill_strength', 0.0)),
                    json.dumps(backfill, ensure_ascii=False),
                ),
            )
        conn.commit()
    finally:
        conn.close()
    return path
