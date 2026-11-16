---
name: Coding agents never opened any needed file on about a third of samples
kind: finding
attached_to:
  - {to: separate-retrieval-from-use, as: evidence+}
---
In logged coding-agent runs, the agent never touched any gold file on 27-35% of file-retrieval samples.

## Sources
- notes/items/arxiv-org-abs-2607-24882.md: logged agent runs over 427 samples from 25 repos

## History
- 2026-11-16 b30: created from Agent Retrieval Bench
