---
name: A new check of unknown flakiness starts non-blocking, with an exit
aliases: [optional- prefix, check probation]
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
A new check of unknown flakiness starts as optional and does not block; code requires the optional marker on every non-blocking job. Without a set exit to blocking, optional becomes a permanent quarantine.

## Sources
- notes/items/rustc-dev-guide-rust-lang-org-tests-ci-html.md: Rust's optional- jobs, validated in code; the exit after a set number of runs is the note author's proposal (unmeasured)
- notes/items/factory-ai-using-linters-to-direct-agents.md: new lint rules start as warnings and become errors once false positives are gone; waivers are time-boxed
- notes/items/camunda-github-io-camunda-flaky-test-gate.md: the gate shipped non-blocking with a stated exit, at most 5% false positives over 14 days, and now blocks
- sources/repos/PrimeFoldTools__Andon.md: the defect ledger's countermeasure for a gate that jammed a legitimate turn: default to warn with an env-var escape, promote to block once tuned; no set exit (unmeasured)
- sources/repos/alibaba__skill-up.md: live-model end-to-end checks stay manual and optional, promoted to required only after their reliability is measured; no code-required marker (unmeasured)

## History
- 2026-11-16 b9: created from the rustc-dev-guide CI page
- 2026-11-16 b35: Sources line added from Factory's linters post
- 2026-11-16 b65: Sources line from Camunda's flaky test gate
- 2026-11-17 f-b102: Sources line from the Andon repo study, moved from exceptions-retire-by-check (verifier b102, log 14708)
- 2026-11-17 f-b112: Sources line from the skill-up repo study, moved from exceptions-retire-by-check (verifier b112, log 15883)
