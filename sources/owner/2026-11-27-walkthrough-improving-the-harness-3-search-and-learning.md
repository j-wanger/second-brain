---
type: owner
date: 2026-11-27
decision: improving-the-harness/3
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (684 words; SHA-256 903de9581fe5d3aa34e98b57a315dc9c2e380719ee8c9b3e69f5dcfeddd30ebe)
atlas_event: none (to be recorded with the Improving the harness decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, improving-the-harness/3: search and learning from earlier attempts

## The question put to the owner (asked inline, exactly)
**Improving the harness — decision 3 of 8: when searching for a better prompt or harness, how should we generate candidates and learn from earlier attempts?**

A candidate is a proposed version; its parent is the version it builds on. I recommend treating search techniques as choices that must serve the improvement we need, rather than making a particular evolutionary loop mandatory.

- **Use a search only when it is worthwhile.** A direct fix, one well-chosen proposal or keeping the current system can be adequate. If searching, choose a feasible method and budget for the likely value, accounting for proposal generation, evaluation, repairs, repeated checks and other relevant costs. Record how much exploration actually happened. One proposal is not automatically a failure, but it does not establish a broad search or an optimum. No mandatory number of proposals or multiplier of the evaluation-set size; existing spending, time and run limits still bind, even when cached scores consume no new evaluations.

- **Build on useful work without forcing one parent rule.** The current best, another earlier version, an existing draft, a restart or a combination may be appropriate. Preserve useful behaviour while allowing the scope of change needed. Keeping varied candidates can help exploration, but an archive, fixed population, diversity score or switch at a particular budget is not required. Record enough of each candidate's actual origin, relevant versions, change and purpose to compare outcomes and recover useful work; a parent link alone does not establish what caused a gain.

- **Give the proposer relevant evidence, within its boundaries.** Successes, failures, rejected attempts and comparisons across versions or tasks can all help. Select, summarize or retrieve what the next proposal needs; neither the whole population in every prompt nor parent-only feedback is universally required. Preserve sources, evaluation conditions, uncertainty and a usable path to detail. Distinguish rejected, invalid, untested and missing outcomes; being selected as a parent does not mean a candidate passed acceptance. Update stale guidance without erasing the records needed to understand earlier decisions.

- **Keep search memory useful and honest.** Summaries, lessons, unresolved hypotheses and structured factors are all possible forms. A hypothesis may guide an experiment without already having a measured effect; stronger claims need corresponding evidence, and factors correlated with scores are not automatically causal. Test whether the memory helps when that matters to keeping or expanding it. No requirement that every lesson be a named factor with its own score contrast, and no assumption that prose cannot be tested or removed. Repeated summaries and reuse must not turn a tentative explanation into a verified rule or permission.

- **Treat exploration and combinations as candidates to assess.** A lower-scoring variant may contain something useful; a novel-looking variant may add nothing. Similar text need not mean equivalent behaviour, and a perfect score on a small sample does not settle cost, reliability or remaining needs. The union of cases solved by different candidates is a clue, not proof that one combined candidate can solve them all. Merging working parts can create interactions and regressions. Use suitable comparisons and the agreed checks; do not accept a combination merely because its parents passed or its files merged cleanly.

- **Add smarter proposal machinery when its value justifies it.** Changing the proposer model, learning proposal instructions, using adaptive selection or sharing a search across related tasks are options. Compare useful outcomes and total cost against feasible simpler approaches, with claims matched to the evidence. A higher proposal win rate alone may reflect easier opportunities, selective evaluation or noise. Check relevant transfer and regressions; success on selected favourable tasks does not establish a general benefit. No mandatory bandit, model rotation, meta-optimizer or shared search.

I would replace the draft's compulsory best-parent rule, multiple-proposal budget, whole-population context and tested-factor-only memory with these requirements, and repair its check. Candidate generation remains separate from final acceptance and activation. Existing access, provenance, withheld-evaluation and protected-control rules still apply; the search cannot raise its own limits or approve its own authority. This approves a policy, not a search run, extra spending, deployment or changes to protected controls.

**Agree with these refinements?**

## The owner's answer, exactly
Agreed

## Scope
Adoption in chat of Improving the harness decision 3 with the displayed refinements. Search methods, budgets, parent selection, proposer evidence, memory, combinations and added proposal machinery serve the needed improvement and expected value, without universal requirements for a particular search loop. Existing authority, access, provenance, withheld-evaluation, independent acceptance and protected controls remain. Earlier approved policies remain; later decisions remain pending. This authorizes policy and checker consistency work, not a search run, extra spending, deployment, broader access or protected-control changes. Atlas recording is batched at theme closeout. Existing direct choices are preserved; this is not a direct agreement to each bundled idea.
