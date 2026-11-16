---
name: Most agent context files restated what a tool already enforced
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Across agent context files in 100 repositories, restating what a tool already enforces appeared in 62% of files, found by a model at 93% precision; conflicting instructions were found at only 57% precision.

## Sources
- notes/items/addyosmani-com-blog-audit-your-agent-files.md: the smells paper the post links, sections IV-V, as summarized in the note

## History
- 2026-11-16 b40: created from Osmani's agent-file audit post
