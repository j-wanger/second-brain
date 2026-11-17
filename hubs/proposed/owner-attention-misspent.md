---
type: problem
name: owner attention misspent
---
When an agent's request or result reaches its owner at the wrong moment, too often or not at all, the owner misses what needs them, ignores the noise, or acts before the agent's answer arrives.

## Ideas that would sit under it
- notify-owner-only-when-needed-or-ended (an unattended agent pushes only needs-you and ended events, deduped, silent on replay)
- deliver-before-the-human-acts (an answer that arrives after the person starts the work is worthless)
- remind-holder-of-stalled-work (remind only the party holding stalled work, and only while nothing moves)

## Checked against
Closest existing hub, missing-information: "When the information an agent needs was never given or the request is ambiguous, it acts on an invented or guessed answer instead of saying so or asking." That hub covers whether the agent asks, not when or how often its asks and results reach the owner. Also checked wasted-model-calls: "When a model call does work that code, or idle time before the question, could do, you pay more, wait longer and get less predictable results." deliver-before-the-human-acts sits there now, but a late answer is not work code could do.
