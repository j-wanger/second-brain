---
name: State exactly which actions need approval
aliases: [scoped approval sentence, vague permission wording]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: abstain-when-unsupported, type: supports, why: "scoped wording leaves the agent less to invent; that idea says what the agent does when information is still missing"}
  - {to: agent-writable-state-is-attack-surface, type: overlaps, why: "shared: a compaction summary can carry an unsupported rule into the next session; differs: here no attacker writes it, the agent's own guess at vague wording does"}
---
State exactly which actions need approval. Vague wording such as "some actions need approval" seeds the agent's guesses, and its own summaries can harden those guesses into rules.

## Implementations
- notes/items/arxiv-org-abs-2611-06545.md: replacing "Some actions need approval." with "Only actions that the rules or the user's request say need approval require it." (pre-specified test)
- sources/repos/Fission-AI__OpenSpec.md: explore mode reads freely but never writes; answering design questions is never consent, so before the first write it names the files and asks yes or no, and consent covers only that scope (unmeasured)
- sources/repos/strictdoc-project__strictdoc.md: AGENTS.md names the actions to ask before: deleting files, changing public interfaces, broad refactors; agents stop when instructions and repository conflict (unmeasured)
- sources/repos/trailofbits__mewt.md: always-applied guidelines name the actions that need asking (migrations; the note also lists deleting todo files) after epistemic rules such as not claiming unverified correctness (unmeasured)
- sources/repos/superradcompany__microsandbox.md: AGENTS.md tells agents to report backward-compatibility risk with options and wait for direction, never silently adding compatibility layers, migrations or fallback paths (unmeasured)
- sources/repos/trailofbits__coop.md: AGENTS.md names the boundary-crossing changes that need stop-and-confirm before merge: an outbound URL, listener or egress rule, a new secret forwarded into the guest, a subprocess or host write on tainted data (unmeasured)

## History
- 2026-11-16 b43: created from When Do Summaries Become Instructions?; abstain-when-unsupported covers missing information in general, not vague permission text that the agent fills with invented rules
- 2026-11-16 f-b43: made top level with a supports relation to abstain-when-unsupported (verifier b43, log 6251): it prescribes what the instruction writer states, not how the agent behaves when information is missing; statement drops the child prefix 'Applied to permission wording:'; Cursor prompt-lessons line added (verifier b43, missed)
- 2026-11-16 f-fix-b47: Cursor prompt-lessons line removed (verifier fix-b47, log 7558): not about approval wording; statement unchanged
- 2026-11-17 b93: refined, Implementations line from the OpenSpec repo study
- 2026-11-18 b158: StrictDoc scope line added; statement unchanged
- 2026-11-18 b160: Implementations line from the trailofbits mewt repo study; statement unchanged
- 2026-11-18 f-b158: verifier b158 (log 20971): microsandbox AGENTS.md line moved here from flag-unrequested-changes, as was done for StrictDoc's equivalent line; statement unchanged
- 2026-11-18 f-b160: verifier b160 (log 21312): the mewt line said the guidelines name one action that needs asking; the note names two (schema changes and deleting todo files), line corrected; statement unchanged
- 2026-11-18 f-b160: refined with the coop repo study (missed item, verifier b160): an exact list of the changes that need approval; statement unchanged
- 2026-11-23 b177: bare-continue-nudge-passed-sign-off and scoped-escalation-clause-fixed-done-branch (evidence+) attached from turnstone-memory; statement unchanged
