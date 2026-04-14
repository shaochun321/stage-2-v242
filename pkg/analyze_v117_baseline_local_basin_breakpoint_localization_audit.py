from __future__ import annotations
import json
from pathlib import Path
from reader_baseline_local_basin_breakpoint_localization_v117 import get_analysis

BASE = Path(__file__).resolve().parent

def main() -> None:
    analysis = get_analysis()
    audit = analysis["breakpoint_localization_audit"]
    (BASE / "stage1_baseline_local_basin_breakpoint_localization_audit_v117_analysis.json").write_text(json.dumps(analysis, indent=2, ensure_ascii=False), encoding="utf-8")
    report = f"""# Stage1 Baseline Local Basin Breakpoint Localization Audit v117

## Status

- Stage 2: closed
- Parent line: v116 quarter-step local-basin probing
- Focus: local breakpoint localization under baseline-only basin geometry

## Core result

The current baseline local basin is modeled best as a symmetric piecewise-affine object with exactly two breakpoints at x = {audit['left_breakpoint_estimate']:.2f} and x = {audit['right_breakpoint_estimate']:.2f}. The flat core spans [{audit['plateau_interval'][0]:.2f}, {audit['plateau_interval'][1]:.2f}].

## Mathematical reading

Let d(x) denote the normalized local basin depth. Then the currently supported object is:

- left shoulder: d(x)=1/3+(50/3)(x-0.22), x in [0.22,0.26]
- flat core: d(x)=1, x in [0.26,0.28]
- right shoulder: d(x)=1-(50/3)(x-0.28), x in [0.28,0.32]

This is not a single smooth bowl. It is a symmetric piecewise-affine basin with two breakpoint interfaces and one short plateau.

## Authoritative reading

{analysis['authoritative_reading']}
"""
    (BASE / "STAGE1_BASELINE_LOCAL_BASIN_BREAKPOINT_LOCALIZATION_AUDIT_V117_REPORT.md").write_text(report, encoding="utf-8")
    explanation = f"""# Baseline Local Basin Breakpoint Localization Explanation v117

这轮不是再问盆地“像不像”，而是把它的折点位置直接定位出来。

当前最稳的读法是：

- 左折点：x = {audit['left_breakpoint_estimate']:.2f}
- 右折点：x = {audit['right_breakpoint_estimate']:.2f}
- 平底核心：[{audit['plateau_interval'][0]:.2f}, {audit['plateau_interval'][1]:.2f}]

也就是说，当前局部对象不是一个单一光滑盆地，而是“左肩 - 平底 - 右肩”三段式结构。
"""
    (BASE / "BASELINE_LOCAL_BASIN_BREAKPOINT_LOCALIZATION_EXPLANATION_STAGE1_v117.md").write_text(explanation, encoding="utf-8")
    math_note = f"""# Baseline Local Basin Breakpoint Localization Mathematical Note v117

记当前局部深度函数为 d(x)。

## 1. 断点位置

当前支持的断点位置为

- x_L = {audit['left_breakpoint_estimate']:.2f}
- x_R = {audit['right_breakpoint_estimate']:.2f}

并有短平底区间

- I_core = [{audit['plateau_interval'][0]:.2f}, {audit['plateau_interval'][1]:.2f}]

## 2. 分段表达

- d(x)=1/3+(50/3)(x-0.22), x in [0.22,0.26]
- d(x)=1, x in [0.26,0.28]
- d(x)=1-(50/3)(x-0.28), x in [0.28,0.32]

## 3. 含义

这说明当前局部盆地的几何不是单一二次曲面，而是具有两个 breakpoints 的 piecewise-affine 结构。
"""
    (BASE / "BASELINE_LOCAL_BASIN_BREAKPOINT_LOCALIZATION_MATHEMATICAL_NOTE_STAGE1_v117.md").write_text(math_note, encoding="utf-8")
    trace = {"breakpoint_trace": audit, "authoritative_reading": analysis["authoritative_reading"]}
    (BASE / "BASELINE_LOCAL_BASIN_BREAKPOINT_LOCALIZATION_TRACE_STAGE1_v117.json").write_text(json.dumps(trace, indent=2, ensure_ascii=False), encoding="utf-8")
    print(analysis["authoritative_reading"])

if __name__ == "__main__":
    main()
