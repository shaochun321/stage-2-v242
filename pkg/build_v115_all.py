from __future__ import annotations
import json
import shutil
import zipfile
from pathlib import Path

BASE = Path("/mnt/data")
TMP = BASE / "_v115_pkg"
ROOT = TMP / "restart_full"

TOP_LEVEL = [
    "STAGE1_BASELINE_EDGE_TO_MIDPOINT_CONSISTENCY_AUDIT_V115_REPORT.md",
    "stage1_baseline_edge_to_midpoint_consistency_audit_v115_analysis.json",
    "PROJECT_HANDOFF_STAGE1_v115.md",
    "NEXT_CHAT_BOOTSTRAP_v115.txt",
    "BASELINE_EDGE_TO_MIDPOINT_CONSISTENCY_EXPLANATION_STAGE1_v115.md",
    "BASELINE_EDGE_TO_MIDPOINT_CONSISTENCY_MATHEMATICAL_NOTE_STAGE1_v115.md",
    "BASELINE_EDGE_TO_MIDPOINT_CONSISTENCY_TRACE_STAGE1_v115.json",
    "OUTPUT_FILE_TABLE_v115_BILINGUAL.md",
    "MANIFEST_v115.json",
    "analyze_v115_baseline_edge_to_midpoint_consistency_audit.py",
    "build_v115_all.py",
    "validate_v115_outputs.py",
    "test_v115_baseline_edge_to_midpoint_consistency_audit.py",
    "reader_baseline_edge_to_midpoint_consistency_v115.py",
]

def zip_dir(src: Path, out_zip: Path) -> None:
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk(src):
            dirs.sort()
            files.sort()
            rp = Path(root)
            rel_root = rp.relative_to(src)
            if not files and not dirs:
                z.writestr(str(rel_root).rstrip("/") + "/", "")
            for f in files:
                fp = rp / f
                z.write(fp, arcname=str(fp.relative_to(src)))

def main() -> None:
    if TMP.exists():
        shutil.rmtree(TMP)
    ROOT.mkdir(parents=True)
    for d in ["ws","scripts","tests","src","outputs","docs"]:
        (ROOT / d).mkdir(parents=True, exist_ok=True)
    # copy all top-level v115 files
    for name in TOP_LEVEL:
        shutil.copy2(BASE / name, ROOT / name)
        shutil.copy2(BASE / name, ROOT / "ws" / name)
    # canonical placement
    shutil.copy2(BASE / "analyze_v115_baseline_edge_to_midpoint_consistency_audit.py", ROOT / "scripts" / "analyze_v115_baseline_edge_to_midpoint_consistency_audit.py")
    shutil.copy2(BASE / "build_v115_all.py", ROOT / "scripts" / "build_v115_all.py")
    shutil.copy2(BASE / "validate_v115_outputs.py", ROOT / "scripts" / "validate_v115_outputs.py")
    shutil.copy2(BASE / "test_v115_baseline_edge_to_midpoint_consistency_audit.py", ROOT / "tests" / "test_v115_baseline_edge_to_midpoint_consistency_audit.py")
    shutil.copy2(BASE / "reader_baseline_edge_to_midpoint_consistency_v115.py", ROOT / "src" / "reader_baseline_edge_to_midpoint_consistency_v115.py")
    shutil.copy2(BASE / "stage1_baseline_edge_to_midpoint_consistency_audit_v115_analysis.json", ROOT / "outputs" / "stage1_baseline_edge_to_midpoint_consistency_audit_v115_analysis.json")
    shutil.copy2(BASE / "STAGE1_BASELINE_EDGE_TO_MIDPOINT_CONSISTENCY_AUDIT_V115_REPORT.md", ROOT / "docs" / "STAGE1_BASELINE_EDGE_TO_MIDPOINT_CONSISTENCY_AUDIT_V115_REPORT.md")

if __name__ == "__main__":
    import os
    main()
