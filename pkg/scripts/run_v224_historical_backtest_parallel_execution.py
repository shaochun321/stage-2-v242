from __future__ import annotations

import json
from pathlib import Path

from cell_sphere_core.stage2.historical_backtest import build_historical_backtest, record_historical_backtest
from cell_sphere_core.stage2.semantic_chain_archive import build_semantic_chain_archive
from cell_sphere_core.stage2.semantic_family_surface import build_semantic_family_surface

OUTDIR = Path('outputs')


def main() -> None:
    OUTDIR.mkdir(parents=True, exist_ok=True)
    payload = build_historical_backtest(steps=4)
    archive = build_semantic_chain_archive()
    surface = build_semantic_family_surface()
    db_path = record_historical_backtest(OUTDIR / 'v224_historical_backtest_store.sqlite', payload)
    out = {
        'version': 'v224',
        'db_path': str(db_path),
        'plain_language_overview': {
            'what_we_are_doing': '把之前已经发现的问题重新拉回测试台，看看今天这套系统到底有没有把旧问题搞丢。',
            'why_now': '最近加了很多新结构，必须开始认真回测历史问题，避免只顾加新东西。',
        },
        'archive_summary': archive['summary'],
        'family_surface_summary': surface['summary'],
        'historical_backtest': payload,
    }
    out_path = OUTDIR / 'stage2_historical_backtest_summary_v224.json'
    out_path.write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(out, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
