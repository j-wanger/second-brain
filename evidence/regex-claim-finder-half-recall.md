---
name: A regex claim finder over agent prose found about half the claims
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
Regex rules extracting claims from agents' final prose reached precision 0.937 with recall of about 0.5.

## Sources
- notes/items/gh-azimuth-labs-git-agent-trace-integrity.md: claims.py; the note: where the report format is controlled, require structured claims instead

## History
- 2026-11-16 b44: created from agent-trace-integrity; parsing free text missed half of what code needed to read
