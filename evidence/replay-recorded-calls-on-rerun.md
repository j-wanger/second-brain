---
name: Rerun an interrupted unit by replaying recorded calls
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Write the transcript to disk after every model call; rerun an interrupted unit from the start, serving recorded responses in order, and stop if any call differs from the recorded one in backend, role, phase or prompt.

## Sources
- sources/repos/besionisrael__assure-harness.md: study/assure/pipeline.py and llm.py (unmeasured)
- sources/repos/microsoft__debug-gym.md: scripts/run.py saves the trajectory on a terminal error or agent timeout, builds a fresh environment and replays the recorded model responses before new calls; no check that replayed calls match (unmeasured)
- sources/repos/zedong-peng__memorytax.md: src/common/llm.py saves each request before sending, keyed by call sequence; on resume a verified saved response is replayed unpaid, and a differing resumed request raises an error (unmeasured)

## History
- 2026-11-17 b116: created from the assure-harness repo note
- 2026-11-18 b141: Sources line from the debug-gym repo study
- 2026-11-18 b165: Sources line from the MemoryTax repo study; statement unchanged
