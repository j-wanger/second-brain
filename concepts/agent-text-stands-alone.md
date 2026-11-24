---
name: Text an agent leaves in a repository must stand alone
aliases: [session traces in comments, reasoning leakage]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: persist-state-before-context-loss, type: overlaps, why: "shared: a reader without the session tests text for what it silently depends on; differs: there the text replaces history for the same agent, here it is left in the code for later readers"}
---
Comments and notes an agent writes into a repository carry traces of its session, such as plan codes, "this PR" or replies to a reviewer. Check each passage by whether a reader with only the repository can resolve every reference.

## Implementations
- sources/repos/qybaihe__mu.md: .pi/skills/trim-reasoning-leakage.md; a cleanup skill restates each fact so it stands alone and deletes passages with no fact in them (unmeasured)
- sources/repos/scanaislop__aislop.md: a lint rule flags code comments that reference the build plan, spec, task or ticket, or narrate before and after code state, saying such text belongs in PR descriptions and commit messages (unmeasured)
- sources/repos/Piebald-AI__claude-code-system-prompts.md: Claude Code's prompts forbid comments that cite the current task, fix, callers or issue, which belong in the PR description and rot, and comments justifying the change, which talk to the reviewer, not the next reader (unmeasured)

## History
- 2026-11-18 b151: created from the mu repo study; no idea covered agent-written repository text that depends on its writing session
- 2026-11-23 b181: refined with the aislop repo study; statement unchanged
- 2026-11-24 b182: refined with the Claude Code system-prompts archive; statement unchanged
