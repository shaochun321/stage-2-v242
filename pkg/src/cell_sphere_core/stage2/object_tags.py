from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class ObjectTagRecord:
    name: str
    layer_kind: str
    origin_sensitive: bool
    promotion_class: str
    default_boundary_action: str
    rationale: str

    def to_dict(self) -> dict[str, Any]:
        return {
            'name': self.name,
            'layer_kind': self.layer_kind,
            'origin_sensitive': self.origin_sensitive,
            'promotion_class': self.promotion_class,
            'default_boundary_action': self.default_boundary_action,
            'rationale': self.rationale,
        }


_TAGS = {
    'cell_position': ObjectTagRecord(
        name='cell_position',
        layer_kind='bottom_native',
        origin_sensitive=False,
        promotion_class='stage1_native_evidence',
        default_boundary_action='allow_native',
        rationale='absolute cell positions belong to the native substrate state rather than the projection chain',
    ),
    'cell_velocity': ObjectTagRecord(
        name='cell_velocity',
        layer_kind='bottom_native',
        origin_sensitive=False,
        promotion_class='stage1_native_evidence',
        default_boundary_action='allow_native',
        rationale='absolute velocities are native kinematic quantities before chart selection',
    ),
    'radial_band_membership': ObjectTagRecord(
        name='radial_band_membership',
        layer_kind='projection_defined',
        origin_sensitive=True,
        promotion_class='chart_only',
        default_boundary_action='label_projection_only',
        rationale='band membership depends on chart origin and should not be promoted as native substrate fact',
    ),
    'shell_membership': ObjectTagRecord(
        name='shell_membership',
        layer_kind='projection_defined',
        origin_sensitive=True,
        promotion_class='chart_only',
        default_boundary_action='label_projection_only',
        rationale='shell identity is induced by shell partitioning and origin choice',
    ),
    'dipole_ratio': ObjectTagRecord(
        name='dipole_ratio',
        layer_kind='protocol_constructed',
        origin_sensitive=True,
        promotion_class='derived_protocol_signal',
        default_boundary_action='allow_with_traceback',
        rationale='dipole ratio is a compressed multipole statistic of charted fields',
    ),
    'translation_channel': ObjectTagRecord(
        name='translation_channel',
        layer_kind='protocol_constructed',
        origin_sensitive=True,
        promotion_class='derived_protocol_signal',
        default_boundary_action='allow_with_traceback',
        rationale='translation channel is a readout-layer synthetic channel and should retain protocol lineage',
    ),
    'origin_family_center': ObjectTagRecord(
        name='origin_family_center',
        layer_kind='protocol_constructed',
        origin_sensitive=True,
        promotion_class='origin_state',
        default_boundary_action='hold_if_drifting',
        rationale='origin family center is itself a modeled observability object, not a native substrate primitive',
    ),
    'origin_alignment_gap': ObjectTagRecord(
        name='origin_alignment_gap',
        layer_kind='protocol_constructed',
        origin_sensitive=True,
        promotion_class='boundary_metric',
        default_boundary_action='ledger_if_large',
        rationale='alignment gap exists to detect chart-induced representation mismatch',
    ),
    'shell0_selective_depletion': ObjectTagRecord(
        name='shell0_selective_depletion',
        layer_kind='audit_adjudicated',
        origin_sensitive=True,
        promotion_class='boundary_object',
        default_boundary_action='ledger_placeholder',
        rationale='shell0 selective depletion is an audit-level named object that should remain explicitly tagged as adjudicated',
    ),
    'outer_shell_relocation': ObjectTagRecord(
        name='outer_shell_relocation',
        layer_kind='audit_adjudicated',
        origin_sensitive=True,
        promotion_class='boundary_object',
        default_boundary_action='ledger_placeholder',
        rationale='outer shell relocation is a shell-interface audit conclusion, not direct native substrate truth',
    ),
    'origin_gate_action': ObjectTagRecord(
        name='origin_gate_action',
        layer_kind='audit_adjudicated',
        origin_sensitive=True,
        promotion_class='governance_object',
        default_boundary_action='govern_stage2_promotion',
        rationale='gate action is a governance-layer decision about promotion, not a physical state variable',
    ),
}


_CASE_OBJECTS = {
    'baseline': ['translation_channel', 'origin_family_center', 'origin_alignment_gap', 'origin_gate_action'],
    'translation_x_pos': ['radial_band_membership', 'shell_membership', 'dipole_ratio', 'translation_channel', 'origin_family_center', 'origin_alignment_gap', 'outer_shell_relocation', 'origin_gate_action'],
    'translation_x_neg': ['radial_band_membership', 'shell_membership', 'dipole_ratio', 'translation_channel', 'origin_family_center', 'origin_alignment_gap', 'shell0_selective_depletion', 'outer_shell_relocation', 'origin_gate_action'],
}


def get_tag_record(name: str) -> ObjectTagRecord | None:
    return _TAGS.get(name)


def get_case_object_records(case_name: str) -> list[ObjectTagRecord]:
    keys = _CASE_OBJECTS.get(case_name, ['origin_gate_action'])
    return [_TAGS[k] for k in keys if k in _TAGS]


def build_boundary_register_for_case(case_name: str) -> dict[str, Any]:
    records = get_case_object_records(case_name)
    return {
        'case': case_name,
        'objects': [r.to_dict() for r in records],
        'layer_counts': _count_by(records, 'layer_kind'),
        'promotion_class_counts': _count_by(records, 'promotion_class'),
        'origin_sensitive_count': sum(int(r.origin_sensitive) for r in records),
    }


def annotate_gate_result_with_object_tags(stimulus_name: str, gate_payload: dict[str, Any]) -> dict[str, Any]:
    if stimulus_name.startswith('translation_x_neg'):
        case_name = 'translation_x_neg'
    elif stimulus_name.startswith('translation_x_pos'):
        case_name = 'translation_x_pos'
    else:
        case_name = 'baseline'
    register = build_boundary_register_for_case(case_name)
    return {
        **gate_payload,
        'object_boundary_register': register,
    }


def _count_by(records: list[ObjectTagRecord], attr: str) -> dict[str, int]:
    out: dict[str, int] = {}
    for record in records:
        key = str(getattr(record, attr))
        out[key] = out.get(key, 0) + 1
    return out
