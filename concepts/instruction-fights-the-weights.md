---
name: An instruction that conflicts with the model's training fights the weights
aliases: [fighting the weights, instructions against training, shouted prompt]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: enforce-advice-at-action-points, type: supports, why: "an instruction that conflicts with training is one reason advice held only as prompt text is not followed, so it may need a check where it applies"}
---
An instruction that conflicts with what the model was trained to do is a failure of its own: the prompt fights the weights. Repetition and all-caps in a system prompt are the signal.

## Implementations
- notes/items/dbreunig-com-2026-10-24-the-state-of-context-engineering-html.md: Breunig names fighting the weights as a failure mode for long runs, signalled by repetition and all-caps in a system prompt (unmeasured)
- notes/items/gh-openai-skills.md: a vendor prompting guide keeps ALWAYS, NEVER and must for true invariants and uses decision rules for judgment calls; the catalog's skills use MUST 9 times, NEVER 5 and ALWAYS once in 7,262 lines (unmeasured)

## History
- 2026-11-16 f-b53: created (verifier b53, log 7944): the b53 store_gap said no idea states why some prompt instructions fail; conflict with training is not the same claim as advice needing a check at action points, so the Implementations line there moved here
- 2026-11-16 b61: refined with the Pragmatic Engineer interview on building Claude Code; statement unchanged
- 2026-11-16 b60: refined with openai/skills; statement unchanged
- 2026-11-16 b63: all-caps-tool-push-death-spiral (evidence+) attached from Sourcegraph's large-codebase post; statement unchanged
- 2026-11-16 f-b61: Pragmatic Engineer stack-choice line removed (verifier b61, log 9400): choosing a stack the model knows involves no instruction conflicting with training; statement unchanged
- 2026-11-17 b114: Implementations line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 f-b114: anthropics/skills prompt-audit line moved to scaffolding-expires-with-the-model (verifier b114, log 16073): the mechanism is over-obedience by steerable models, not an instruction conflicting with training; statement unchanged
- 2026-11-26 verification closeout: metadata aligned with the approved verification/6 (review/verification-6-metadata-2026-11-26.json): relation why (to enforce-advice-at-action-points)
