---
type: owner
date: 2026-11-26
decision: evaluation/2
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (534 words; SHA-256 bffbe471f742cbc47871b5647ea7d25104f190375f9440fee3ab40ba8ef36f99)
atlas_event: none (to be recorded with the Evaluation decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, evaluation/2: judging task difficulty and comparing work

## The question put to the owner (asked inline, exactly)
**Evaluation — decision 2 of 9: how should we judge task difficulty and compare different kinds of work?**

I recommend treating difficulty as something we assess for a particular task, agent and working conditions, rather than a single permanent label:

- **Describe the differences that matter to the claim.** These might include task size, dependent steps, ambiguity, unfamiliarity, required knowledge, interactions and recovery needs. Use existing records and simple descriptions where adequate. Group tasks or report results separately when differences would otherwise hide a weakness or distort a comparison. Not every task needs a size band, duration band or calculated difficulty score. Cover the range of work the product is meant to handle. A focused study may use a justified subset; keep its scope clear and do not silently discard relevant large, easy or consistently unsuccessful cases.

- **Use labels and human estimates as useful starting information.** An author's “hard” label or a person's completion time may help select tasks or plan work. State what it means, whose experience it reflects and whether it was measured or estimated. Check it against relevant agent outcomes before relying on it as an agent-difficulty measure; with limited evidence, keep it provisional. Human effort can remain an important product measure in its own right. Lines changed, time taken and tool calls can each provide information without becoming universal measures of difficulty.

- **Interpret outcomes alongside the conditions and resources.** Record the relevant model, tools, information, assistance, limits and actual effort, using existing logs where sufficient. Distinguish failure on the intended task from a broken environment, missing information, an appropriate refusal or clarification, and running out of time or budget. These outcomes still matter to the product and must stay visible. A quick failure can expose a real weakness; a long, expensive attempt can reflect wasted effort. Neither alone proves that a task is inherently hard. Do not require an arbitrary minimum spend before learning from a failure.

- **Keep comparisons fair and uncertainty visible.** Use comparable tasks and conditions for the question being answered, or explain the differences and limit the conclusion. Where useful, show success, failures and resource use by task group alongside the overall result, with enough information to see sparse groups and changes in the task mix. If outcomes are used to define difficulty groups, disclose that dependence rather than presenting the same outcomes as independent confirmation. Changing a model, workflow or budget can change the result and requires appropriate reassessment. It does not by itself authorize raising a protected limit.

- **Test the length and reliability the product actually needs.** Distinguish a task's required dependencies, the agent's actual turns, elapsed time and human completion time. More turns may be a consequence of difficulty or failed retries, not its cause. Check relevant longer workflows, interactions and recovery rather than extrapolating from short tasks alone. Do not assume a universal exponential decline or treat a task completed half the time as sufficiently reliable. Use the agreed acceptance requirements; no mandatory horizon curve, statistical model or new tracking system.

I would replace the draft's compulsory bands and minimum-spend rule with these requirements, preserve useful human and author estimates, and repair the check accordingly.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of Evaluation decision 2 with the displayed refinements. Existing authority, acceptance requirements and protected limits remain. Evaluation decision 1 remains approved; later decisions remain pending. This authorizes policy and checker consistency work, not new runtime experiments or protected-control changes. Atlas recording is batched at theme closeout.
