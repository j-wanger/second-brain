---
name: Swap an over-budget read for a notice on how to retry
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
When a fresh file read breaks the context budget, replace it with a fixed notice telling the agent how to retry (a smaller offset or limit), never truncate silently, and record the swap so replay matches what the model saw.

## Sources
- notes/items/gh-hkuds-nanobot.md: context_governance.py; unmeasured
- sources/repos/HKUDS__nanobot.md: context_governance.py replaces the largest unread read_file results one by one and records the same error for replay

## History
- 2026-11-16 b60: created from the nanobot repo study
- 2026-11-17 b94: Sources line from the nanobot repo note
- 2026-11-17 b115: Sources line from the Augment SWE-bench agent repo; statement unchanged
- 2026-11-17 f-b115: Augment Sources line removed (verifier b115: a fixed per-view clip showing part of the file is truncate-with-next-step, not a fresh read replaced by a notice); moved there
