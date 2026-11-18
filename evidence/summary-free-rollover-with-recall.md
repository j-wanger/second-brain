---
name: Roll context over with no summary, giving the agent window, recall and note tools
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
At compaction, hide the old suffix without summarizing it, only if every fingerprint matches (fail closed), and give the agent tools to open a new window, check remaining capacity, recall history in bounded pieces and write capped notes.

## Sources
- notes/items/gh-narumiruna-pi-extensions.md: pi-context-management; off by default, the README warns it can lose detail, and it depends on the model saving notes
- notes/items/gh-fitchmultz-pi-posthorse.md: Posthorse returns a deterministic recovery record plus a recent tail instead of a summary, with new_context, get_context_remaining, notes and history tools; guidance says do not guess remaining space; no cost or quality gain measured

## History
- 2026-11-16 b53: created from pi-extensions
- 2026-11-17 b75: Sources line from Posthorse
- 2026-11-17 b125: Sources line added from the Posthorse repo study
- 2026-11-17 f-b125: verifier b125 (log 17391): Posthorse repo Sources line removed; the Posthorse note line already cites the same no-summary rollover
- 2026-11-18 b143: Sources line from the pi-extensions repo study
- 2026-11-18 f-b143: narumiruna__pi-extensions line removed (verifier b143, log 19378): the same repository's same claim is already cited on this item (gh-narumiruna-pi-extensions)
