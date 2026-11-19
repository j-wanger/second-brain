---
name: Denying whole reads of large files cut cost only above a size floor
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
  - {to: reduce-bulky-input-before-the-model-reads-it, as: mixed}
---
Denying whole-file reads at 32 KB or more cut cost on a 49 KB file 38% (Sonnet) and 30% (Opus), answers all correct, 3 and 2 runs; below the floor it changed 0-1%; with no floor Opus cost 20% more.

## Sources
- notes/items/gh-thedotmack-claude-mem.md: read-gate eval, gate ON vs OFF in real sessions, regex or tool-use graders; measures cost of one gate, not task quality
- sources/repos/thedotmack__claude-mem.md: tests/evals/read-gate/README.md; second study; one question per file on two synthetic fixtures, list-price cost, prompts rewritten to ask for walkthroughs

## History
- 2026-11-16 b61: created from claude-mem
- 2026-11-16 f-b61: also attached as evidence- to keep-loaded-context-small (verifier b61, log 9359): the no-floor arm made keeping content out of context cost more
- 2026-11-18 b159: Sources line from the claude-mem repo study; statement unchanged
- 2026-11-18 x: attached both for and against keep-loaded-context-small; now one mixed attachment (owner ruling: mixed type)
- 2026-11-19 b169: moved from keep-loaded-context-small to judge-part-changes-by-whole-run (consolidation): a per-call read gate was judged by whole-session cost, which moved only above a file-size floor; not standing context
- 2026-11-19 f-b169: verifier b169 (log 22696): also attached to reduce-bulky-input-before-the-model-reads-it (mixed): gate on vs off is reducing bulky reads before the model reads them, with a gain above a file-size floor and a cost below it
