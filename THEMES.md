# Theme writing (v1, 2026-11-18)

A theme is the top layer of the brain: one discipline (for example context engineering or agent memory). Each idea names its own theme in its frontmatter (`theme:`); definitions and boundary rules are in `review/themes/theme-definitions.md`. A theme's ideas usually come from several problem hubs. Its file is the reading the owner uses to understand the subject and that agents use to align with his thinking: a strategy, not a list.

## Input
`review/themes/<theme>-pack.md` holds every live idea whose `theme:` is this theme, grouped by problem hub for context: statement, signed or not, parent, relations, its evidence (counts, findings against it), and which consumer project features cite it with what status. Read any concept or evidence file in full when the pack is not enough.

## Output: `themes/<theme>.md`
```
---
name: <2-4 words>
status: proposed            # the owner signs off in the Atlas; never write "agreed"
---
<Summary: one paragraph, at most 80 words: the theme's stance in plain words.>

## Strategy
<900-1500 words. Organized as the design decisions a builder makes about this subject, in the order they would make them, each as a ### heading phrased as the decision ("What to keep", "When to retrieve"). Under each: the recommended choice and why, the conditions that change it, and the failure it prevents. Cite ideas inline as [[slug]] where they carry the point.>

## Tensions and open questions
<Where ideas pull against each other, where findings limit an idea, where evidence is thin (one source, unmeasured), and what is not decided.>

## Where our projects stand
<For each consumer project in the pack: what it does on this theme, which decisions it meets, and its gaps, from the features' status and how. Project names are allowed only in this section.>

## History
- 2026-11-18 t1: written from the pack
```

## Rules
- Every **signed** idea in the pack (every signed idea with this theme) is cited at least once, and what you say about it matches its signed statement. Lint checks the citations.
- Unsigned ideas: cite where they carry the point; you need not cite all. Never state an idea more strongly than its statement, and never present an idea with evidence against it as settled: say what limits it.
- Every claim comes from an idea or evidence item in the pack, cited. Do not add advice of your own; if a decision needs something the store lacks, put it under open questions.
- Plain English, short sentences, defined terms. No project or person names outside "Where our projects stand".
- Cite with [[slug]] only for live ideas or evidence items (lint checks).
- Write only your theme file. Do not run git.
