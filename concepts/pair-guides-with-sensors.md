---
name: Pair each guide with a sensor
status: dropped
aliases: [feedforward and feedback, guides and sensors, harness controls]
kind: principle
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: repeated-mistakes, role: also}
relations:
  - {to: enforce-advice-at-action-points, type: overlaps, why: "shared: advice in text alone is not enough; differs: this one splits every control into before-the-act guides and after-the-act sensors and asks for both"}
  - {to: feedback-names-the-failure, type: supports, why: "a sensor is what returns the failure the agent corrects from"}
---
Steer an agent with guides that act before it acts (instructions, examples) and sensors that check after (tests, linters, reviewers). Guides alone never learn whether they worked; a sensor lets the agent self-correct.

## Implementations
- notes/items/martinfowler-com-articles-harness-engineering-html.md: two axes, guides versus sensors and computational (tests, linters; seconds) versus inferential (review agents, judges; slower, non-deterministic); a framework with no measurements
- notes/items/martinfowler-com-articles-harness-engineering-html.md: fast computational sensors run on every change beside the agent, expensive ones (mutation testing, broad review) after integration, drift and runtime sensors continuously (unmeasured)
- notes/items/openhands-dev-blog-20260506-the-verification-stack.md: stacked sensors (a trained critic before push, a review agent, a QA agent, an iterate loop) let the agent fail early so humans see only changes worth merging (vendor claim)
- notes/items/gh-sverweij-dependency-cruiser.md: dependency-cruiser turns architecture rules kept in heads and wiki pages, where they rot, into data checked on every build that reports named violations (unmeasured)
- notes/items/martinfowler-com-articles-are-harnesses-worth-the-cost-html.md: the author concludes model tier changes when sensors run, not whether an independent gate is needed: one final gate for a frontier model, sensors throughout for a cheaper one; no final-gate-only arm was run (unmeasured)

## History
- 2026-11-16 b48: created from Böckeler's harness-engineering article; no idea split harness controls into guides and sensors
- 2026-11-16 b48: refined with OpenHands' verification-stack post; statement unchanged
- 2026-11-16 b53: refined with dependency-cruiser; statement unchanged
- 2026-11-16 b54: failure-mode-names-its-detector (technique) attached from PR-Agent; statement unchanged
- 2026-11-16 b54: refined with Are Harnesses Worth the Cost?; harness-lifted-cheap-model-only (evidence+) and validate-examples-against-specs (technique) attached; statement unchanged
- 2026-11-16 f-b48: dropped as a rival node (verifier b48, log 7101): enforce-advice-at-action-points and self-correction-needs-external-signal already hold it; Böckeler lines moved to enforce-advice-at-action-points, the OpenHands line to union-of-checkers-catches-more
