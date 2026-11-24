---
name: For browser agents on two authorization surfaces, injected page text won every undefended grant, a prompt rule let 7 of 10 through, and a service-side task-envelope gate rejected all 70
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
  - {to: consent-names-the-dangerous-step, as: evidence+}
---
Injected page text made browser agents complete unauthorized grants in all 73 undefended runs; a prompt rule that only the task authorizes grants let 7 of 10 through; a service gate matching what the task named blocked all 70.

## Sources
- sources/web/arxiv-2610-15138.md: OAuth-style grants and webhook registration, one open-source browser framework, models from two providers; small run counts (10 for the prompt-rule arm); the gate needs the receiving service to accept a task envelope fixed before the agent starts; the agent still sent the request in every gated run

## History
- 2026-11-24 b189: created from the authority envelope paper, against untrusted-input-cannot-choose-actions and consent-names-the-dangerous-step
