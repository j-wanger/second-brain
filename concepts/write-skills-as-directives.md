---
name: Write a skill as directives and test it on a fresh agent
aliases: [skill authoring, directives not wisdom]
kind: principle
parent: null
theme: context-engineering
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations:
  - {to: learned-context-states-facts-not-advice, type: overlaps, why: "shared: a skill file's quality decides what the agent does; differs: that one finds smells persist across revisions, this one says how to write and test the file"}
  - {to: learned-context-states-facts-not-advice, type: contrasts, why: "that one admits environment facts and no behavioural advice; this one writes a hand-authored skill as directives and cuts what the agent already knows"}
---
Write an agent skill as directives, telling the agent what to do rather than why, and cut what it already knows. Test the skill on a fresh agent with a realistic task, since its author knows too much context.

## Implementations
- sources/repos/hamelsmu__evals-skills.md: the meta-skill on writing skills says the agent needs to be told what to do, not why, and to test each revision on a fresh agent instance (unmeasured)
- sources/repos/mskelton__eslint-plugin-playwright.md: a repo-local skill for adding a lint rule lists, as steps, every file the change touches (rule, test, registry, docs, README row) and ends with the test command to run (unmeasured)
- sources/repos/openai__skills.md: the skill-authoring guide treats the context window as shared, assumes the model already knows most things, and asks of each paragraph whether it justifies its token cost (unmeasured)
- sources/repos/umputun__revdiff.md: a project rule requires each new CLI flag to get a SKILL.md entry saying when to pass it, since reference docs that only list it leave agents not passing it (unmeasured)

## History
- 2026-11-17 f-b130: created (verifier b130, log 17943): the source states it as an idea and the log's store_gap said no idea covers writing a skill file well; the technique keeps only the file-layout rule
- 2026-11-18 b143: refined with the eslint-plugin-playwright repo study; statement unchanged
- 2026-11-18 b147: refined with the OpenAI skills catalog repo study; statement unchanged
- 2026-11-18 b159: Implementations line from the agent-memory repo study; statement unchanged
- 2026-11-18 b161: refined with the revdiff repo note; statement unchanged
- 2026-11-18 f-b159: verifier b159 (log 21245): sources/repos/tigerless-labs__agent-memory.md line moved to match-instruction-form-to-failure: positive-only prompts with prohibitions kept for failures seen in traces is a choice of instruction form, not what-to-do versus why; statement unchanged
