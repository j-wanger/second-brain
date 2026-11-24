---
name: Judge a review surface by reviewers' accuracy, not speed, confidence or liking
aliases: [review UI accuracy test, review surface evaluation, satisfaction is not oversight]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: measure-tool-benefit-not-perceived, type: contrasts, why: "shared: users' sense of a tool's benefit is not the measure; differs: that one makes timed speed the measure of a tool, here speed is itself a misleading measure of a review surface"}
  - {to: approval-counts-as-oversight-only-when-tested, type: supports, why: "a review surface that raises speed or confidence without accuracy produces approvals that are not a real check"}
---
Judge a review surface for agent work by its reviewers' accuracy on items whose correct verdict is known, including wrong output, not by review speed, reviewer confidence or ratings, which can improve while accuracy does not.

## Implementations
- sources/web/arxiv-2602-16844.md: a trace-review interface for web-agent runs was tested on reviewers' speed, accuracy and confidence, and only accuracy showed it did not help

## Notes
- Both samples are small or crowd-based (n=12; N=199 on a nutrition-style task); neither planted errors, so the known verdicts came from the tasks' ground truth.

## History
- 2026-11-24 b187: created in the b187 promotion pass from two independent web sources (MSR 2026, Harvard CSCW 2021); closes holds log 23497 and 23494. Stated as accuracy on known verdicts, not detection of planted errors, per the f-b186 correction (log 23519). Theme review-surface (owner's new theme) is not yet in the lint's theme list, so verification stands in.
