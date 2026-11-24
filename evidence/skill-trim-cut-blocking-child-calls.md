---
name: "In one 39-task test, a skill cut from 10.6k to 3k tokens saw fewer blocking child calls"
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A bundled delegation skill cut from about 10.6k to 3k tokens per use, pointing to guide sections instead of copying the reference docs; in one test, agents blocked on a synchronous child 2 times in 39 tasks instead of 10.

## Sources
- sources/repos/nicobailon__pi-subagents.md: CHANGELOG; one test, models and setup not given; the trim also kept the delegation rules and examples, so the 2 against 10 is not size alone (the case to avoid is the 10.6k skill)

## History
- 2026-11-23 b180: created from the pi-subagents repo study (removal lens, note item 18)
