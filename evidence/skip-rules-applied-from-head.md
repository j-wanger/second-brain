---
name: A commit that edits the review skip rules is reviewed under the old rules
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Read the reviewer's skip-rules file from committed history; when a commit changes it, review that commit under the HEAD version, so one commit cannot both loosen the rules and hide changes under them.

## Sources
- sources/repos/rladr-org__reviewer-agent.md: README "delayed application" of the ignore file; staged edits take effect on the next commit; unmeasured

## History
- 2026-11-18 b153: created from the reviewer-agent repo study
