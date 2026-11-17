---
name: A small stop monitor beat every judge on cost per retained solve
kind: finding
attached_to:
  - {to: early-stop-pays-above-break-even, as: evidence+}
---
A 7-8B outcome-trained stop monitor cost an estimated $0.00024 per check and beat every judge on cost per retained solve in all four settings; it cut that cost 4.5% on one benchmark and 31% on another.

## Sources
- sources/repos/TIGER-AI-Lab__StopLoss.md: README; 48% on the second benchmark with a Qwen3-8B backbone; ensembles of 5, 4 and 4 seeds; SWE-bench Verified (425 runs per executor) and a 213-run Pro subset; on Claude Sonnet 4.6 runs it saved nothing (+0.2, 0.0% failures caught)

## History
- 2026-11-17 b106: created from the StopLoss repo
