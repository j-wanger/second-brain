---
name: Start regression repair only on a reliable signal
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
After a non-empty patch, run the impacted tests and start a repair round only when failures are present, their source is eligible and the run is judged reliable; that round gets 1 retry.

## Sources
- sources/repos/pepealonso95__TDAD.md: qwen_mini_interface.py and GRAPHRAG_TDD_AGENT_GRAPH_FLOW.md; the graph is built once per instance and not re-indexed after edits (unmeasured)

## History
- 2026-11-18 b148: created from the TDAD repo study
