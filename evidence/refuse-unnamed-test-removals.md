---
name: Refuse review when a removed test is not named in the brief
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
Diff the change range, list removed test calls and removed assertion lines per file, and refuse to launch review when a removed test is not named in the brief; show assertion-count drops only as information.

## Sources
- notes/items/newsletter-kentbeck-com-p-genie-wants-to-leap.md: proposed by the note, not built; a deleted test cannot fail, so running all tests never catches it
- notes/items/gh-uber-piranha.md: proposed for removal lanes: list test cases the diff removes and fail on any the brief does not name; not built
- notes/items/arxiv-org-abs-2601-00753.md: proposed: report deleted test files and cases at the first build against the brief's allowed-deletion list; the paper finds a test-touch flag adds signal beyond size
- notes/items/uber-com-us-en-blog-ai-code-cleanup.md: proposed land-time check: list deleted test files and removed test titles, refuse unless the brief's may-delete list names each; not built

## History
- 2026-11-16 b12: created from Kent Beck's "Genie wants to leap"
- 2026-11-16 b27: Sources line from the Trail of Bits mutation testing post
- 2026-11-16 f-b27: Trail of Bits Sources line removed (verifier b27, log 3505): it cited the note author's own earlier project ruling, not the post; moved to the project's applies.md
- 2026-11-16 b39: Sources line added from the Piranha study
- 2026-11-16 b41: Sources line from the agent PR review-effort paper
- 2026-11-16 b40: Sources line from Uber's AutoClean post
