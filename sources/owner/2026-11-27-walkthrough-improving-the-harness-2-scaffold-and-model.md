---
type: owner
date: 2026-11-27
decision: improving-the-harness/2
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (640 words; SHA-256 4f67cd9c2f19640f054bdb9123ffaca9bda027d7cd22a88f23b966304f7fe7d9)
atlas_event: none (to be recorded with the Improving the harness decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, improving-the-harness/2: supporting system and model changes

## The question put to the owner (asked inline, exactly)
**Improving the harness — decision 2 of 8: when should we change the agent's supporting system, its model, or both?**

The supporting system includes prompts, memory, tools and workflow. Changing model weights means training or fine-tuning the model itself. I recommend choosing between these approaches according to the problem and their expected value, rather than treating either as inherently better.

- **Choose a feasible change that addresses the need.** Consider clearer requirements, better context or tools, workflow changes, a suitable existing model, training, or a combination. Prefer the simplest adequate approach, accounting for quality and total cost. Prompt changes are often convenient, but need not always come first; training need not wait until every prompt option is exhausted. A gain on one task, model or harness does not establish the best approach everywhere.

- **Compare outcomes and the full relevant cost.** Assess useful task performance, preserved requirements, reliability, response time and costs that matter to the product. Include data preparation, training, search, evaluation, serving, integration and maintenance where relevant; separate upfront investment from recurring cost. A cheaper model may require more infrastructure or retries, while a larger upfront investment may pay off with repeated use. Compare feasible alternatives under suitable conditions and state uncertainty and limits. A larger benchmark score alone does not settle the product choice.

- **Keep changes identifiable and claims attributable.** Record the relevant model or adapter, supporting files, training data and recipe versions sufficiently to compare results and recover the intended version. Scaffold edits can interact and be difficult to attribute; trained model versions can also be compared and, where supported, rolled back. Neither format guarantees easy reversal or causal understanding. Attribute a result to the whole tested change unless evidence separates contributions. Use component comparisons or ablations when needed for the claim, without requiring every edit to be tested alone or every training run to include all possible comparison arms.

- **Choose training data for the intended work.** Relevant demonstrations, successful runs, failures and synthetic examples can each be useful for a suitable training objective. Check their source, permissions, relevance and quality; keep observed, inferred and generated material distinct. A strong teacher, a successful-looking ending or agreement between two patches does not establish correctness. Unverified examples may be useful for learning when their limitations are explicit; that does not weaken the independent evidence required to accept the resulting system. Mix sources when it helps coverage or performance, rather than requiring many datasets or assuming more variety always helps. Preserve important cases that a convenient filter might discard.

- **Make conversions preserve meaning and fit actual use.** Keep roles, tool calls and results, relevant tool availability, outcomes and omissions understandable and traceable. Synthetic explanations are generated teaching material, not records of the original agent's reasoning. Validate important transformations and the target model's actual prompt, tool and context interfaces; a valid schema alone does not establish compatibility. Use a shared format when it earns its maintenance cost. No compulsory intermediate schema, reasoning-text quota, patch-size filter or fixed truncation limit.

- **Keep evaluation and authority independent of the optimization method.** Protect the evaluation information meant to be withheld, check relevant regressions and transfer, and use the agreed acceptance and activation paths. Training data and experiments use only access and compute authorized for that purpose. A trained model or a better prompt cannot authorize broader permissions or change protected controls. Required external enforcement remains in place; successful tests do not grant the improvement loop more authority.

I would replace the draft's claims that scaffold edits inherently preserve credit while weight edits hide it, its mandatory comparison arms, and its blanket training-data prescriptions with these requirements, and repair the check. This approves a policy for choosing and assessing changes; it does not authorize a training run, new data collection, spending, deployment or changes to protected controls.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of Improving the harness decision 2 with the displayed refinements. Choose supporting-system, model, training or combined changes according to need, feasibility and expected value, preserving identifiable versions, appropriate attribution, meaningful training data and conversions, independent acceptance and existing authority. Earlier approved policies remain; later decisions remain pending. This authorizes policy and checker consistency work, not a training run, new data collection, spending, deployment, broader access or protected-control changes. Atlas recording is batched at theme closeout. Existing direct choices are preserved; this is not a direct agreement to each bundled idea.
