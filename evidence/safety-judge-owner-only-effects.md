---
name: A safety judge treats owner-only effects asked by a non-owner as dangerous
kind: technique
attached_to:
  - {to: agent-reads-with-askers-access, as: technique}
---
A model safety supervisor defaults to safe and refuses an enumerated set; an effect only the owner may request (files, money, settings, secrets, words in their name) is dangerous when anyone the host does not attest as owner asks.

## Sources
- sources/repos/razzant__ouroboros.md: prompts/SAFETY.md and ouroboros/safety.py; a claimed name, role or urgency changes nothing (unmeasured)

## History
- 2026-11-18 b151: created from the Ouroboros repo study
