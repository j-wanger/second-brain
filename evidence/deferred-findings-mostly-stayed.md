---
name: Deferred review findings mostly stayed deferred
status: dropped
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
In one project's known-bug record, 2,060 distinct deferred-finding lines were written since 2026-10-21 and 1,850 remain; about 188 are gone with no near-identical line left.

## Sources
- notes/items/gh-google-eng-practices.md: the note author's count; fixes and feature cuts not separated; one project, where deferral was the intended outcome

## History
- 2026-11-16 b45: created from Google's code review guide
- 2026-11-16 f-b45: dropped (verifier b45, log 6602): deferred findings are not exceptions hiding checks, and the source calls their staying the intended outcome; no idea about deferred cleanup exists (store_gap logged)
