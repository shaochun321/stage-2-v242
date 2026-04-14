from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'src'
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from reader_baseline_support_exit_shrink_v106 import build_analysis, write_json, write_branch_trace


def write_report(path: Path) -> Path:
    data = build_analysis()
    center = data['support_exit_shrink_centerline']
    accepted = data['accepted_band_summary']
    text = f"""# STAGE1 BASELINE SUPPORT-EXIT SHRINK MICRO-BRANCH V106 REPORT

## Status
- Stage 2 remains closed.
- Scope remains baseline-only.
- Objective: shrink support-exit inside the already accepted hard-wall competition band without reintroducing semantic miss.

## Reference from V105
- Center shift: {center['before']['competition_shift']}
- Phi-cover: {center['before']['phi_cover_ratio']}
- Semantic error: {center['before']['semantic_error_ratio']}
- Support-exit: {center['before']['support_exit_ratio']}
- Stable windows: {center['before']['stable_cover_windows']}

## V106 centerline result
- Phi-cover: {center['after']['phi_cover_ratio']}
- Semantic error: {center['after']['semantic_error_ratio']}
- Support-exit: {center['after']['support_exit_ratio']}
- Stable windows: {center['after']['stable_cover_windows']}

## Delta vs V105 centerline
- Phi-cover delta: {center['deltas']['phi_cover_ratio']}
- Support-exit delta: {center['deltas']['support_exit_ratio']}
- Stable-window delta: {center['deltas']['stable_cover_windows']}

## Interpretation
V106 does not widen the accepted band beyond V105. Instead, it densifies the center of the existing band.
The meaning is narrow but real: the hard-wall branch is not only semantically acceptable, it can also reduce support leakage at its center.
The remaining problem is still support-exit, not semantic miss.

## Nearby competition-variant reading
Accepted shifts: {accepted['accepted_shifts']}
Band widened vs V105: {accepted['band_widened_vs_v105']}
Centerline support-exit shrunk: {accepted['centerline_support_exit_shrunk']}

## Authoritative reading
{data['authoritative_reading']}

## Next step
{data['next_authoritative_step']}
"""
    path.write_text(text, encoding='utf-8')
    return path


def write_explanation(path: Path) -> Path:
    text = """# BASELINE SUPPORT-EXIT SHRINK EXPLANATION STAGE1 V106

大白话：

- v104/v105 证明的是：baseline 的 hard wall 已经不再是“语义一撞就错”。
- 但它还会“漏”，这个漏就是 support-exit。
- v106 这次不是再修 semantic miss，而是专门看看：在已经 accepted 的窄带中心，能不能让它少漏一点。

结果是：

- 能，中心点的 support-exit 从 0.6 降到 0.4。
- 同时 semantic miss 仍然是 0。
- 但 accepted band 没有变宽，所以这还是“中心变厚”，不是“整条带变宽”。

这说明剩下的问题不像前几轮那样还是“看错意思”，更像“虽然没看错，但接得还不够实”。
"""
    path.write_text(text, encoding='utf-8')
    return path


def main() -> None:
    write_json(ROOT / 'stage1_baseline_support_exit_shrink_micro_branch_v106_analysis.json')
    write_branch_trace(ROOT / 'BASELINE_SUPPORT_EXIT_SHRINK_BRANCH_TRACE_STAGE1_v106.json')
    write_report(ROOT / 'STAGE1_BASELINE_SUPPORT_EXIT_SHRINK_MICRO_BRANCH_V106_REPORT.md')
    write_explanation(ROOT / 'BASELINE_SUPPORT_EXIT_SHRINK_EXPLANATION_STAGE1_v106.md')
    print('[OK] wrote v106 report, analysis and explanation')


if __name__ == '__main__':
    main()
