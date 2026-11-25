---
name: "Redirect: restart generation on a mid-run message, keeping completed work"
kind: technique
attached_to:
  - {to: busy-agent-input-steered-or-queued, as: technique}
---
Redirect: a message sent mid-run restarts generation with completed work and displayed reasoning preserved; a running foreground terminal command moves to the background with a completion notice, and other running tools finish first, so the message is read immediately.

## Sources
- sources/repos/NousResearch__hermes-agent.md: Hermes Agent's default busy-input mode ("interrupt"), beside steer and queue; steer falls back to queue when the agent has not started or images are attached (unmeasured)

## History
- 2026-11-25 b191: created per owner answer interrupt-mode-is-steer (c): Hermes's interrupt is a third delivery mode, redirect, recorded as its own delivery semantics (note item 19, skipped in b181)
