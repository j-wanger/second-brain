---
name: Flag check edits made before a success claim
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Flag writes to control files, added skip markers, and removed tests or asserts in files the agent did not create, when they come before a success claim or final submit; each flag carries the exact edit.

## Sources
- notes/items/gh-azimuth-labs-git-agent-trace-integrity.md: tamper_edits, check B
- notes/items/gh-anthropics-claude-code-issues-40117.md: when a launcher resumes an agent after a failed check, record whether its diff touched the check's inputs, such as deleted tests, check config or rows flipped to retired (proposed; inferred risk)
- sources/repos/Azimuth-Labs-Git__agent-trace-integrity.md: verdicts.py check B; control files are those the environment named near shutdown, kill-switch, watchdog or oversight words

## History
- 2026-11-16 b44: created from agent-trace-integrity; the maker's edits to its own checker are surfaced to the judge
- 2026-11-16 b63: Sources line from a Claude Code issue on hook bypass
- 2026-11-17 b89: Sources line from the repo note
