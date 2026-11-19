---
name: A guides-and-sensors harness lifted the cheaper model and only cost the frontier one
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: mixed}
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
With 10 runs per arm on one task, a harness of guides and sensors took a cheaper model from 3/10 to 10/10 accepted; a frontier model was 10/10 either way but used 11.3M against 1.08M tokens, 19m53s against 6m51s.

## Sources
- notes/items/martinfowler-com-articles-are-harnesses-worth-the-cost-html.md: Naresh Jain, GPT-6 Luna and Sol; cost $2.679 against $0.406 for Sol; one greenfield task, guides and sensors bundled, authoring cost excluded, author sells the tool

## History
- 2026-11-16 b54: created from Are Harnesses Worth the Cost?
- 2026-11-16 m-b51: pair-guides-with-sensors attachment moved to enforce-advice-at-action-points (the idea was dropped in f-b48 as a rival of enforce-advice-at-action-points; the b54 lane attached it after the drop)
- 2026-11-16 f-fix-b55: also attached as evidence- to enforce-advice-at-action-points (verifier fix-b55, missed b54 log 8086): the frontier model reached 10/10 with no guides or sensors; the signed-off statement says only that agents often repeat a mistake, which this does not contradict, so no rewording is proposed
- 2026-11-18 x: attached both for and against enforce-advice-at-action-points; now one mixed attachment (owner ruling: mixed type)
