from __future__ import annotations

import json
from pathlib import Path
from reader_baseline_local_basin_depth_profile_v110 import build_analysis

BASE = Path('/mnt/data')
ANALYSIS = BASE / 'stage1_baseline_local_basin_depth_profiling_audit_v110_analysis.json'
REPORT = BASE / 'STAGE1_BASELINE_LOCAL_BASIN_DEPTH_PROFILING_AUDIT_V110_REPORT.md'
TRACE = BASE / 'BASELINE_LOCAL_BASIN_DEPTH_PROFILE_TRACE_STAGE1_v110.json'
EXPL = BASE / 'BASELINE_LOCAL_BASIN_DEPTH_PROFILE_EXPLANATION_STAGE1_v110.md'
HANDOFF = BASE / 'PROJECT_HANDOFF_STAGE1_v110.md'
BOOT = BASE / 'NEXT_CHAT_BOOTSTRAP_v110.txt'
TABLE = BASE / 'OUTPUT_FILE_TABLE_v110_BILINGUAL.md'
MANIFEST = BASE / 'MANIFEST_v110.json'


def write_text(path: Path, text: str) -> None:
    path.write_text(text.strip() + '\n', encoding='utf-8')


def main() -> None:
    analysis = build_analysis()
    ANALYSIS.write_text(json.dumps(analysis, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    TRACE.write_text(json.dumps({
        'accepted_band': analysis['local_basin_depth_profile']['accepted_band'],
        'points': analysis['local_basin_depth_profile']['points'],
        'first_failure_boundaries': analysis['local_basin_depth_profile']['first_failure_boundaries'],
        'full_cliff_boundaries': analysis['local_basin_depth_profile']['full_cliff_boundaries'],
    }, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')

    report = f"""
# STAGE1 BASELINE LOCAL BASIN DEPTH PROFILING AUDIT V110

## Status
{analysis['status']}

## What this round asked
V109 established that the accepted baseline band is a local basin with steep outer cliffs. V110 asks a narrower question: inside that basin, is the structure flat, point-like, or internally graded?

## Main result
The accepted band remains frozen at `0.22 -> 0.32`, but it is **not** featureless. It profiles into:

- lip edges: `0.22`, `0.32`
- inner shoulders: `0.24`, `0.30`
- short flat core floor: `0.26`, `0.28`

All six accepted points remain semantic-clean (`semantic_miss = 0.0`), with the same support-exit budget (`0.4`) and three stable windows. What changes is the **depth margin** to the first-failure boundary.

## Depth profile
| shift | first-failure margin | full-cliff margin | normalized depth | zone |
|---|---:|---:|---:|---|
| 0.22 | 0.02 | 0.04 | 0.33 | lip_edge |
| 0.24 | 0.04 | 0.06 | 0.67 | inner_shoulder |
| 0.26 | 0.06 | 0.08 | 1.00 | flat_core_floor |
| 0.28 | 0.06 | 0.08 | 1.00 | flat_core_floor |
| 0.30 | 0.04 | 0.06 | 0.67 | inner_shoulder |
| 0.32 | 0.02 | 0.04 | 0.33 | lip_edge |

## Reading
V110 changes the project status in one specific way: the local accepted basin now reads less like a single miraculous point and more like a **small neighborhood-valued information origin** under the current chart. It is still small, still locally bounded, and still not a global plateau.

## Default next step
{analysis['next_default_step']}
"""
    write_text(REPORT, report)

    expl = """
# BASELINE LOCAL BASIN DEPTH PROFILE EXPLANATION STAGE1 V110

大白话版本：

- v109 已经证明，这块 baseline 稳定区外面不是缓坡，而是陡崖。
- v110 继续往里看，发现这块稳定区里面也不是一条平直木板。
- 它更像一个小盆地：
  - 最外面的 0.22 / 0.32 像盆沿，最薄；
  - 0.24 / 0.30 像肩部；
  - 0.26 / 0.28 像短短的一块平底。

所以，当前项目并没有找到一个“唯一神点”。
它找到的是：在现有 chart 下，信息原点更像一个很小的局部邻域，而且这个邻域内部还有深浅结构。
"""
    write_text(EXPL, expl)

    handoff = f"""
# PROJECT HANDOFF STAGE1 V110

## Current status
- authoritative mainline: v62 raw/process-only candidate
- stage2: closed
- appendix line: baseline-only accepted-band line

## What v110 did
- froze the v109 outer-cliff map
- profiled the inside of the accepted band rather than probing farther outside
- confirmed the basin is internally graded, not featureless

## Key reading
{analysis['authoritative_reading']}

## Next default step
{analysis['next_default_step']}
"""
    write_text(HANDOFF, handoff)

    boot = f"""Continue from v110.

Authoritative reading:
{analysis['authoritative_reading']}

Do not open Stage 2.
Do not generalize to full sample space.
Default next step: {analysis['next_default_step']}
"""
    write_text(BOOT, boot)

    table = """
# OUTPUT FILE TABLE V110 BILINGUAL

| File | 中文名称 |
|---|---|
| STAGE1_BASELINE_LOCAL_BASIN_DEPTH_PROFILING_AUDIT_V110_REPORT.md | v110 主报告：baseline 局部盆地深度剖面审计 |
| stage1_baseline_local_basin_depth_profiling_audit_v110_analysis.json | v110 主分析 JSON |
| PROJECT_HANDOFF_STAGE1_v110.md | v110 项目交接文档 |
| NEXT_CHAT_BOOTSTRAP_v110.txt | v110 续聊引导文本 |
| BASELINE_LOCAL_BASIN_DEPTH_PROFILE_EXPLANATION_STAGE1_v110.md | v110 局部盆地深度说明 |
| BASELINE_LOCAL_BASIN_DEPTH_PROFILE_TRACE_STAGE1_v110.json | v110 局部盆地深度轨迹 JSON |
| OUTPUT_FILE_TABLE_v110_BILINGUAL.md | v110 输出文件中英对照表 |
| MANIFEST_v110.json | v110 清单 |
| analyze_v110_baseline_local_basin_depth_profiling_audit.py | v110 分析脚本 |
| build_v110_all.py | v110 一键构建脚本 |
| validate_v110_outputs.py | v110 输出校验脚本 |
| test_v110_baseline_local_basin_depth_profiling_audit.py | v110 pytest 测试脚本 |
| reader_baseline_local_basin_depth_profile_v110.py | v110 局部盆地深度模块 |
| cell_sphere_core_stage1_restart_full_v110.zip | 完整项目续航版 zip v110 |
| cell_sphere_core_stage1_handoff_bundle_v110.zip | 交接精简包 zip v110 |
| cell_sphere_core_stage1_reports_only_v110.zip | 仅报告包 zip v110 |
| cell_sphere_core_stage1_reanalysis_inputs_v110.zip | 可复分析输入包 zip v110 |
"""
    write_text(TABLE, table)

    manifest = {
        'version': 'v110',
        'protocol': analysis['protocol'],
        'files': [
            ANALYSIS.name, REPORT.name, HANDOFF.name, BOOT.name, EXPL.name, TRACE.name,
            TABLE.name, 'analyze_v110_baseline_local_basin_depth_profiling_audit.py',
            'build_v110_all.py', 'validate_v110_outputs.py', 'test_v110_baseline_local_basin_depth_profiling_audit.py',
            'reader_baseline_local_basin_depth_profile_v110.py'
        ],
        'status': analysis['status'],
        'next_default_step': analysis['next_default_step'],
    }
    MANIFEST.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
