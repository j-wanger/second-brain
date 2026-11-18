---
name: A review rubric that flags only discrete bugs the change introduced
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Flag a finding only if the change introduced it, it is discrete, the author would fix it, it rests on no unstated assumption, and the reviewer names the provably affected code. Otherwise output no finding.

## Sources
- notes/items/alignment-openai-com-scaling-code-verification.md: codex-rs/prompts/templates/review/rubric.md, eight flagging conditions; findings carry P0-P3 tags
- sources/repos/openai__codex.md: codex-rs/prompts/templates/review/rubric.md, read in the repo (unmeasured)

## History
- 2026-11-16 b32: created from OpenAI's code-verification post
- 2026-11-18 b146: Sources line from the OpenAI Codex repo study
