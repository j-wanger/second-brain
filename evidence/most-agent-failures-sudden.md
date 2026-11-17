---
name: Nearly all SWE-agent failures were sudden
kind: finding
attached_to:
  - {to: route-on-early-turn-evidence, as: evidence-}
---
In one study, 97% of SWE-agent failures were sudden.

## Sources
- notes/items/arxiv-org-abs-2608-23670.md: paper Appendix H.4.1; the note does not define "sudden", and the study has no continue-versus-restart arm

## History
- 2026-11-17 b75: created from the agent-trace automata paper
- 2026-11-17 f-b75: moved from spend-before-the-run (evidence+) to route-on-early-turn-evidence (evidence-) (verifier b75, log 11554): no continue-versus-restart arm, so it limits early prediction instead; 'sudden' left undefined, as the note does not define it
