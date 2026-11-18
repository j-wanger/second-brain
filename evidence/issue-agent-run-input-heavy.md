---
name: One issue-resolving agent run spent most tokens on input
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
One 300-task SWE-bench-lite run of an issue-resolving agent with gpt-4-0125-preview averaged 36779.8 tokens per task, 33871.2 input against 2908.7 output, and cost 127.79148000000008 USD in total.

## Sources
- sources/repos/nus-apr__auto-code-rover.md: results/acr-run-1/stats.json; one run; cost uses a flat price per token in the stats file, not provider billing

## History
- 2026-11-18 b145: created from the AutoCodeRover repo study
