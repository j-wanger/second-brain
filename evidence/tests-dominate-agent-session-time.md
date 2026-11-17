---
name: Test and check commands took the largest share of coding-agent session time
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Timing each tool call over 89 coding-agent sessions (57.3 hours): test and check commands took 48.8%, model turns 31.6%, reading and search 19.3%, git 0.2%, edit and write calls 0.1%.

## Sources
- notes/items/eachlabs-ai-blog-we-timed-our-coding-agents-92-of-the-work-happened-before-code-.md: the note author's one-off script; builder and reviewer sessions mixed, parallel calls may double count, labels from a regex

## History
- 2026-11-16 b44: created from the each::labs agent-timing post; measures each part's share before choosing what to speed up
