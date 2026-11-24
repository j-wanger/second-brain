---
id: review-surface/4
theme: review-surface
question: How does a running agent show its state to a person waiting on or working beside it?
principle: While a person waits on or works beside an agent, show its current state and its steps or intermediate results, rather than silence until the final answer.
check: 'Run one multi-step task with a person watching the product''s UI, and trigger one question from the agent mid-run. Met: at every point the UI shows one of thinking, executing, waiting for input or finished matching the agent''s actual state (waiting for input appears when the question fires); when the person leaves, nothing beyond the alerts allowed by the message-delivery decision is pushed. Partial: a generic busy indicator without distinct states. Noted, not scored: steps or intermediate results shown before the final answer (support is one in-car study on perceived measures and unmeasured guidelines). Gap: nothing is shown until the final answer.'
status: proposed
ideas:
- show-agent-state-while-attended
loose: []
audit: open
---
**Default:** While a person waits on or works beside an agent, show its current state and its steps or intermediate results, rather than silence until the final answer. Distinguish at least thinking, executing, waiting for input and finished, so the person sees when the agent needs them. This governs an attended run; what is pushed to a person who is not watching follows [decision: "When does a message reach a busy agent or a person?"].
**Why:** In one controlled in-car study, voicing planned steps and intermediate results while the user waited improved perceived speed, trust and user experience and reduced task load against silent operation with a final-only answer, and Linear's agent guidelines (unmeasured) say silence leads to uncertainty and agents should show whether they are thinking, waiting, executing or finished. Support is weak: perceived measures only, no errors caught, and neither source is on coding agents or agent traces.
**Changes when:** A test on your product shows step display changing no outcome you care about (errors caught, interventions, abandoned runs) while costing the person's attention: show the state alone, without steps.

## Open
- Checker: changes_when contradicts its own evidence. It switches to state-only display when step display 'costs the person's attention', yet the only measured source (arxiv-2602-15569) found that intermediate f
- Checker: Tension inside the theme: the decision rests entirely on perceived speed, trust, UX and task load. review-surface/5 says speed, confidence and ratings may never be the reason to ship a review surface.
- Checker: The check's final Met clause ('when the person leaves, nothing beyond the alerts allowed by the message-delivery decision is pushed') tests harness-engineering/9's rule, not this decision's, and refer
- Checker: The four named states rest on one unmeasured vendor guideline (Linear AIG). The why says support is weak, but the default makes 'at least' these four mandatory.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: open
- 2026-11-24: corrected after independent review: check: step and intermediate-result display noted, not required, given its weak support
