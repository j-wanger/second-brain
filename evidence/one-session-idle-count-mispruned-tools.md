---
name: Counting idle prompts within one session pruned tools wrongly
kind: finding
attached_to:
  - {to: lesson-reach-needs-independent-cases, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence+}
---
Replaying 61 recorded sessions (893 prompts), pruning a tool after 10 unused prompts in any one session made 7 wrong prunes; requiring 2+ sessions, or 5 sessions, made 1 while still leaving out 512 tools.

## Sources
- sources/repos/microsoft__TokenEconomizer.md: docs/PLUGIN.md; a wrong prune is a tool a later session used; one machine's sessions, one tool catalog, one agent; the authors read a session's prompts as one piece of work

## History
- 2026-11-18 b141: created from the TokenEconomizer repo study
- 2026-11-18 f-b141: verifier b141 (log 19233): also attached evidence+ to keep-loaded-context-small, the idea holding prune-unused-tools-with-reaudit, whose released thresholds this replay measures
