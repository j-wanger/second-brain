---
name: Each audit leaves a hashed verdict a verifier rechecks
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Each mandatory audit writes a verdict, one of PASS, WARN, FAIL, NOT_APPLICABLE, BLOCKED or ERROR and never a silent skip, with a SHA256 of each input; a verifier rehashes the inputs and fails a stale verdict.

## Sources
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: skills/shared-references/assurance-contract.md, tools/verify_paper_audits.sh; unmeasured

## History
- 2026-11-18 b163: created from a second ARIS repo study; binds each audit verdict to its inputs and rules out a silent skip
