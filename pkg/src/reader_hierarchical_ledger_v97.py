from __future__ import annotations

from dataclasses import dataclass, asdict
from typing import Any, Dict, List


@dataclass(frozen=True)
class StorageTierSpec:
    tier_id: str
    display_name: str
    retention: str
    payload_rule: str
    role: str
    allowed_payload_examples: List[str]
    forbidden_payload_examples: List[str]


@dataclass(frozen=True)
class LedgerLevelSpec:
    level_id: str
    display_name: str
    internal: bool
    storage_tier: str
    role_in_reader: str
    stores: List[str]
    allowed_self_supervision: List[str]
    forbidden_items: List[str]
    note: str


@dataclass(frozen=True)
class ObjectPressure:
    object_id: str
    classification: str
    dominant_problem: str
    full_branch_phi_cover_ratio: float
    full_branch_semantic_error_ratio: float
    full_branch_support_exit_ratio: float
    carried_boundary: Dict[str, float]
    required_levels: List[str]
    required_storage_tiers: List[str]
    cold_reading: str


@dataclass(frozen=True)
class RealityBindingStep:
    step_id: str
    display_name: str
    inside_reader: bool
    action: str
    emitted_object: str
    failure_if: List[str]


class HierarchicalReaderLedgerPlan:
    def __init__(
        self,
        storage_tiers: List[StorageTierSpec],
        levels: List[LedgerLevelSpec],
        allowed_internal_losses: List[str],
        forbidden_internal_losses: List[str],
        reality_binding_path: List[RealityBindingStep],
        object_pressures: List[ObjectPressure],
    ) -> None:
        self.storage_tiers = {tier.tier_id: tier for tier in storage_tiers}
        self.levels = {level.level_id: level for level in levels}
        self.allowed_internal_losses = list(allowed_internal_losses)
        self.forbidden_internal_losses = list(forbidden_internal_losses)
        self.reality_binding_path = list(reality_binding_path)
        self.object_pressures = {obj.object_id: obj for obj in object_pressures}

    def validate_internal_payloads(self, payload_names: List[str]) -> List[str]:
        forbidden: List[str] = []
        forbidden_pool = set()
        for level in self.levels.values():
            if level.internal:
                forbidden_pool.update(level.forbidden_items)
        for payload in payload_names:
            if payload in forbidden_pool:
                forbidden.append(payload)
        return forbidden

    def validate_internal_losses(self, loss_names: List[str]) -> List[str]:
        return [name for name in loss_names if name in self.forbidden_internal_losses]

    def to_dict(self) -> Dict[str, Any]:
        return {
            'storage_tiers': [asdict(tier) for tier in self.storage_tiers.values()],
            'levels': [asdict(level) for level in self.levels.values()],
            'allowed_internal_losses': self.allowed_internal_losses,
            'forbidden_internal_losses': self.forbidden_internal_losses,
            'reality_binding_path': [asdict(step) for step in self.reality_binding_path],
            'object_pressures': [asdict(obj) for obj in self.object_pressures.values()],
        }


def build_default_storage_tiers() -> List[StorageTierSpec]:
    return [
        StorageTierSpec(
            tier_id='T0_ephemeral_ring_buffer',
            display_name='Ephemeral Ring Buffer',
            retention='very_short_horizon',
            payload_rule='raw-like event packets may exist only transiently and may not be promoted into semantic truth by themselves',
            role='retain immediate event evidence long enough for charting and continuity checks',
            allowed_payload_examples=['sparse event packet', 'local polarity burst', 'short window edge trace'],
            forbidden_payload_examples=['target labels', 'manual threshold patches', 'opaque high-capacity embeddings'],
        ),
        StorageTierSpec(
            tier_id='T1_working_chart_state',
            display_name='Working Chart State',
            retention='short_to_medium_horizon',
            payload_rule='chart coordinates, state summaries and local continuity states are allowed if tied to auditable fields',
            role='maintain chart-bound working state for reader dynamics',
            allowed_payload_examples=['chart coordinate tuple', 'support continuity state', 'origin-binding state'],
            forbidden_payload_examples=['dataset curation metadata', 'human label names', 'external evaluator reward'],
        ),
        StorageTierSpec(
            tier_id='T2_persistent_case_ledger',
            display_name='Persistent Case Ledger',
            retention='long_horizon',
            payload_rule='store non-intuitive R_k / Phi_k as structured tuples, not as forced pictures or symbolic slogans',
            role='preserve auditable case-level boundary facts across time',
            allowed_payload_examples=['phi-cover tuple', 'support-exit tuple', 'semantic-miss tuple', 'cross-level anchor id'],
            forbidden_payload_examples=['raw full frames', 'task-bound label reward', 'post-hoc patched score'],
        ),
        StorageTierSpec(
            tier_id='T3_anchor_atlas',
            display_name='Anchor Atlas',
            retention='versioned_persistent',
            payload_rule='store only cross-case anchors and externally auditable bindings',
            role='connect internal ledgers to stable cross-case and external-world references',
            allowed_payload_examples=['anchor table', 'probe registry', 'external binding record'],
            forbidden_payload_examples=['hidden manual overrides', 'silent target retuning'],
        ),
    ]


