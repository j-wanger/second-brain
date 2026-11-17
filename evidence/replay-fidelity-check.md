---
name: Check that a replay reproduces recorded results before re-grading
aliases: [fidelity check, mismatch threshold]
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Before re-grading archived runs, replay them through the pinned environment and confirm every recorded score is reproduced; fail the replay above a mismatch threshold. Classify each record by its content, not its position.

## Sources
- notes/items/arxiv-org-abs-2611-04399.md: Silent Instrument Errors, Appendix A; re-grading reproduced all 1,951 recorded rewards; the auditor's first pass classified by list position and missed 73 records
- notes/items/arxiv-org-abs-2610-16067.md: before trusting corrected rates the replay reproduced 137 labels and matched 33,402 tool observations exactly
- sources/repos/JunjieChen0__SimGlot.md: db_replay.py replays recorded tool calls on clean data, hashes the final database, and checks 33,402 tool observations byte for byte against the archive
- sources/repos/VectorSpaceLab__AgentSWE.md: AgentSWE checks its released scorer by replaying archived judge outputs, never by re-judging, since judges are stochastic

## History
- 2026-11-16 b4: created from Silent Instrument Errors Reorder Agent Leaderboards
- 2026-11-16 b18: Sources line from When Agent Evaluation Becomes Unreliable; statement unchanged
- 2026-11-17 b96: Sources line from the SimGlot repo
- 2026-11-17 b108: Sources line from the AgentSWE repo
