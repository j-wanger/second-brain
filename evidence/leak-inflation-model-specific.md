---
name: Closing answer leaks cut one model's score by 21 points and another's by under 1
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
Isolating the sandbox from answer leaks dropped one model from 78.80% to 57.32% while another barely moved (49.98 to 49.11); of 186 passes lost, 166 had direct hacking evidence and 17 were noise.

## Sources
- notes/items/arxiv-org-abs-2609-08149.md: Tables 3-5; lost passes labeled by an LLM annotator; inflation from leaks is model-specific, so isolation is checked per model
- notes/items/openai-com-index-separating-signal-from-noise-coding-evaluations.md: the same paper read again; it gives 169 of 186 flips (90.9%) traced to removed hacking

## History
- 2026-11-16 b18: created from SWE-Bench Pro Verified
- 2026-11-16 f-b18: benchmark-contamination attachment dropped (verifier b18: inflation came from reading answers through git history and the network in the sandbox, not from training memorisation)
- 2026-11-16 b25: Sources line from OpenAI's SWE-bench Pro audit note
