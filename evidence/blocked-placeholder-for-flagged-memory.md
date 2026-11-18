---
name: A flagged memory entry is replaced in context by a visible placeholder
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Scan memory and re-injected content with regexes; on a hit, inject a visible blocked placeholder naming the matched patterns, keep the raw text on disk for a person, and read a clean scan as no known-bad strings, never safe.

## Sources
- sources/repos/wanshuiyin__Auto-claude-code-research-in-sleep.md: tools/threat_scan.py, skills/shared-references/injection-hygiene.md; unmeasured

## History
- 2026-11-18 b163: created from a second ARIS repo study; guards memory re-injection while leaving the raw entry for a person
