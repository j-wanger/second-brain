---
name: Cut each prompt part from the end that matters least
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
Give each prompt part a fixed token budget and cut it from its least useful end: the unfinished code from the left, keeping the cursor end, and retrieved context from the right, keeping the top-ranked snippets.

## Sources
- sources/repos/ZJU-ACES-ISE__greprag.md: inference.py; defaults 16384 total, 12800 cross-file, 300 for generation; unmeasured
- sources/repos/amazon-science__Repoformer.md: eval_vllm_repoformer.py caps retrieved and right context at their own lengths; left context keeps its last tokens within what remains after the generation length
- sources/repos/microsoft__codamosa.md: pynguin/languagemodels/model.py sends the whole module under its budget, else greedily the lines preceding the target's end, with stop sequences ending generation after one test (unmeasured)

## History
- 2026-11-17 b109: created from the GrepRAG repo study
- 2026-11-17 b113: Sources line from the Repoformer repository; statement unchanged
- 2026-11-17 f-b109: moved from keep-loaded-context-small to reading-is-a-stage (verifier b109, log 15510): a one-shot completion prompt's per-part budget is not every-turn context; merge-overlapping-snippets from the same pipeline sits there
- 2026-11-17 f-fix-b111: moved from reading-is-a-stage to the new idea assemble-one-shot-prompt-by-part (verifier fix-b111, log 16186): it also cuts the unfinished code, which is not retrieved material
- 2026-11-18 b141: Sources line from the CodaMosa repo study
