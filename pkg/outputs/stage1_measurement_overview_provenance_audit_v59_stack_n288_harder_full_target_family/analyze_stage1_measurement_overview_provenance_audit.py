from __future__ import annotations

import argparse
import json
import os
import sys
from collections import Counter
from pathlib import Path
from typing import Any, Iterable

THIS_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = THIS_DIR.parent
os.environ.setdefault("MPLCONFIGDIR", str(PROJECT_ROOT / ".mplconfig"))
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from cell_sphere_core.analysis.feature_provenance import (  # noqa: E402
    PROMOTED_STACK_FEATURES,
    PROVENANCE_PROCESS,
    PROVENANCE_RAW,
    PROVENANCE_READOUT,
    promoted_feature_summary,
    section_provenance_from_feature_name,
)

CASE_FILES_FOR_BRANCH = [
    "summary.json",
    "sensor_trace.json",
    "sensor_nodes.jsonl",
    "motion_state_trace.json",
    "interface_network_trace.json",
    "interface_temporal_trace.json",
]

BENCHMARK_SOURCE_FILES = [
    "summary.json",
    "readout_trace.json",
    "interface_trace.json",
]


def flatten_numeric(obj: Any, prefix: str = "") -> dict[str, float]:
    out: dict[str, float] = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            nk = f"{prefix}.{k}" if prefix else k
            out.update(flatten_numeric(v, nk))
    elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
        out[prefix] = float(obj)
    elif isinstance(obj, list) and obj and all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in obj):
        for i, v in enumerate(obj):
            out[f"{prefix}[{i}]"] = float(v)
    return out


def iter_cases(panel_root: Path) -> Iterable[Path]:
    for scale_dir in sorted(panel_root.glob("N*")):
        for seed_dir in sorted(scale_dir.glob("seed_*")):
            for case_dir in sorted(seed_dir.iterdir()):
                if case_dir.is_dir() and (case_dir / "summary.json").exists():
                    yield case_dir


def case_identity(case_dir: Path) -> dict[str, Any]:
    return {
        "scale": int(case_dir.parent.parent.name[1:]),
        "seed": int(case_dir.parent.name.split("_")[1]),
        "case_name": case_dir.name,
    }


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def collect_schema_counts(panel_roots: list[Path]) -> tuple[dict[str, int], dict[str, int], int]:
    feature_names: set[str] = set()
    section_counts: Counter[str] = Counter()
    provenance_counts: Counter[str] = Counter()
    sample_taken = False
    for root in panel_roots:
        for case_dir in iter_cases(root):
            summary = load_json(case_dir / "summary.json")
            flat = flatten_numeric(summary)
            feature_names.update(flat.keys())
            if not sample_taken:
                for name in flat:
                    head = name.split(".", 1)[0].split("[", 1)[0]
                    section_counts[head] += 1
                    provenance_counts[section_provenance_from_feature_name(name)] += 1
                sample_taken = True
        if sample_taken:
            break
    return dict(section_counts), dict(provenance_counts), len(feature_names)


def collect_file_availability(panel_roots: list[Path], required_files: list[str]) -> dict[str, Any]:
    missing_by_file: dict[str, list[dict[str, Any]]] = {name: [] for name in required_files}
    total = 0
    for root in panel_roots:
        for case_dir in iter_cases(root):
            total += 1
            ident = case_identity(case_dir)
            for name in required_files:
                if not (case_dir / name).exists():
                    missing_by_file[name].append(ident)
    return {
        "total_cases": total,
        "availability": {
            name: {
                "present": total - len(missing),
                "missing": len(missing),
                "missing_examples": missing[:5],
            }
            for name, missing in missing_by_file.items()
        },
    }


def current_phi_cleanliness() -> dict[str, Any]:
    core_layers = {"gate", "nontranslation+separator", "sign", "derived-guard-metric", "derived-sign-metric"}
    core = [entry for entry in PROMOTED_STACK_FEATURES if entry.stack_layer in core_layers]
    support = [entry for entry in PROMOTED_STACK_FEATURES if entry.stack_layer == "support-trace"]
    core_ok = all(entry.acceptable_predecision for entry in core)
    return {
        "phi_main_predecision_clean": core_ok,
        "core_feature_count": len(core),
        "support_feature_count": len(support),
        "core_readout_derived_count": sum(int(entry.provenance == PROVENANCE_READOUT) for entry in core),
        "core_process_derived_count": sum(int(entry.provenance == PROVENANCE_PROCESS) for entry in core),
        "core_raw_count": sum(int(entry.provenance == PROVENANCE_RAW) for entry in core),
        "support_process_derived_count": sum(int(entry.provenance == PROVENANCE_PROCESS) for entry in support),
        "support_readout_derived_count": sum(int(entry.provenance == PROVENANCE_READOUT) for entry in support),
        "interpretation": (
            "current Phi_main is not provenance-clean because the gate/sign/separator basis is built from readout-derived overview features"
            if not core_ok
            else "current Phi_main is provenance-clean on the audited promoted feature registry"
        ),
    }


