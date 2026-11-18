---
name: Agent token cost tracks turn count because history is resent
aliases: [turns drive tokens]
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Token growth across harness releases came from more turns (about +18%) and a slightly bigger initial prompt (about +8%); tokens tracked turns at rho 0.941 because the full history is resent each turn.

## Sources
- notes/items/arxiv-org-abs-2607-03691.md: one harness, one model
- notes/items/arxiv-org-abs-2509-09853.md: SWE-Effi: input tokens snowball with each call as the history is appended, so call count drove cost more than tokens per call (15 vs 38 calls; model families confounded)
- sources/repos/centre-for-software-excellence__SWE-Effi.md: SWE-Effi blog: per-call input tokens grow roughly linearly with call count as each response is appended (one instance per scaffold); AutoCodeRover took 15 calls with Qwen against 38 with Llama

## History
- 2026-11-16 b10: created from the harness-evolution study
- 2026-11-16 b16: Sources line from SWE-Effi; statement unchanged
- 2026-11-17 b118: Sources line from the SWE-Effi repo; statement unchanged
