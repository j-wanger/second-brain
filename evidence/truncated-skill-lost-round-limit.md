---
name: A skill cut after compaction lost its fix-round limit
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
After compaction one host re-attaches each skill cut at 20,000 characters; in one reported session a skill lost its five-round fix limit this way and ran 18 fix rounds on one task.

## Sources
- sources/repos/obra__superpowers.md: RELEASE-NOTES.md and tests/skill-size/test-skill-size.sh; one reported session

## History
- 2026-11-18 b145: created from the superpowers repo study