def build_default_levels() -> List[LedgerLevelSpec]:
    return [
        LedgerLevelSpec(
            level_id='L0_measurement_event',
            display_name='Measurement/Event Layer',
            internal=True,
            storage_tier='T0_ephemeral_ring_buffer',
            role_in_reader='transduce physical change into sparse local event evidence',
            stores=['event packet', 'local polarity change', 'measurement confidence'],
            allowed_self_supervision=['next-event consistency', 'sensor stability drift'],
            forbidden_items=['target labels', 'external evaluator reward', 'opaque deep embedding'],
            note='This layer is where seeing begins physically, but not yet semantically.',
        ),
        LedgerLevelSpec(
            level_id='L1_chart_state',
            display_name='Chart/State Layer',
            internal=True,
            storage_tier='T1_working_chart_state',
            role_in_reader='bind events into charted state and short-horizon continuity',
            stores=['chart coordinate tuple', 'state memory trace', 'continuity buffer'],
            allowed_self_supervision=['cross-window consistency', 'anchor stability drift', 'support continuity'],
            forbidden_items=['human label names', 'dataset curation metadata', 'manual target thresholds'],
            note='This is the minimal place where a proto-neural reader may carry state without claiming a full neural system.',
        ),
        LedgerLevelSpec(
            level_id='L2_support_boundary_ledger',
            display_name='Support-Boundary Ledger',
            internal=True,
            storage_tier='T2_persistent_case_ledger',
            role_in_reader='record whether a case remains inside transferred support or exits it',
            stores=['support-exit tuple', 'cover tuple', 'branch comparison tuple'],
            allowed_self_supervision=['support continuity violation', 'branch agreement pressure'],
            forbidden_items=['task-bound reward', 'silent relabel patch', 'external hyperparameter search'],
            note='Most non-intuitive R_k survives here as structured boundary tuples.',
        ),
        LedgerLevelSpec(
            level_id='L3_semantic_probe_ledger',
            display_name='Semantic-Probe Ledger',
            internal=True,
            storage_tier='T2_persistent_case_ledger',
            role_in_reader='hold narrow probe-facing semantic separators without swallowing governance or labels',
            stores=['semantic-miss tuple', 'separator state', 'probe score tuple'],
            allowed_self_supervision=['cross-level agreement', 'semantic separator drift'],
            forbidden_items=['label-binding ontology', 'opaque black-box rescuer', 'manual score sculpture'],
            note='Baseline pressure forces this level to exist; it must stay narrow and auditable.',
        ),
        LedgerLevelSpec(
            level_id='L4_external_reality_binding',
            display_name='External Reality Binding Layer',
            internal=False,
            storage_tier='T3_anchor_atlas',
            role_in_reader='bind internal ledgers to external probes, actions and physical-world consequence records',
            stores=['probe registry', 'physical action record', 'external consequence audit'],
            allowed_self_supervision=[],
            forbidden_items=['internal-only promotion as reality', 'silent ontology inflation'],
            note='The project only begins to see the external world when internal ledgers close the loop against physical consequence.',
        ),
    ]


