---
name: Label each agent status by where it came from
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Split an agent's status signals by source: states posted by the agent's own hooks (stopped, blocked) count as definitive, while states guessed from its output (idle, working) are marked as heuristic and liable to flap.

## Sources
- notes/items/gh-ark0n-codeman.md: session-wait-registry; documented as flapping, unmeasured
- notes/items/code-claude-com-docs-en-agent-view.md: pull-request colour comes from checks and review state read from tool output, not the model's prose; model-written row summaries are not a deterministic signal
- notes/items/gh-asheshgoplani-agent-deck.md: status comes from the agents' own lifecycle hooks; pane scraping is only the fallback, which the README calls occasionally wrong (22k source and 33k test lines)
- conflicts with: ranked-expiring-status-evidence
- notes/items/gh-anthropics-claude-code-issues-92264.md: take a worker's exit cause from the tool that knows it (its watchdog's stall lines, its output file), never from a harness's notification text, which mislabelled a watchdog kill as a user interrupt
- notes/items/gh-manaflow-ai-cmux.md: status from the agent's lifecycle hooks, not the screen
- sources/repos/asheshgoplani__agent-deck.md: hook status is trusted only while fresh (2 minutes, 20 s or 5 s, or 30 s of stream silence, by harness), then falls back to classifying the terminal frame, tested on a golden pane corpus

## History
- 2026-11-16 b36: created from Codeman
- 2026-11-16 b44: Sources line added from agent-deck; conflicts-with line for ranked-expiring-status-evidence (Agent of Empires ranks screen evidence above hooks)
- 2026-11-16 b43: Sources line from the Claude Code agent view docs; statement unchanged
- 2026-11-16 m-b43: History blocks from two lanes joined after the union merge; the other lane's line moved back up to its section
- 2026-11-16 b65: Sources line from the Claude Code idle-session park issue
- 2026-11-17 b85: Sources line from cmux
- 2026-11-17 b91: Sources line added, from dd-trace-js
- 2026-11-17 f-b91: dd-trace-js line removed (verifier b91, log 13530): it labels no signal definitive or heuristic, it only prefers typed hooks over stream scanning; moved to answers-code-reads-go-through-typed-tools
- 2026-11-17 b115: Sources line from the agent-deck repo study; statement unchanged
