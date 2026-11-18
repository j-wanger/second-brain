---
name: An agent repeated its own earlier rule break in every follow-up session
kind: finding
attached_to:
  - {to: own-unchecked-output-compounds, as: evidence+}
  - {to: examples-obey-their-rules, as: evidence+}
---
With a rule held only as prose, the agent repeated the same break in every follow-up session, copying its own earlier code.

## Sources
- sources/repos/clirimajeti__codemyrules.md: observed in the 124-session rule-placement experiment; one module, two rules

## History
- 2026-11-17 b119: created from the codemyrules repo study
- 2026-11-17 f-b119: verifier b119 (log 16658): attached evidence+ to own-unchecked-output-compounds (the agent conditioned on its own earlier unchecked code); examples-obey-their-rules kept
