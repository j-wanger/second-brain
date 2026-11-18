---
name: "Agents follow what memory tells them, errors included"
kind: finding
attached_to:
  - {to: note-is-a-bet, as: evidence+}
  - {to: pair-values-with-checkable-correlate, as: evidence+}
aliases: [experience-following, error propagation, compliance trap]
---
Agents copy retrieved past runs and follow plausible memory advice, wrong or not, and rarely recover after following it. Wrong advice is adopted more readily than right advice, because it is new to the model. Stored outputs spread the error.

## Sources
- notes/items/arxiv-org-abs-2505-16067.md: memory-management study logs prediction-to-memory distance and isolates propagation with an error-free memory variant
- notes/items/arxiv-org-abs-2604-14004.md: Memory Transfer Learning names misleading anchors from similar-looking memories as a main cause of harm in coding agents
- notes/items/arxiv-org-abs-2607-10608.md: Compliance Trap injects fixed DO/DON'T memory, helpful or conflicting, and measures compliance at step 1 and damage given compliance against a paired no-memory run
- notes/items/gh-intel-dokimi.md: a plausible wrong value planted in a skill was repeated in 85-94% of cases (33-skill study; human gold sheets not yet filled in)
- notes/items/arxiv-org-abs-2602-08316.md: SWE Context Bench: summaries help when correctly selected but mislead when irrelevant; agents copy errors from unfiltered past trajectories

## History
- 2026-11-15 b1: created from the memory-management study, partial overlap with abstract-over-concrete-memory
- 2026-11-15 b2: refined with Memory Transfer Learning; statement unchanged; a coding-agent instance, weakening the short-task condition
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-15 b3: refined with the Compliance Trap; widened from copying similar past runs to following any memory advice, with weak recovery and higher adoption of wrong advice; name changed to match; the long-task condition reversed (effect grows with steps)
- 2026-11-16 s2: moved from concepts/ to evidence/ as a finding attached to note-is-a-bet (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 b8: Sources line from dokimi; statement unchanged
- 2026-11-16 b50: Sources line from SWE Context Bench; statement unchanged
- 2026-11-18 f-b132: also evidence+ on pair-values-with-checkable-correlate, replacing the dropped rival planted-skill-values-adopted (verifier b132, log 18272)
