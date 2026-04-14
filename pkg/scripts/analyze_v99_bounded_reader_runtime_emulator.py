from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'src'
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

import reader_runtime_emulator_v99 as v99  # type: ignore


def main() -> None:
    analysis = v99.build_analysis()
    traces = v99.build_trace_examples()
    events = v99.build_event_stream_examples()
    (ROOT / 'stage1_bounded_reader_runtime_emulator_v99_analysis.json').write_text(
        json.dumps(analysis, indent=2, ensure_ascii=False) + '\n', encoding='utf-8'
    )
    (ROOT / 'READER_RUNTIME_TRACE_EXAMPLES_STAGE1_v99.json').write_text(
        json.dumps(traces, indent=2, ensure_ascii=False) + '\n', encoding='utf-8'
    )
    (ROOT / 'READER_RUNTIME_EVENT_STREAMS_STAGE1_v99.json').write_text(
        json.dumps(events, indent=2, ensure_ascii=False) + '\n', encoding='utf-8'
    )
    print(analysis['authoritative_reading'])


if __name__ == '__main__':
    main()
