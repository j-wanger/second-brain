---
name: One harness silently discarded a deny another enforced
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
The same deny verdict blocks in one agent harness and is silently discarded in another. Docs claimed a subagent-stop gate worked while upstream discarded the verdict, so policies on that event enforced nothing for months.

## Sources
- notes/items/gh-failproofai-failproofai.md: failproofai's own account in enforcement-capability.ts and docs history

## History
- 2026-11-16 b45: created from the failproofai study
