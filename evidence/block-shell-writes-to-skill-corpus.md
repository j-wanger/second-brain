---
name: A hook blocks shell writes into the skill corpus
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
  - {to: permission-rules-match-the-harm, as: technique}
---
A pre-tool-use hook blocks shell commands that write into the skill corpus (redirection, tee, sed -i, cp, mv), since a tool allowlist cannot stop a redirect; it is casual-path prevention, not a sandbox.

## Sources
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: templates/claude-hooks/corpus_write_guard.py; unmeasured

## History
- 2026-11-18 b163: created from a second ARIS repo study; closes the shell route around a missing write tool
- 2026-11-19 b168: attached to permission-rules-match-the-harm as technique (promotion pass): a tool allowlist cannot stop a redirect into a protected path, so the rule names the write
