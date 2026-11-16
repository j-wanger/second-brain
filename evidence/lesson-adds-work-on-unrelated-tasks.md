---
name: A harness lesson added work on tasks it was not for
aliases: [default-for-unlisted-cases rule, bundled instruction cost]
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A known-failures list saying "treat any unlisted failure as yours" caused extra work in 4 of 5 sessions on an unrelated control task, against 0 of 5 without it. A bundled lint line raised median time 88 to 156 seconds.

## Sources
- notes/items/arxiv-org-abs-2610-34938.md: retrospective-adaptation study, control tasks; task success never differed by more than one session

## History
- 2026-11-16 b6: created from the retrospective-adaptation study
