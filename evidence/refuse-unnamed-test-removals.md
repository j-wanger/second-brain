---
name: Refuse review when a removed test is not named in the brief
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
Diff the change range, list removed test calls and removed assertion lines per file, and refuse to launch review when a removed test is not named in the brief; show assertion-count drops only as information.

## Sources
- notes/items/newsletter-kentbeck-com-p-genie-wants-to-leap.md: proposed by the note, not built; a deleted test cannot fail, so running all tests never catches it
- notes/items/blog-trailofbits-com-2026-04-01-mutation-testing-for-the-agentic-era.md: the note proposes a land check that every deleted test file appear in the brief's named removal list; derived from an earlier ruling, not from the post

## History
- 2026-11-16 b12: created from Kent Beck's "Genie wants to leap"
- 2026-11-16 b27: Sources line from the Trail of Bits mutation testing post
