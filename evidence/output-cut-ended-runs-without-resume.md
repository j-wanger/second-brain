---
name: An output cut ended one harness's runs; another resumed and kept passing
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Under one model, trials in one harness that hit an output-length cut passed 7.9% against 75.9% without a cut; another harness injected 64 resume prompts and its cut trials passed 69.2%.

## Sources
- sources/repos/YangzeLiu__what-does-a-harness-buy.md: one model on 447 tasks, one run per harness; observational, cut trials are not a random sample

## History
- 2026-11-17 b108: created from the harness-cost paper's data repo
