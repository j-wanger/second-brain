---
name: Roll context over with no summary, giving the agent window, recall and note tools
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
At compaction, hide the old suffix without summarizing it, only if every fingerprint matches (fail closed), and give the agent tools to open a new window, check remaining capacity, recall history in bounded pieces and write capped notes.

## Sources
- notes/items/gh-narumiruna-pi-extensions.md: pi-context-management; off by default, the README warns it can lose detail, and it depends on the model saving notes

## History
- 2026-11-16 b53: created from pi-extensions