def build_object_pressures() -> List[ObjectPressure]:
    baseline = ObjectPressure(
        object_id='baseline-shell',
        classification='semantic_core_without_cover_repair',
        dominant_problem='semantic_separator_core',
        full_branch_phi_cover_ratio=0.0,
        full_branch_semantic_error_ratio=0.25,
        full_branch_support_exit_ratio=0.75,
        carried_boundary={
            'semantic_rescue_mass': 0.5,
            'support_conversion_mass': 0.5,
            'conversion_ratio': 1.0,
        },
        required_levels=['L1_chart_state', 'L3_semantic_probe_ledger', 'L4_external_reality_binding'],
        required_storage_tiers=['T1_working_chart_state', 'T2_persistent_case_ledger', 'T3_anchor_atlas'],
        cold_reading='Baseline still forces a semantic comparison core because cover remains zero even when failure mass is rearranged.',
    )
    rotation = ObjectPressure(
        object_id='rotation_z_pos_early_soft',
        classification='support_hard_core_with_partial_temporal_rescue',
        dominant_problem='support_continuity_core',
        full_branch_phi_cover_ratio=0.25,
        full_branch_semantic_error_ratio=0.0,
        full_branch_support_exit_ratio=0.75,
        carried_boundary={
            'cover_gain_vs_local_only': 0.25,
            'support_exit_reduction_vs_local_only': 0.25,
            'partial_rescue_efficiency': 1.0,
        },
        required_levels=['L0_measurement_event', 'L1_chart_state', 'L2_support_boundary_ledger', 'L4_external_reality_binding'],
        required_storage_tiers=['T0_ephemeral_ring_buffer', 'T1_working_chart_state', 'T2_persistent_case_ledger', 'T3_anchor_atlas'],
        cold_reading='Early-soft still forces support continuity and recurrence because current rescue is real but only partial.',
    )
    return [baseline, rotation]


def build_reality_binding_path() -> List[RealityBindingStep]:
    return [
        RealityBindingStep(
            step_id='B0',
            display_name='Observe external perturbation through interface bundles',
            inside_reader=True,
            action='Transduce physical difference into event evidence without naming semantics yet.',
            emitted_object='event packet',
            failure_if=['no measurable perturbation', 'event evidence bypasses audit fields'],
        ),
        RealityBindingStep(
            step_id='B1',
            display_name='Stabilize chart and boundary state',
            inside_reader=True,
            action='Bind event evidence into chart state and support-boundary tuples.',
            emitted_object='chart-and-boundary tuple',
            failure_if=['support continuity is lost silently', 'chart drift is untracked'],
        ),
        RealityBindingStep(
            step_id='B2',
            display_name='Emit bounded probe or action',
            inside_reader=False,
            action='Use internal ledger state to drive a narrow probe or external action.',
            emitted_object='probe record',
            failure_if=['action is target-tuned', 'probe carries hidden labels'],
        ),
        RealityBindingStep(
            step_id='B3',
            display_name='Audit physical consequence',
            inside_reader=False,
            action='Compare external consequence against the anchor atlas and feed back only auditable discrepancy.',
            emitted_object='external consequence audit',
            failure_if=['consequence is only narrated, not recorded', 'feedback enters as opaque reward'],
        ),
    ]


def build_default_plan() -> HierarchicalReaderLedgerPlan:
    return HierarchicalReaderLedgerPlan(
        storage_tiers=build_default_storage_tiers(),
        levels=build_default_levels(),
        allowed_internal_losses=[
            'next-event consistency',
            'cross-window consistency',
            'support continuity violation',
            'cross-level agreement',
            'anchor stability drift',
            'semantic separator drift',
        ],
        forbidden_internal_losses=[
            'target label loss',
            'external evaluator reward',
            'manual target threshold sculpting',
            'opaque high-capacity rescue objective',
        ],
        reality_binding_path=build_reality_binding_path(),
        object_pressures=build_object_pressures(),
    )


def build_storage_examples() -> Dict[str, Any]:
    return {
        'non_intuitive_storage_principle': 'R_k / Phi_k should be stored as structured tuples and anchor-linked traces rather than forced images or standalone symbols.',
        'example_records': {
            'support_boundary_tuple': {
                'object_id': 'rotation_z_pos_early_soft',
                'level_id': 'L2_support_boundary_ledger',
                'phi_cover_ratio': 0.25,
                'support_exit_ratio': 0.75,
                'delta_vs_local_only': {
                    'cover_gain': 0.25,
                    'support_exit_reduction': 0.25,
                },
            },
            'semantic_probe_tuple': {
                'object_id': 'baseline-shell',
                'level_id': 'L3_semantic_probe_ledger',
                'phi_cover_ratio': 0.0,
                'semantic_error_ratio': 0.25,
                'support_exit_ratio': 0.75,
                'conversion_ratio': 1.0,
            },
            'anchor_binding_record': {
                'anchor_id': 'A_external_probe_001',
                'level_id': 'L4_external_reality_binding',
                'internal_source_ids': ['baseline-shell', 'rotation_z_pos_early_soft'],
                'external_measure': 'bounded physical consequence delta',
            },
        },
    }
