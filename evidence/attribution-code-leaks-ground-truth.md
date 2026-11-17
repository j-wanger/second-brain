---
name: A failure-attribution benchmark's code put the answer in every prompt
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Read in code, a failure-attribution benchmark's released judge put the ground-truth answer into every prompt with no flag to turn it off, and scored by regex over printed output.

## Sources
- notes/items/arxiv-org-abs-2505-00212.md: `utils.py` and `evaluate.py`, verified by reading; the note infers the reported runs used unreleased code
- sources/repos/ag2ai__Agents_Failure_Attribution.md: a second study of the released code; the comment beside the answer line says to remove it if ground truth should not be used

## History
- 2026-11-17 b76: created from Who&When
- 2026-11-17 b110: Sources line from the Who&When repo study
