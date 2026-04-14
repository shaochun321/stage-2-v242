from __future__ import annotations
import json
from pathlib import Path
from statistics import mean
import sys

ROOT = Path(__file__).resolve().parents[1]
for candidate in (ROOT, ROOT / 'src'):
    if str(candidate) not in sys.path:
        sys.path.insert(0, str(candidate))

from scripts.run_stage1_controlled_split_multiseed_v184 import main as ensure_v184  # noqa: E402

OUTDIR = ROOT / 'outputs' / 'stage1_positive_negative_branch_split_v186'
SOURCE_CANDIDATES = [
    ROOT / 'outputs' / 'stage1_controlled_split_multiseed_v184' / 'stage1_controlled_split_multiseed_report_v184.json',
    ROOT / 'stage1_controlled_split_multiseed_report_v184.json',
]
TARGET_INTERVENTION = 'vestibular_rotation_tangential_gain_cut'
BRANCHES = ('rotation_z_pos', 'rotation_z_neg')


def _source_path() -> Path:
    for p in SOURCE_CANDIDATES:
        if p.exists():
            return p
    ensure_v184()
    for p in SOURCE_CANDIDATES:
        if p.exists():
            return p
    raise FileNotFoundError('Missing v184 controlled split multiseed report')


def _mean(xs):
    return mean(xs) if xs else 0.0


def _layer_pref(shell_drop: float, proto_drop: float) -> str:
    if shell_drop > proto_drop:
        return 'readout_first'
    if proto_drop > shell_drop:
        return 'interface_first'
    return 'balanced'


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    src = _source_path()
    data = json.loads(src.read_text())
    per_seed = data['per_seed']

    branch_rows = []
    for seed_entry in per_seed:
        seed = int(seed_entry['seed'])
        interventions = {row['intervention']: row for row in seed_entry['interventions']}
        chosen = interventions[TARGET_INTERVENTION]
        case_map = {c['case']: c for c in chosen['cases']}
        for branch in BRANCHES:
            case = case_map[branch]
            shell_drop = float(case['delta']['readout']['shell_virtualization'])
            proto_drop = float(case['delta']['interface']['protocol_transport'])
            combined = shell_drop + proto_drop
            branch_rows.append({
                'seed': seed,
                'branch': branch,
                'readout_shell_virtualization_drop': round(shell_drop, 6),
                'interface_protocol_transport_drop': round(proto_drop, 6),
                'combined_fragility': round(combined, 6),
                'dominant_failure_layer': _layer_pref(shell_drop, proto_drop),
                'classes': case['classes'],
            })

    branch_summary = []
    for branch in BRANCHES:
        rows = [r for r in branch_rows if r['branch'] == branch]
        shell_vals = [r['readout_shell_virtualization_drop'] for r in rows]
        proto_vals = [r['interface_protocol_transport_drop'] for r in rows]
        comb_vals = [r['combined_fragility'] for r in rows]
        layer_votes = {}
        for r in rows:
            layer_votes[r['dominant_failure_layer']] = layer_votes.get(r['dominant_failure_layer'], 0) + 1
        branch_summary.append({
            'branch': branch,
            'mean_readout_shell_virtualization_drop': round(_mean(shell_vals), 6),
            'mean_interface_protocol_transport_drop': round(_mean(proto_vals), 6),
            'mean_combined_fragility': round(_mean(comb_vals), 6),
            'dominant_failure_layer_consensus': max(layer_votes, key=layer_votes.get),
            'seed_rows': rows,
        })

    worst_branch = max(branch_summary, key=lambda r: r['mean_combined_fragility'])['branch']
    readout_branch = max(branch_summary, key=lambda r: r['mean_readout_shell_virtualization_drop'])['branch']
    interface_branch = max(branch_summary, key=lambda r: r['mean_interface_protocol_transport_drop'])['branch']

    summary = {
        'suite': 'stage1_positive_negative_branch_split_v186',
        'source_suite': data['suite'],
        'target_intervention': TARGET_INTERVENTION,
        'branch_summary': branch_summary,
        'highest_combined_fragility_branch': worst_branch,
        'readout_first_fragility_branch': readout_branch,
        'interface_first_fragility_branch': interface_branch,
        'statement': (
            'v186 splits downstream hardening fragility by positive vs negative rotation branch under the current best '
            'direct-driver cut. It asks which branch fails first in readout shell_virtualization and which fails first '
            'in interface protocol_transport.'
        ),
    }

    report = {
        'suite': 'stage1_positive_negative_branch_split_v186',
        'source_report': str(src.relative_to(ROOT)),
        'summary': summary,
        'branch_rows': branch_rows,
    }

    (OUTDIR / 'stage1_positive_negative_branch_split_report_v186.json').write_text(json.dumps(report, ensure_ascii=False, indent=2))
    (OUTDIR / 'stage1_positive_negative_branch_split_summary_v186.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2))

    md = f"""# STAGE1 POSITIVE NEGATIVE BRANCH SPLIT v186

## Purpose
Use the current best direct-driver cut (`{TARGET_INTERVENTION}`) and split downstream fragility into:
- `rotation_z_pos`
- `rotation_z_neg`

## Headline
- Highest combined fragility branch: `{worst_branch}`
- Readout-first fragility branch: `{readout_branch}`
- Interface-first fragility branch: `{interface_branch}`

## Branch means
"""
    for row in branch_summary:
        md += (
            f"\n### {row['branch']}\n"
            f"- mean_readout_shell_virtualization_drop: {row['mean_readout_shell_virtualization_drop']}\n"
            f"- mean_interface_protocol_transport_drop: {row['mean_interface_protocol_transport_drop']}\n"
            f"- mean_combined_fragility: {row['mean_combined_fragility']}\n"
            f"- dominant_failure_layer_consensus: {row['dominant_failure_layer_consensus']}\n"
        )
    md += "\n## Interpretation\n"
    md += (
        "The current direct-driver is already fixed by v184. v186 does not ask who drives downstream hardening; "
        "it asks which rotation branch fails first and in which downstream layer that fragility is most visible.\n"
    )
    (ROOT / 'STAGE1_POSITIVE_NEGATIVE_BRANCH_SPLIT_v186.md').write_text(md)

if __name__ == '__main__':
    main()
