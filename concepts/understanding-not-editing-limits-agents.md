---
name: Coding agents are limited by understanding code, not editing it
aliases: [code understanding bottleneck, lines edited as a difficulty proxy]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: give-the-located-target, type: supports, why: "if reading and understanding is the hard part, handing over where the edit goes removes much of the difficulty"}
  - {to: human-time-is-a-chosen-difficulty-scale, type: overlaps, why: "shared: a size or length proxy is a weak gauge of how hard a task is for an agent; differs: here lines edited, there human time and who set it"}
---
For tool-using coding agents, understanding code, not editing it, is the hard part: lines edited can be a poor gauge of difficulty, and size alone is often scripted around. The measured link to failure is weak so far.

## Implementations
- notes/items/arxiv-org-abs-2610-10610.md: count Read and Analyze tool calls before the first edit, per run, as a cheap trace diagnostic from rules on tool names (the note's inference, unmeasured)
- notes/items/gh-multi-swe-bench-multi-swe-bench.md: the note judges that issue tasks in big repos such as svelte and material-ui measure repository navigation more than the capability under test (unmeasured)
- notes/items/arxiv-org-abs-2506-00172.md: ask a repair agent to name the function it thinks is wrong before editing, inferred from localization predicting success (unmeasured)

## History
- 2026-11-16 b63: created from CABRA (Code Understanding is a Bottleneck for Coding Agents); no idea covered what makes a coding task hard for agents
- 2026-11-16 b70: refined with Breakpoint; statement reworded: 'is a poor gauge' to 'can be a poor gauge', since function length predicted rewrite success (function-length-carried-repair-difficulty)
- 2026-11-17 f-b63: statement reworded (verifier b63, logs 9798, 9799): 'difficulty tracks how much code it must read' is contradicted by the source's main result (tool-using agents scripted around size); now says understanding is the hard part and size alone is often scripted around, so agents-script-around-code-size stays evidence+ and needs no evidence-
- 2026-11-17 b68: refined with Multi-SWE-bench; statement unchanged
- 2026-11-17 m-b67: parallel lanes left two History sections and two statements (b70 and f-b63 rewordings); combined into one statement that keeps f-b63's wording with b70's 'can be a poor gauge'
- 2026-11-17 b74: unsolved-issues-bigger-gold attached as evidence- from the SWE-bench Verified patch audit; statement unchanged, since 'can be a poor gauge' and 'weak so far' do not assert the disputed part as settled
- 2026-11-17 b79: overlaps relation added to human-time-is-a-chosen-difficulty-scale (new, from the METR time horizon paper); statement unchanged
- 2026-11-17 b79: lines-deleted-and-hunks-predicted-failure attached as evidence- from the issue-resolution difficulty paper; statement unchanged, since "can be a poor gauge" does not assert the disputed part as settled
- 2026-11-23 b181: gold-edits-grew-agent-patches-lagged attached as evidence- from the APR agents study repo; statement unchanged, since "can be a poor gauge" does not assert the disputed part as settled
- 2026-11-24 b184: patch-transformation-led-difficulty-predictors attached as evidence- from the DARE difficulty paper; statement unchanged, since "can be a poor gauge" does not assert the disputed part as settled
