---
name: Repair misleading wording at its source
aliases: [unmeasured prompt edits, subtract before you add]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: agent-misuses-its-tools, role: primary}
relations:
  - {to: check-a-setting-by-its-effect, type: borrows_from, why: "takes from it that wording changes behaviour in ways only a behavioural check shows; this one says how to repair misleading wording when no such check exists, without treating any edit as safe by default"}
---
When nothing measures how a wording change in model-facing text alters behaviour, repair a misleading cue at its source where practical; removal, rewording and addition can all alter behaviour, so none is proven safe by default.

## Implementations
- sources/repos/tintinweb__pi-subagents.md: src/status-note.ts: two instructions tried in a subagent's status note were cut, and the tool the parent is steered away from is never named, since naming it only raises its salience (unmeasured)
- sources/repos/bmad-code-org__BMAD-METHOD.md: an ambiguous "with-argument" clause in workflow help chaining led models to read help.md as skill calls; the fix removed the clause rather than adding guidance (the case to avoid, unmeasured)
- sources/web/developers-openai-com-cookbook-examples-gpt-5-gpt-5-prompting-guide.md: Cursor found a 'be thorough' instruction counterproductive with GPT-5 and removed the maximize_ prefix and softened it rather than adding guidance; OpenAI reports removing contradictory instructions improved performance (vendor and partner anecdote, unmeasured)

## History
- 2026-11-18 b160: created from the pi-subagents repo study
- 2026-11-23 b180: refined with the BMAD-METHOD repo study's dropped ambiguous clause (removal lens, note item 33); statement unchanged
- 2026-11-24 b189: refined with the GPT-5 prompting guide (Cursor's softened thoroughness instruction); statement unchanged
- 2026-11-26 p: owner accepted proposal remove-false-cue-before-adding-instruction@ce9-walkthrough-2026-11-26; statement replaced
- 2026-11-26: display name and relation reason aligned with the owner-accepted wording (context-engineering/9 walkthrough); slug, aliases, placements and evidence unchanged
