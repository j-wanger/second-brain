---
type: problem
name: untrusted input steers the agent
---
When an agent reads text an attacker can influence (a web page, an issue, a tool result), that text can steer its next actions, so it leaks private data or takes actions its owner never asked for.

## Ideas that would sit under it
- lethal-trifecta
- untrusted-input-isolation-patterns (technique)
- agent-writable-state-is-attack-surface (the persistent case)

## Verifier b6 (2026-11-16)

A real gap: no hub covers an attack within one session. Owner decides.
