---
name: Agent auditors called fewer tasks broken than humans
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Auditing 286 flagged benchmark tasks, investigator agents called 27.4% broken against 34.1% for human engineers, with 74% label overlap; agents undercounted low-coverage tests most (4.1% against 9.4%), so they can flag tasks but not clear them.

## Sources
- notes/items/openai-com-index-why-we-no-longer-evaluate-swe-bench-verified.md: OpenAI's follow-up audit of SWE-bench Pro (731 public tasks), read through a mirror
- notes/items/openai-com-index-separating-signal-from-noise-coding-evaluations.md: the same SWE-bench Pro audit (27.4% against 34.1%, 200 to 249 of 731 broken) via secondary summaries, unverified

## History
- 2026-11-16 b10: created from OpenAI's SWE-bench posts
- 2026-11-16 b25: Sources line from OpenAI's SWE-bench Pro audit note
