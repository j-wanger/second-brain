---
name: Rewrite unoffered tool calls before the next model call
status: dropped
kind: technique
attached_to: []
---
Before the next model call, rewrite a provider-native tool call the harness never configured, which has no result, into an ordinary function tool call, so the message history stays valid.

## Sources
- sources/repos/Arize-ai__phoenix.md: a model-response hook; read in code, unmeasured

## History
- 2026-11-17 b88: created as an idea from the Phoenix repo; no idea covered calls to unoffered tools left in history
- 2026-11-17 f-b88: verifier b88 (log 13197): turned from an idea into a technique beside repair-request-before-each-call, which already repairs tool calls and missing results in the request before each model call; one implementation, unmeasured
- 2026-11-19 b169: moved from keep-loaded-context-small to model-history-changed-only-where-content-enters (consolidation): the proposed idea keep-edited-history-a-valid-transcript failed admission part 2 (a narrower rule on how history the model saw may be changed, all unmeasured): technique on that idea, keeping a necessary history edit a valid record
- 2026-11-19 f-b169: verifier b169 (log 22575): dropped as an evidence item: rewriting a tool call the model wrote is the 'edit what it wrote' model-history-changed-only-where-content-enters says not to do, and no idea where history editing is the claim holds it; held (store_gap): no idea says how a history edit stays a valid transcript, and a case-to-avoid line on model-history-changed-only-where-content-enters does not fit its 250-word body cap
- 2026-11-19 f-owner: owner ruling 2026-11-19 (case-to-avoid lines do not count toward the word cap): the f-b169 hold released; the Phoenix source recorded as a case-to-avoid Implementations line on model-history-changed-only-where-content-enters; this item stays dropped
