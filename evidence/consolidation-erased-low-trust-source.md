---
name: LLM memory consolidation can drop the low-trust source of an observation, while a gate on platform-kept provenance blocked every evaluated unauthorized high-risk action
kind: finding
attached_to:
  - {to: least-trusted-origin-wins, as: evidence+}
---
In a schema-grounded evaluation, LLM memory consolidation could rewrite an external observation while erasing its low-trust source; vulnerable consolidated memories reached up to 1.000 attack success, and no evaluated unauthorized high-risk action passed a gate on platform-maintained provenance.

## Sources
- sources/web/arxiv-2607-29167.md: PPMF; abstract-level read, models and trial counts not in the note; the gate result assumes intact platform-maintained provenance, confirmation and risk labels

## History
- 2026-11-24 b184: created; evidence+ on the technique least-trusted-origin-wins: when a merge dropped the low-trust origin the attack succeeded, while provenance held by the platform, outside model-written text, blocked it