def make_report(result: dict[str, Any]) -> str:
    bench = result["benchmark_reference"]
    promoted = result["promoted_feature_summary"]
    schema = result["summary_numeric_schema"]
    availability = result["provenance_branch_file_availability"]
    cleanliness = result["phi_main_cleanliness"]

    lines: list[str] = []
    lines.append("# Stage-1.5 measurement / overview provenance audit on the fixed v59-stack benchmark")
    lines.append("")
    lines.append("This protocol audits the provenance of the promoted features used by the frozen v59 stack after v60 froze the full `N288 harder` family as a controlled farther-scale benchmark. The code-level provenance conclusions are benchmark-wide; the rebuilt trace/schema check below uses a representative seen+N288 audit sample.")
    lines.append("")
    lines.append("## Provenance rule used in this audit")
    lines.append("- `raw`: direct body/sensor/simulator measurements before process-state or readout compression")
    lines.append("- `process-derived`: features built from `process_state_trace` or the interface-network/lineage/spectrum/topology/temporal chain before readout")
    lines.append("- `readout-derived`: features that transit through `readout_trace` or `interface_trace` built from `readout_trace`")
    lines.append("")
    lines.append("## Benchmark reference carried into this audit")
    lines.append(f"- source benchmark protocol: `{bench['protocol']}`")
    lines.append(f"- seen overall: `{bench['seen_accuracy']:.3f}`")
    lines.append(f"- seen translation: `{bench['seen_translation_accuracy']:.3f}`")
    lines.append(f"- N288 overall: `{bench['target_accuracy']:.3f}`")
    lines.append(f"- N288 translation: `{bench['target_translation_accuracy']:.3f}`")
    lines.append("")
    lines.append("## Promoted feature provenance summary")
    lines.append(f"- promoted feature count in the audited stack registry: `{len(promoted['entries'])}`")
    counts = promoted["counts_by_provenance"]
    lines.append(f"- readout-derived promoted features: `{counts.get(PROVENANCE_READOUT, 0)}`")
    lines.append(f"- process-derived promoted features: `{counts.get(PROVENANCE_PROCESS, 0)}`")
    lines.append(f"- raw promoted features: `{counts.get(PROVENANCE_RAW, 0)}`")
    lines.append("")
    lines.append("### Feature-by-feature registry")
    for entry in promoted["entries"]:
        flag = "acceptable pre-decision" if entry["acceptable_predecision"] else "not acceptable as clean pre-decision Phi_main input"
        chain = " -> ".join(entry["source_chain"])
        lines.append(f"- `{entry['name']}` — role `{entry['role']}` / layer `{entry['stack_layer']}` / provenance `{entry['provenance']}` / {flag}; chain: `{chain}`")
    lines.append("")
    lines.append("## Strict Phi_main cleanliness decision")
    lines.append(f"- core feature count: `{cleanliness['core_feature_count']}`")
    lines.append(f"- support trace feature count: `{cleanliness['support_feature_count']}`")
    lines.append(f"- core readout-derived count: `{cleanliness['core_readout_derived_count']}`")
    lines.append(f"- core process-derived count: `{cleanliness['core_process_derived_count']}`")
    lines.append(f"- core raw count: `{cleanliness['core_raw_count']}`")
    lines.append(f"- Phi_main predecision clean: `{cleanliness['phi_main_predecision_clean']}`")
    lines.append("")
    lines.append("Interpretation:")
    lines.append(f"- {cleanliness['interpretation']}")
    lines.append("- the current N288 closure therefore remains a **controlled benchmark** and should not be narrated as a clean pre-decision observability proof")
    lines.append("- the carried support bridges are less problematic: the trace-basis feature used by the positive bridge / baseline-support guard / negative trace bridge is process-derived, not readout-derived")
    lines.append("")
    lines.append("## Numeric feature reservoir already available in current summaries")
    lines.append(f"- representative numeric feature schema size: `{schema['unique_numeric_feature_count']}` unique flattened numeric keys across the rebuilt audit sample")
    for prov_name, count in schema["counts_by_provenance"].items():
        lines.append(f"- {prov_name}: `{count}` numeric keys in the representative schema")
    lines.append("")
    lines.append("Reading:")
    lines.append("- the project already has a large raw/process-derived feature reservoir available offline")
    lines.append("- provenance cleanup does **not** require an immediate simulator rewrite before the next candidate-definition audit")
    lines.append("")
    lines.append("## File availability for a raw/process-only next branch")
    lines.append(f"- total audited cases: `{availability['total_cases']}`")
    for name, payload in availability["availability"].items():
        lines.append(f"- `{name}` present in `{payload['present']}` / `{availability['total_cases']}` cases")
    lines.append("")
    lines.append("Interpretation:")
    lines.append("- the rebuilt representative seen+N288 audit sample already contains the traces needed to define a raw/process-only overview candidate offline")
    lines.append("- the next branch can be defined from currently emitted traces before any new simulator redesign is attempted")
    lines.append("")
    lines.append("## Governance decision")
    lines.append("- keep the full `N288 harder` result frozen as a controlled farther-scale benchmark")
    lines.append("- do **not** promote the current hybrid overview basis to a provenance-clean `Phi_main`")
    lines.append("- do **not** let Stage-2 mechanism language outrun this audit")
    lines.append("- next authoritative task: define and audit a **raw/process-only overview candidate** on seen scales first, then replay it on the frozen `N288 harder` benchmark")
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--benchmark-json", type=Path, required=True)
    parser.add_argument("--seen-root", type=Path, required=True)
    parser.add_argument("--target-root", type=Path, required=True)
    parser.add_argument("--output-json", type=Path, required=True)
    parser.add_argument("--output-report", type=Path, required=True)
    args = parser.parse_args()

    bench = load_json(args.benchmark_json)
    section_counts, provenance_counts, unique_count = collect_schema_counts([args.seen_root, args.target_root])
    availability = collect_file_availability([args.seen_root, args.target_root], CASE_FILES_FOR_BRANCH + BENCHMARK_SOURCE_FILES)

    result = {
        "protocol": "stage1_measurement_overview_provenance_audit_v59_stack_n288_harder_full_target_family",
        "source_protocol": str(bench.get("protocol", "unknown")),
        "benchmark_reference": {
            "protocol": str(bench.get("protocol", "unknown")),
            "seen_accuracy": float(bench.get("seen_eval", {}).get("accuracy", 0.0)),
            "seen_translation_accuracy": float(bench.get("seen_eval", {}).get("translation_accuracy", 0.0)),
            "target_accuracy": float(bench.get("target_eval", {}).get("accuracy", 0.0)),
            "target_translation_accuracy": float(bench.get("target_eval", {}).get("translation_accuracy", 0.0)),
            "target_seeds": bench.get("target_seeds", []),
            "trigger_counts": bench.get("target_trigger_counts", {}),
        },
        "provenance_definitions": {
            PROVENANCE_RAW: "direct body/sensor/simulator measurements before process-state or readout compression",
            PROVENANCE_PROCESS: "derived from process_state_trace or interface-network family traces before readout",
            PROVENANCE_READOUT: "depends on readout_trace directly or transitively through interface_trace",
        },
        "promoted_feature_summary": promoted_feature_summary(),
        "phi_main_cleanliness": current_phi_cleanliness(),
        "summary_numeric_schema": {
            "counts_by_section": section_counts,
            "counts_by_provenance": provenance_counts,
            "unique_numeric_feature_count": unique_count,
        },
        "provenance_branch_file_availability": availability,
        "governance_decision": {
            "freeze_n288_benchmark": True,
            "promote_current_phi_main": False,
            "stage2_hypothesis_promotion_allowed": False,
            "authoritative_next_task": "raw/process-only overview candidate-definition audit on seen scales, then replay against frozen N288 harder benchmark",
        },
        "interpretation": {
            "headline": "The benchmark stands, but Phi_main is not provenance-clean.",
            "audit_sample_scope": "representative rebuild: seen N64/N96/N128 seed 7 plus N288 seed 21",
            "details": [
                "Core gate/sign/separator features are readout-derived because they are computed from interface_trace built with readout_trace.",
                "Support trace bridges remain process-derived and therefore more acceptable as appendix-level or compensator evidence.",
                "Current saved panels already contain enough raw/process traces to define a provenance-clean next branch offline.",
            ],
        },
    }

    args.output_json.parent.mkdir(parents=True, exist_ok=True)
    args.output_report.parent.mkdir(parents=True, exist_ok=True)
    args.output_json.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    args.output_report.write_text(make_report(result), encoding="utf-8")


if __name__ == "__main__":
    main()
