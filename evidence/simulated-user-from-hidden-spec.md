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
- sources/repos/scaleapi__lhaw.md: repo study, ask_user tool server; the full task reaches it through a base64 environment variable kept out of the agent's filesystem; no turn cap stated
- sources/repos/sierra-research__tau-bench.md: tau_bench/envs/user.py; reveals the instruction stepwise and ends by a stop token, not a turn cap; a verify variant regenerates a user turn up to 3 times until a model supervisor accepts it (unmeasured)

## History
- 2026-11-16 b49: created from Ambig-SWE
- 2026-11-17 b105: Sources line from the Pi-Bench repo study
- 2026-11-18 b153: Sources line from the InteractiveSWEAgents repo study; statement unchanged
- 2026-11-18 b154: Sources line from the LHAW repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20435): this FakeUser takes hints and files as well as the issue and has no say-it-lacks-the-information rule, so it does not answer only from the hidden spec; sani903__InteractiveSWEAgents line removed and not moved, since simulated-user-saw-fix-location already records this leak from the Ambig-SWE paper note, whose own code this repository is; statement unchanged
- 2026-11-18 f-b155: verifier b155 (log 20682): Sources line from the tau-bench repo study, moved from the retired simulated-user-reveals-stepwise; statement unchanged
- 2026-11-18 f-fix-b159: verifier fix-b159 (log 21545): the tau-bench Sources line restored to the retired simulated-user-reveals-stepwise line in full, with the supervisor-verified regeneration claim and the unmeasured tag that f-b155 dropped; statement unchanged
