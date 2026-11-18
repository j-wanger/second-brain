---
name: The same tool-text rewording helped one model and not others
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Rewording a redirect deny from "blocked" to "redirected" cut Opus 4.6 capitulation from 6/6 to 0/6, left Sonnet at 6/6 and mildly hurt Haiku; heavy framing raised one tool's small-model parameter fidelity, 5/5 vs 3/5.

## Sources
- sources/repos/mksglu__context-mode.md: docs/adr/0002 and 0003; 38 A/B trials over 6 probes, 6 trials per stress cell; the cited audit file is not in the repo

## History
- 2026-11-18 b142: created from the context-mode repo study
