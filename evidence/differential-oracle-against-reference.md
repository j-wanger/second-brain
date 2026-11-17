---
name: Flag a passing patch whose extra-test results differ from the reference
aliases: [intramorphic oracle]
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Run extra tests on the reference fix and on each patch that already passed, compare the test-name-to-status maps, and flag any difference. The reference is the oracle, so no model judge is needed.

## Sources
- notes/items/arxiv-org-abs-2506-09289.md: UTBoost; flags still need human confirmation that the original tests were inadequate
- notes/items/ddkang-substack-com-p-swe-bench-verified-is-flawed-despite.md: the post; a mismatch in test-name sets is a separate signal that the parser or run lost tests
- notes/items/gh-cuhk-shenzhen-se-utboost.md: intramorphicTesting.py checks key sets first, a missing test its own class; with one reference any harmless difference flags
- notes/items/arxiv-org-abs-2503-15223.md: PatchDiff generates tests that tell a passing patch from the reference, targeting up to 10 public functions with the shortest call traces to the change, at most 2 repairs
- sources/repos/CUHK-Shenzhen-SE__UTBoost.md: the repo again; intramorphicTesting.py prints a flag for a differing key set or report, for human review
- sources/repos/ZJU-CTAG__PatchDiff.md: framework.py set difference

## History
- 2026-11-16 b16: created from UTBoost
- 2026-11-16 b20: Sources line from the UTBoost post
- 2026-11-16 b21: Sources line from the UTBoost repo; statement unchanged
- 2026-11-16 b25: Sources line from the PatchDiff study
- 2026-11-17 b90: Sources line from the UTBoost repo
- 2026-11-17 b109: Sources line from the PatchDiff repo study
