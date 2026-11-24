---
name: For a multi-turn agent, shadow only single-turn parts with tools stubbed, and use a canary for whole-session behaviour
kind: technique
attached_to:
  - {to: stage-harness-change-live, as: technique}
---
A shadow run of a multi-turn agent diverges from the live conversation after the first differing response. Shadow the single-turn parts, stub or restrict tools to read-only, and rely on canary exposure for anything that depends on a full session.

## Sources
- sources/web/arize-com-glossary-shadow-deployment.md: vendor glossary with no author, date or data; states the mechanism without measuring it

## History
- 2026-11-24 b189: created from Arize's shadow deployment glossary entry, against stage-harness-change-live
