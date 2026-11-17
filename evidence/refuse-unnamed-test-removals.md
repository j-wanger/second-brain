---
name: Refuse review when a removed test is not named in the brief
kind: technique
attached_to:
  - {to: restraint-needs-a-missing-permission, as: technique}
---
Diff the change range, list removed test calls and removed assertion lines per file, and refuse to launch review when a removed test is not named in the brief; show assertion-count drops only as information.

## Sources
- notes/items/newsletter-kentbeck-com-p-genie-wants-to-leap.md: proposed by the note, not built; a deleted test cannot fail, so running all tests never catches it

## History
- 2026-11-16 b12: created from Kent Beck's "Genie wants to leap"
- 2026-11-16 b27: Sources line from the Trail of Bits mutation testing post
- 2026-11-16 f-b27: Trail of Bits Sources line removed (verifier b27, log 3505): it cited the note author's own earlier project ruling, not the post; moved to the project's applies.md
- 2026-11-16 b39: Sources line added from the Piranha study
- 2026-11-16 b41: Sources line from the agent PR review-effort paper
- 2026-11-16 b40: Sources line from Uber's AutoClean post
- 2026-11-16 f-b39: Piranha Sources line removed (verifier b39, log 5406): Piranha does not do this; the note author proposal is held as the a project applies line
- 2026-11-16 f-b40: Sources line from uber-com-us-en-blog-ai-code-cleanup removed (verifier b40, log 5809): the land-time check is the note's plan for a project; Uber does not do it
- 2026-11-16 f-b41: 2601-00753 Sources line removed (verifier b41, log 5676): reporting deleted tests is the note author's proposal, not a refuse rule from the paper; as f-b27 did
- 2026-11-16 b65: Sources line from the Proof-or-Stop paper
- 2026-11-17 f-b65: Sources line removed (verifier b65, log 10044): the line was the project's briefs and the note's land-check plan, already in the applies line; the paper has no test-removal check
