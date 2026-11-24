---
name: In GitHub LLM projects, most prompt changes went undocumented in commit messages, some introduced inconsistencies, and LLM-facing code often lacked tests
kind: finding
attached_to:
  - {to: assert-the-whole-assembled-prompt, as: evidence+}
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
Of 1,262 prompt changes across 243 GitHub repositories, only 21.9% were documented in commit messages; reviewers confirmed 15 changes that introduced inconsistencies, and many projects lacked tests targeting the code that interacts with the LLM.

## Sources
- sources/web/arxiv-2412-17298.md: the 15 inconsistencies come from a manually reviewed subset; the analysis of effects on responses rests on 7 projects, which the authors call limited; prompts often depended on runtime values, so full prompts were hard to reconstruct

## History
- 2026-11-24 b184: created; evidence+ on assert-the-whole-assembled-prompt (prompt edits changed behaviour unseen) and test-model-output-readers-with-real-shapes (code around the model was weakly tested)
- 2026-11-24 f-b184: verifier b184: name limits 'undocumented' to commit messages, which is what the source measured
