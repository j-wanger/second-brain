---
merged_into: head-tail-cut-test-log
name: Cut logs to head and tail and patches to file lists for an analyser
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
Before logs and patches enter an analysing agent's context, cut logs over 600 lines to their first and last halves with an omitted-line count, and replace patches over 10000 characters with their list of touched files.

## Sources
- sources/repos/GAIR-NLP__OpenSWE.md: test_analysis_agent.py and agents_manager.py; the eval script is also shown as a skeleton without the test patch; unmeasured

## History
- 2026-11-17 b94: created from the OpenSWE repo note
- 2026-11-17 m-b91: merged into head-tail-cut-test-log (b91, SWE-Factory: the same 600-line head-tail cut in the same test_analysis_agent.py)
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
