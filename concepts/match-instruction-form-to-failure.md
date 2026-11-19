---
name: Match an instruction's form to the failure it targets
aliases: [ban, recipe or required slot]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: better-contract-over-more-reasoning, type: overlaps, why: "shared: fix a shortfall by the form of the instruction; differs: that one names what to give (output contract, verification step, grounding rules) in place of more reasoning"}
  - {to: restraint-needs-a-missing-permission, type: contrasts, why: "here a text ban held a discrete action, while that idea finds text barely moves restraint that undoes work; both say the form of a rule, not only its content, decides whether it holds"}
---
Pick an instruction's form by the failure it targets: a ban for a discrete action, a recipe for a wrong output shape, a required slot for an omission. A ban on a shape problem can do worse than no guidance.

## Implementations

- notes/items/gh-obra-superpowers.md: Superpowers' positive-instruction redesign drew this rule from 5-rep, one-model wording tests and rewrote its skills from bans to recipes
- notes/items/gh-langchain-ai-langmem.md: LangMem maps style issues to few-shot examples, conditional or logic errors to explicit rules, multi-step failures to reasoning steps (unmeasured)
- sources/repos/Fission-AI__OpenSpec.md: agents fumbled proposal formatting while templates sat mid-document, so file formats and copy-paste templates moved first with a pre-validation checklist of common pitfalls (unmeasured)
- sources/repos/OpenHands__extensions.md: agent-authoring advice: a "Do not" clause for the likeliest wrong behaviour and a concrete output template, since prose format descriptions do not work (unmeasured)
- sources/repos/EveryInc__compound-engineering-plugin.md: a placement absolute such as never put X in the opening is a proxy that forbids the case its condition demands; state the condition at its owning step and audit the output (unmeasured)
- sources/repos/Infini-AI-Lab__hermit.md: Hermit ranks mechanisms by strength (a fact in text, a callable tool, a tool the briefing routes to for a named situation) and matches strength to the failure's cost and the rule's certainty (unmeasured)
- sources/repos/BerriAI__litellm.md: litellm's complexity router says worked boundary examples move an LLM classifier's boundary where more prose rules only restate the taxonomy, though in one sweep swapping the criteria moved accuracy more than any examples block (unmeasured)
- +1 more like these: sources/repos/google-gemini__gemini-cli.md (fragile, error-prone operations or a required sequence get low-freedom instructions: specific scripts, few parameters; unmeasured)
- sources/repos/langchain-ai__skills-benchmarks.md: one skill section is run as positive framing (use modern patterns) against negative framing (don't use deprecated, naming the helpers) (unmeasured, no results shipped)
- sources/repos/tigerless-labs__agent-memory.md: CLAUDE.md rule: agent prompts are positive-only, stating what to write, with prohibitions kept for failure modes seen in traces, since naming a behavior primes it (unmeasured)

## History
- 2026-11-16 b57: created from Superpowers; no idea covered how the form of an instruction (ban, recipe, slot) changes whether it works
- 2026-11-17 b71: refined with LangMem; statement unchanged
- 2026-11-17 b83: refined with the Codex rules docs; statement unchanged
- 2026-11-17 f-b83: Codex rules docs line removed (verifier b83, log 12687): the note's untested guess that examples beat prose ties form to no failure type; kept as a consumption-layer line
- 2026-11-17 b93: refined, Implementations line from the compound-engineering plugin repo study
- 2026-11-17 b93: refined, Implementations line from the OpenSpec repo study
- 2026-11-17 f-b89: verifier b89 (missed item): Implementations line from the litellm repo note's examples-over-rules half, which b89 dropped; statement unchanged
- 2026-11-17 b96: refined with the Hermit repo; statement unchanged
- 2026-11-17 b101: refined with the OpenHands agent-creator skill; statement unchanged
- 2026-11-17 f-b97: overlaps relation added to the new idea better-contract-over-more-reasoning (verifier b97, missed item 24); statement unchanged
- 2026-11-17 b124: refined with the AgentSight repo study; statement unchanged
- 2026-11-17 f-b124: AgentSight line removed (verifier b124, log 17260): cut to 'lesson routing table' it stated nothing, and written in full it puts the body at 272 words (cap 250); logged as none with a store_gap
- 2026-11-17 b132: conditional-pointer-and-positive-instruction (evidence+) attached from the dokimi repository; statement unchanged
- 2026-11-17 f-b129: Implementations line from the Gemini CLI repo study (verifier b129, missed item 25); statement unchanged
- 2026-11-17 f-b129: the Gemini CLI line kept as a +1 more line, since the counted lines leave no room under the cap
- 2026-11-18 b137: refined with the skills-benchmarks repo study; statement unchanged
- 2026-11-18 f-b159: refined with the agent-memory repo study, moved from write-skills-as-directives (verifier b159, log 21245); statement unchanged
