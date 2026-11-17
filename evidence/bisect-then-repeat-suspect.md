---
name: Find a breaking commit by bisecting, then repeating the suspect
kind: technique
attached_to:
  - {to: small-shards-localize-failures, as: technique}
---
To find the commit that broke a test, walk back to the last pass, bisect the commits between, run the suspect ten times, then confirm a pass on the last stable commit.

## Sources
- notes/items/dropbox-tech-tech-2019-05-athena-our-automated-build-health-management-system.md: Athena's breakage detection; the note: bisect suits many commits between runs, not CI on every push, where the last change is the only candidate

## History
- 2026-11-16 b44: created from Dropbox's Athena post; localizes a failure to one change among many
