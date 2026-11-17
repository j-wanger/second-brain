---
name: "Sample in parallel, then debug each on public-test output"
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Draw 16 samples in parallel; feed each one's public-test interpreter output and errors back for up to 2 revision rounds, stopping a sample early once it passes all public tests.

## Sources
- notes/items/arxiv-org-abs-2502-14382.md: Section 3.1, get_public_tests_feedback
- sources/repos/NovaSky-AI__SkyThought.md: live_code_bench_program.py; the debug prompt carries every round's code and test feedback, or only the latest attempt

## History
- 2026-11-16 b55: created, from the S* paper note
- 2026-11-17 b100: Sources line from the SkyThought repo study
