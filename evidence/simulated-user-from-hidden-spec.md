---
name: A simulated user answers only from the hidden spec
kind: technique
attached_to:
  - {to: freeze-memory-before-scoring, as: technique}
---
Give a simulated user the full spec and have it answer only from that text, say it lacks the information otherwise, and stop after 3 turns.

## Sources
- notes/items/arxiv-org-abs-2502-13069.md: FakeUser class
- notes/items/arxiv-org-abs-2602-10525.md: LHAW ask_user tool backed by a model holding the full prompt and removed values, answering only about the removed segments (no turn cap stated)
- sources/repos/Simplified-Reasoning__Pi-Bench.md: the reply prompt lets the persona shape only tone and wording, never add facts beyond the one intent revealed; no turn cap, it stops when no intent remains
- sources/repos/sani903__InteractiveSWEAgents.md: FakeUser holds the full issue and hints, answers questions tied to that issue in character, and after 3 turns tells the agent to continue; unmeasured here
- sources/repos/scaleapi__lhaw.md: repo study, ask_user tool server; the full task reaches it through a base64 environment variable kept out of the agent's filesystem; no turn cap stated

## History
- 2026-11-16 b49: created from Ambig-SWE
- 2026-11-17 b105: Sources line from the Pi-Bench repo study
- 2026-11-18 b153: Sources line from the InteractiveSWEAgents repo study; statement unchanged
- 2026-11-18 b154: Sources line from the LHAW repo study; statement unchanged
