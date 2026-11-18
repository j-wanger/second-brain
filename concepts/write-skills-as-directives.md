---
name: Write a skill as directives and test it on a fresh agent
aliases: [skill authoring, directives not wisdom]
kind: principle
parent: null
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations:
  - {to: skill-file-smells-persist, type: overlaps, why: "shared: a skill file's quality decides what the agent does; differs: that one finds smells persist across revisions, this one says how to write and test the file"}
  - {to: learned-context-states-facts-not-advice, type: contrasts, why: "that one admits environment facts and no behavioural advice; this one writes a hand-authored skill as directives and cuts what the agent already knows"}
---
Write an agent skill as directives, telling the agent what to do rather than why, and cut what it already knows. Test the skill on a fresh agent with a realistic task, since its author knows too much context.

## Implementations
- sources/repos/hamelsmu__evals-skills.md: the meta-skill on writing skills says the agent needs to be told what to do, not why, and to test each revision on a fresh agent instance (unmeasured)

## History
- 2026-11-17 f-b130: created (verifier b130, log 17943): the source states it as an idea and the log's store_gap said no idea covers writing a skill file well; the technique keeps only the file-layout rule
