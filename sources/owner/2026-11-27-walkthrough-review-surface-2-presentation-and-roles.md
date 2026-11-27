---
type: owner
date: 2026-11-27
decision: review-surface/2
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (511 words; SHA-256 e9ce92de890046c5c403f2ca5dac11f64b1005657cd2472042c564f4d7971dfb)
atlas_event: none (to be recorded with the Review surface decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, review-surface/2: presentation fitted to the review task and role

## The question put to the owner (asked inline, exactly)
**Review surface — decision 2 of 5: what should a reviewer see first, and how should they reach more detail?**

I recommend organizing the view around the person's task and responsibility: make the decision and its important basis easy to grasp, with supporting detail easy to inspect when needed.

- **Start with what matters for this review.** Usually that means the purpose, relevant requirements, proposed action or result, and the material changes, failures, risks or uncertainties. Keep it concise enough to use without hiding information needed for the decision. A short summary is often helpful; a small artifact, concrete diff or critical failure may be the right starting point. No fixed word limit or mandatory summary-before-everything layout applies.

- **Provide useful depth without forcing a transcript.** Make relevant evidence, changes, results and context easy to find and navigate. Use layers when they help; a simple view can show everything needed. A visible link, expansion, source view or another usable route may suffice, without a universal one-click rule. Show related information together when the reviewer needs to compare it. Distinguish proposed steps from observed actions, and keep important omissions or failures visible. This does not require creating or exposing a private reasoning transcript, collecting every tool call, or giving access the person does not have.

- **Fit the view to the work and role.** Planning often needs the goal, constraints, approach and meaningful tradeoffs; implementation review may start from the agreed specification and actual changes. Explain technical choices through their consequences when that helps the reader, and include technical detail when it affects their decision. Existing specifications can supply context through usable references; there is no need to repeat the whole project history or require a new plan template.

- **Route suggested fixes by responsibility.** Show a suggestion to people who need to understand, edit, apply or assess it. Optional suggestions can stay collapsed or available on request when they would distract someone else, but an affected reviewer may need a preview, especially when the model is interpreting their comment. Distinguish a proposed fix from an applied change; do not hide applied changes or necessary evidence to make review faster. Neither 'authors only' nor 'everyone sees every suggestion' is a universal rule.

- **Choose the order of human and model input deliberately.** An unaided first pass may help when independent judgment, learning or anchoring is a concern. It is an option, not a requirement for every review. Useful model findings and explanations can be available earlier under the checking rules already agreed, with expectations grounded in requirements and conclusions treated as claims. Do not withhold necessary context in the name of independence.

I would replace the draft's mandatory short-summary-first layout, one-action access to the full trace, fixed sample size and author-only fix routing with these task-based checks. They should cover both simple and layered views, different roles, hidden failures, inaccessible supporting detail and misleading proposed-versus-applied states. Confidence, preference or faster review alone does not establish accuracy; later decisions cover queues, progress updates and how to test the surface.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of Review surface decision 2 with the displayed refinements. Organize the initial view and access to detail around the person's task and responsibility, preserving the practical evidence and authorization requirements already agreed in decision 1. A summary, small artifact, diff or critical failure may be the appropriate starting point; simple views and useful layers are both permitted without fixed word limits, a compulsory summary, full transcript or one-click rule. Keep relevant evidence, context, failures and omissions inspectable; preserve access boundaries and distinguish proposed from observed or applied work. Fit planning and implementation views to their different needs, using existing specifications where they suffice and retaining decision-relevant technical detail. Route suggested fixes to those who need to act on or assess them; optional suggestions may be collapsed, but necessary evidence and applied changes cannot be hidden to speed review. An unaided human first pass is optional, not universal; keep the agreed independent checks and expectations grounded in requirements without withholding necessary context. Confidence, preference and speed alone do not establish accuracy. Queue, progress and testing decisions remain pending. Policy/checker consistency work and the already-authorized theme closeout may proceed. Existing choices and signed history remain; this answer is not direct agreement to every bundled idea, nor authorization for a new experiment, deployment, spending or protected-control change.
