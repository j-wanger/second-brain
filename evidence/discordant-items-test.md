---
name: Compare two systems on the items where they disagree
aliases: [McNemar test, exact sign test on discordant items]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
For two systems scored on the same items, test only the discordant items (one right, one wrong) with McNemar's test. Power depends on the accuracy gap and the agreement rate; few discordant items leave little power.

## Sources
- notes/items/arxiv-org-abs-2010-06595.md: Card et al. Section 3.1; the note author's sign test: power about 0.33 for 24 items, 40% discordant, 75% wins
- notes/items/arxiv-org-abs-2609-17394.md: exact two-sided binomial on discordant cells: at least 6, all one way, for p < 0.05; five of five gives p = 0.0625
- notes/items/gh-controllablemodel-swe-skills-bench.md: a +0.3 pp mean hid about 300 discordant cells; report runs per arm, discordant counts, exact sign test
- notes/items/arxiv-org-abs-2602-07150.md: runs per arm and discordant counts, never a single-run delta
- notes/items/gh-intel-dokimi.md: dokimi's McNemar returns no p-value, not no effect, when nothing is discordant, and flags pseudo-replication
- notes/items/gh-affaan-m-ecc.md: paired exact McNemar
- notes/items/arxiv-org-abs-2610-28667.md: per seeded fault, ties dropped, Holm-corrected
- notes/items/arxiv-org-abs-2610-10263.md: exact McNemar with Holm across agents on matched sequential and parallel runs
- notes/items/arxiv-org-abs-2602-07900.md: exact McNemar tests on paired per-task outcomes between prompt variants
- notes/items/neurips-cc-virtual-2026-169590.md: reports discordant pairs and an exact paired McNemar test on about 90 tasks
- notes/items/gh-cryer-agent-eval.md: agent-eval's merge gate replays one case suite on base and PR and runs exact McNemar on the flipped cases; unmeasured
- notes/items/gh-sambowyer-bayes-evals.md: a Bayesian analog over discordant cells, P(p > 0.5) for p ~ Beta(T+1, U+1), as a readable cross-check; inferred close to the one-sided sign test
- notes/items/aclanthology-org-p18-1128.md: Dror et al. 2018 list McNemar for paired 2x2 outcomes; the note infers its exact form on few discordant cells is the binomial sign test (not stated by the paper)
- notes/items/arxiv-org-abs-2606-15689.md: the note's habit for comparing reviewer models: replay real past changes with known findings and run an exact sign test on the items where the models disagree
- sources/repos/Adkid-Zephyr__resolution-audit.md: p11 sizing rule, separation needs d >= 1.96*sqrt(m) on m discordant items
- sources/repos/cryer__agent-eval.md: cli.py counts flips each way between baseline and candidate per case, runs exact McNemar beside a paired bootstrap interval, and exits 2 to block on a significant drop; unmeasured

## History
- 2026-11-16 b7: created from With Little Power Comes Great Responsibility
- 2026-11-16 b7: Sources line from the SWE-bench convergence audit; statement now gives the minimum discordant count (minimal edit of an unsigned b7 statement)
- 2026-11-16 b8: Sources line from SWE-Skills-Bench; statement unchanged
- 2026-11-16 b8: Sources line from dokimi; statement unchanged
2026-11-16 f-b7: statement restored to the agreement-rate sentence; the minimum discordant count moved to the 2609.17394 Sources line (verifier b7: the b7 edit dropped source 1's main point)
- 2026-11-16 f-b8: dokimi Sources line no longer gives a 6-pair minimum (verifier b8: the note ties that minimum to the Wilcoxon track, not McNemar)
- 2026-11-16 b17: On Randomness in Agentic Evals added to the SWE-Skills-Bench Sources line (body at cap); statement unchanged
- 2026-11-16 f-b17: On Randomness in Agentic Evals split onto its own Sources line (verifier b17: the +0.3 pp and 300-cell figures are SWE-Skills-Bench's alone); statement unchanged
- 2026-11-16 f-b17: other Sources glosses shortened for room (some detail cut); statement unchanged
- 2026-11-16 b20: Sources line from ECC's GateGuard evaluation; four earlier lines tightened to fit the body cap
- 2026-11-16 b27: Sources line from the independent verifier study; one earlier gloss tightened to fit the body cap
- 2026-11-16 b43: Sources line from the dynamic-concurrency study; statement unchanged
- 2026-11-16 b50: Sources line from the agent-written tests study; statement unchanged
- 2026-11-16 b68: Sources line from agent-eval
- 2026-11-16 b69: attached the bayes_evals repo
- 2026-11-17 b76: Sources line from the Hitchhiker's Guide to significance testing
- 2026-11-17 b82: Sources line from the LLM code review bake-off
- 2026-11-17 b86: Sources line from the resolution-audit repo
- 2026-11-17 b120: Sources line from the agent-eval repo study; statement unchanged
