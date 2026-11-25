---
name: "Redirect: restart generation on a mid-run message, keeping completed work"
kind: technique
attached_to:
  - {to: busy-agent-input-steered-or-queued, as: technique}
---
Redirect: a mid-run message restarts generation, keeping completed work and displayed reasoning; a running foreground terminal command moves to the background with a completion notice so the message is read at once, but other running tools finish first.

## Sources
- sources/repos/NousResearch__hermes-agent.md: Hermes Agent's default busy-input mode ("interrupt"), beside steer and queue; steer falls back to queue when the agent has not started or images are attached (unmeasured)

## History
- 2026-11-25 b191: created per owner answer interrupt-mode-is-steer (c): Hermes's interrupt is a third delivery mode, redirect, recorded as its own delivery semantics (note item 19, skipped in b181)
- 2026-11-25 b191: timing qualifier corrected to match note item 19 (only backgrounding the terminal command lets the message be read at once; other tools finish first and delay it); found by the reviewer before verification, not by a b191 verifier
