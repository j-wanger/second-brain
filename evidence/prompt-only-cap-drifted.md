---
name: A context budget stated only in instructions drifted past its cap
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
A 30000-character briefing budget stated in the learner's instructions, with nothing measuring or cutting, let briefs drift to 30,170 characters. The fix enforces the cap where the text is served, truncating with a visible seam.

## Sources
- sources/repos/Infini-AI-Lab__hermit.md: mwm_core/brief.py comment; for four generations the contract promised the cap with no enforcement; the file is left for the learner to trim

## History
- 2026-11-17 b96: created from the Hermit repo's briefing code
