---
name: Run the current system against itself for a noise floor
aliases: [A/A control, champion vs champion]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Before trusting a paired test of a variant, run the current system against itself on the same split and count discordant cells. That count is the noise floor a variant must beat.

## Sources
- notes/items/gh-controllablemodel-swe-skills-bench.md: proposed by the note after counting discordant cells; not run
- notes/items/gh-garrytan-g-harness-evals.md: a search loop keeps a change only if it beats a noise floor from re-running the unchanged candidate
- notes/items/2020-icse-conferences-org-details-icse-2020-software-engineering-in-practice-2-m.md: proposed by the note: rerun the champion on the same cells; flipping cells are noise, counted before the sign test; untested
- notes/items/arxiv-org-abs-2602-07150.md: proposed: an A/A run of the champion; not measured
- notes/items/arxiv-org-abs-2108-13264.md: proposed by the note: 5 self-versus-self repeats; significant wins mean the rule selects noise
- notes/items/arxiv-org-abs-2611-01135.md: same-day base-prompt reruns set a +/-.007 noise band
- notes/items/gh-allenai-signal-and-noise.md: proposed: k champion repeats as noise term; untested
- notes/items/thinkingmachines-ai-blog-defeating-nondeterminism-in-llm-inference.md: proposed: per-cell flip rate over k unchanged runs
- notes/items/vercel-com-blog-agents-md-outperforms-skills-in-our-agent-evals.md: three A/A batches set the noise floor before the A/B wording test, judged by Fisher's exact test
- notes/items/gh-lloydjf-ratchet.md: each contested pair is replayed once with the unchanged parent skill; if that control also diverges, the pair passes as a noisy task
- sources/repos/skillberry-ai__cap-evolve.md: docs/MEASUREMENT_FINDINGS.md: two byte-identical arms with the same seeds, at the load you intend to gate at, give the bar; cheap, and it invalidates most small accepts

## History
- 2026-11-16 b8: created from SWE-Skills-Bench
- 2026-11-16 b9: Sources line from g-harness-evals
- 2026-11-16 b15: Sources line from Apple's flaky-test ranking paper
- 2026-11-16 b15: Sources line from Deep RL at the Edge of the Statistical Precipice
- 2026-11-16 b17: On Randomness in Agentic Evals added to the ICSE 2020 note's Sources line (body at cap); statement unchanged
- 2026-11-16 f-b17: On Randomness in Agentic Evals split onto its own Sources line (verifier b17: the per-cell entropy step is the ICSE note's alone); statement unchanged
- 2026-11-16 f-b17: other Sources glosses shortened for room (some detail cut); statement unchanged
- 2026-11-16 b19: Sources line added from the prompt-search null-result paper; older Sources lines shortened for room, content kept
- 2026-11-16 b20: Sources line from the signal-and-noise repo
- 2026-11-16 b25: Sources line from Thinking Machines' nondeterminism post; one earlier gloss shortened for room
- 2026-11-17 b68: Sources line from Ratchet
- 2026-11-18 b156: Sources line from the cap-evolve repo study
