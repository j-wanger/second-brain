---
name: Count how often each context bullet helped or harmed
kind: technique
attached_to:
  - {to: note-is-a-bet, as: technique}
---
The agent lists the context bullet IDs it used; a reflector tags each helpful, harmful or neutral, and per-bullet counters record the tally. Use is self-reported, and in the released code the counters never prune a bullet.

## Sources
- notes/items/arxiv-org-abs-2510-04618.md: ACE generator and reflector; harmful at least helpful only marks a bullet problematic in the curator prompt
- notes/items/gh-ace-agent-ace.md: repo: self-reported bullet_ids and LLM-tagged counts feed only the curator prompt
- notes/items/gh-kayba-ai-agentic-context-engine.md: each rule also records the traces that produced it; counters are evidence, never an automatic removal trigger; removal soft-deletes
- sources/repos/ace-agent__ace.md: a second ACE repo study; only used bullet IDs reach the reflector, and a neutral tag changes no counter

## History
- 2026-11-16 b29: created from ACE
- 2026-11-16 b31: Sources line from the ACE repo; statement unchanged
- 2026-11-16 b31: Sources line from the Agentic Context Engine repo; statement unchanged
- 2026-11-17 b110: Sources line from the ACE repo study
