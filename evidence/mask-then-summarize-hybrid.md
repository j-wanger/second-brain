---
name: Masking early and summarizing late was slightly cheaper, if tuned
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
A hybrid that masks old tool output early and summarizes late was 7% cheaper than masking alone on 50 instances with one model; naive hybrid settings made cost worse.

## Sources
- notes/items/arxiv-org-abs-2508-21433.md: section 5.3
- notes/items/gh-jetbrains-research-the-complexity-trap.md: hybrid config lists the summarizer first and masking second; masking works from turn one, the summarizer fires only on very long runs; 11% cheaper than summary alone
- sources/repos/JetBrains-Research__the-complexity-trap.md: README: the combination cut cost 7% against masking alone and 11% against summary alone; model and solve-rate effect not given

## History
- 2026-11-16 b50: created from The Complexity Trap
- 2026-11-16 b53: Sources line from the Complexity Trap repo
- 2026-11-17 b96: Sources line from the complexity-trap repo
