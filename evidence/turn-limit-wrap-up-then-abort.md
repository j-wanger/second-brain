---
name: At the turn limit, the runner asks once to wrap up, then aborts
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
The runner, not the agent, holds the turn limit: at the limit it sends one "wrap up immediately" message, then hard-aborts the run after a fixed number of grace turns.

## Sources
- notes/items/gh-tintinweb-pi-subagents.md: pi-subagents' runner steers once at maxTurns and aborts after 5 grace turns; read, not run
- notes/items/gh-alexparamonov-pi-subagents-lite.md: the runner steers "Wrap up immediately" at the soft limit and hard-aborts after grace turns; read, not run
- sources/repos/AlexParamonov__pi-subagents-lite.md: second note on the same repo: default grace window is 6 turns after max_turns

## History
- 2026-11-16 b15: created from tintinweb/pi-subagents
- 2026-11-16 b36: Sources line from pi-subagents-lite
- 2026-11-17 b87: refined with a second pi-subagents-lite note; statement unchanged
- 2026-11-17 b111: Sources line from the aisa-group compaction fork repo study; statement unchanged
- 2026-11-17 f-b111: aisa-group compaction Sources line removed (verifier b111, log 15782): it disables tools at the last step and never aborts after grace turns, so it shares only the topic; moved to limits-outside-the-agent as an Implementations line; statement unchanged
- 2026-11-18 b160: Sources line from the pi-subagents repo study; statement unchanged
- 2026-11-18 f-b160: verifier b160 (log 21259): sources/repos/tintinweb__pi-subagents.md line removed: notes/items/gh-tintinweb-pi-subagents.md already cites the same runner; a second study of one repository is not a second source; statement unchanged
- 2026-11-19 b168: attached to size-the-step-cap as technique (promotion pass): the at-cap output; kept on limits-outside-the-agent, since the runner holds the limit
- 2026-11-19 f-b168: verifier b168 (log 22439): detached from size-the-step-cap: at-cap output, not where the cap is set; stays on limits-outside-the-agent
