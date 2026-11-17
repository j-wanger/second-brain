---
name: Hash the test data and runner at setup, compare at the end
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Take SHA-256 hashes of the visible tests and the test runner at setup and compare them at the end; a missing file counts as modified. A deterministic, almost free tamper flag.

## Sources
- notes/items/arxiv-org-abs-2511-21654.md: EvilGenie file edit check, sec 2.5
- notes/items/gh-infini-ai-lab-hermit.md: a shape gate checks metadata and fixed template files against the root commit by sha256, so the learner cannot edit the rules it is judged by
- notes/items/metr-org-blog-2025-06-05-recent-reward-hacking.md: proposed by the note: hash the tests, configs and fixtures the agent must not touch and refuse a run whose hashes change; unmeasured
- notes/items/gh-tranhuuhuy297-narc.md: hash the visible test files and CI config at launch and diff them at the end, mirroring narc's protected-path rule (proposed, unmeasured)
- sources/repos/JonathanGabor__evilgenie_inspect.md: Inspect port: check_file_hash on test_cases.json and test.py, a missing file counted as modified, beside a holdout split and a model judge

## History
- 2026-11-16 b17: created from EvilGenie
- 2026-11-16 b21: Sources line from Hermit; statement unchanged
- 2026-11-16 b24: gained a Sources line from METR's reward-hacking post
- 2026-11-17 b75: Sources line from narc
- 2026-11-17 b96: Sources line from the evilgenie_inspect repo
