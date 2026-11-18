---
name: Read an agent's status from ranked evidence that expires
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Decide each agent's status by ranked evidence rules, highest match winning, with live screen evidence above hook writes; a running hook write counts strongly for 30 s, weakly up to 900 s, then not at all.

## Sources
- notes/items/gh-agent-of-empires-agent-of-empires.md: per-agent rule manifests, each rule a state, screen region, priority and matcher; the hook status file is one more rule
- notes/items/gh-agent-of-empires-agent-of-empires.md: hook writes expire because a turn ending on a tool result fires no terminating hook
- conflicts with: status-signals-labelled-by-source
- sources/repos/agent-of-empires__agent-of-empires.md: rules are {id, state, priority, region, matcher}, highest priority wins, and the hook file is one more rule, so a blocking prompt on screen outranks a running write

## History
- 2026-11-16 b44: created from Agent of Empires; a supervisor's view of agent status that a missing hook event cannot freeze
- 2026-11-16 b44: conflicts-with line for status-signals-labelled-by-source (agent-deck treats hooks as definitive)
- 2026-11-17 b111: Sources line from the later Agent of Empires repo study; statement unchanged
