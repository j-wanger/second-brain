---
name: "In one setup eval run, installs ending on a settings question missed a 60 s target"
kind: finding
attached_to:
  - {to: finish-unblocked-work-before-asking, as: evidence+}
---
In one setup eval run, each agent-run install ended by asking which search mode or saving setting to use, though defaults existed; the reply session cost 13 to 33 s, and setup missed its 60 s target at 83.8 s.

## Sources
- sources/repos/garrytan__gbrain.md: CHANGELOG; one eval run (wave 2 Cat 41), no repeats, so the 83.8 s is a single reading; setup now relays settings as in effect (the case to avoid)

## History
- 2026-11-23 b180: created from the gbrain repo study (removal lens, note item 50)
