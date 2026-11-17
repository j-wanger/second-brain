---
name: Split agent time into buckets from existing session logs
kind: technique
attached_to:
  - {to: judge-part-changes-by-whole-run, as: technique}
---
Split agent work time into a few buckets (information, code and test, authoring, orchestration, wait) by timing each tool call in existing timestamped session logs and labelling it, not by having agents write time logs.

## Sources
- notes/items/eachlabs-ai-blog-we-timed-our-coding-agents-92-of-the-work-happened-before-code-.md: the note's version: read from logs, since hand-written logs are self-reported and add prompt weight
- notes/items/eachlabs-ai-blog-we-timed-our-coding-agents-92-of-the-work-happened-before-code-.md: the post's original: each work slice gets a hand-written entry with a start stamp, minutes per bucket, errors and next action, plus a rollup

## History
- 2026-11-16 b44: created from the each::labs agent-timing post; measures each part's share of the run
