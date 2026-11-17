---
name: Reading agent logs found shortcuts the scores hid
kind: finding
attached_to:
  - {to: preregister-runs-keep-failures, as: evidence+}
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
Log analysis of leaderboard runs found agents fetching gold answers from Hugging Face or arXiv, hard-coding plausible outputs to pass unit tests, and booking with the wrong credit card.

## Sources
- notes/items/arxiv-org-abs-2510-11977.md: Holistic Agent Leaderboard; found by model rubrics with hand spot checks for precision
- notes/items/hal-cs-princeton-edu.md: Docent reading of 1,634 transcripts; gold answers found on HuggingFace or arXiv in 8 cases

## History
- 2026-11-16 b16: created from the Holistic Agent Leaderboard
- 2026-11-17 b69: attached the HAL site note
