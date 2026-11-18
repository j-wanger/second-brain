---
name: An instruction benchmark scored only outputs that passed its rejection loop
kind: finding
attached_to:
  - {to: preregister-runs-keep-failures, as: evidence+}
---
Read in code, an instruction-following benchmark retries outputs judged cheating, refusal or incoherent up to 10 times and skips tasks that still fail, so accuracy is scored only on accepted outputs.

## Sources
- notes/items/arxiv-org-abs-2507-11538.md: src/util.py call_model and runner.py process_model_task; that this flatters weak models is inferred
- sources/repos/distylai__distylai.github.io.md: src/util.py and config.json: comma-list cheating, under 20 words or an o4-mini coherence score below 6 is rejected and retried, max_retries 10

## History
- 2026-11-16 b58: created from IFScale (arXiv 2507.11538)
- 2026-11-17 b122: Sources line from the IFScale repo note
