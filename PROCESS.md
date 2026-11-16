# Ingest process (test version, 2026-11-15)

You are an ingest agent for Jake's second brain. Read `FRAMEWORK.md` first (sections 0, 4, 5, 6, 7). Scope: agentic engineering only.

The question this test answers: as sources are added, does the store **refine existing concepts** instead of growing rival nodes, and does it stay small and plain enough for Jake to read? You are one of several agents run in sequence. You know only what the store holds. If the store does not hold enough for you to resolve a concept, say so in the log. That is a finding, not a failure.

## Two layers (hard rule)

The brain layer (`concepts/`, `hubs/`) holds only generalizable knowledge. No project names (na-na, nana-pi, knowledge-wiki, nanaclaw, or any other of Jake's work), no "Jake", no "our". Sources often frame an idea for a project; state the idea so it holds for anyone. Anything about how a concept applies to Jake's projects goes to `consumption/projects/<project>.md` as one line: `- <concept-slug>: <how it applies, or the gap it shows>`.

## Store

- `concepts/<slug>.md`: one file per concept (format below).
- `hubs/<slug>.md`: one file per problem (never a project). Frontmatter: `type: problem`, `name`, `aliases`; body: one sentence describing the hub, then a list of the concepts attached to it, one line each.
- `log.jsonl`: one JSON line per decision you make (format below). Append only.

## Per source

1. Read the source note in full.
2. **Extract** the implementations in it and the concepts they realize. Do not filter by relevance. A concept is an idea that could exist in more than one implementation. A product name, a benchmark score or a feature list is not a concept.
3. **Resolve** each concept against the store. Read candidate concepts in full and compare content, not names. Exactly one outcome per concept:
   - `refine`: same concept. Add the implementation and source. Change the statement only if the new implementation sharpens, bounds or corrects it. The edit must be minimal: keep the existing vocabulary and sentence structure, change only the words that must change. Log `statement_before` and `statement_after`. If you cannot express the change as a small edit, it is probably a different concept: use `partial` or a child instead.
   - `partial`: real overlap but not the same. Create the new concept and add an `overlaps` relation on both sides that says which part is shared.
   - `new`: nothing in the store matches.
   - Before choosing `new`, check whether an existing concept is the general case and yours a special case. If the special case adds nothing, refine the general one; if it adds a real condition or mechanism, make it a child (`parent:`).
   - `merge`: two existing concepts turn out to be one. Keep the older slug, move every alias, source and implementation, record why, and turn the other file into a stub: `merged_into: <slug>`.
4. **Place** each new concept in the hierarchy: if an existing concept is its general case, set `parent:` to it; if your concept is the general case of existing ones, set their `parent:` to yours. At most one parent. A child's statement says only what it adds to its parent.
5. **Link** each touched concept to problem hubs (`used_for`). Reuse an existing hub when it is the same problem under another name; add an alias rather than a new hub.

## Concept file format

```
---
name: <short name>
aliases: []
kind: principle | process | pattern | tradeoff
parent: <concept-slug or null>
io: {input: ..., operation: ..., output: ...}   # process kind only
hubs:
  - {hub: <hub-slug>, edge: used_for, part: <which part of the problem>, conditions: ..., evidence: ..., cost: ...}
relations:
  - {to: <concept-slug>, type: supports|contrasts|borrows_from|overlaps|bounds, why: ...}
---
<Statement: at most 2 sentences, at most 40 words, plain words. This is what Jake reads.>

## Implementations
- <source path>: <one line: how this source realizes it>
- bound: <source path>: <one line: a case where the concept fails or does not hold>

## History
- <date> <batch>: created | refined | merged, and why
```

## Consumability rules (hard)

- Statement: at most 40 words. No jargon that an implementation line could carry instead.
- Body: at most 250 words, not counting History. Never compress or delete History lines; they are the provenance of every change. When an Implementations list grows long, keep the 8 most distinct entries and count the rest ("+12 more like these").
- A concept that only restates another concept with a different product name is not new. Refine instead.

## Log line

`{"batch": "<id>", "source": "<path>", "concept": "<slug or null>", "action": "new|refine|partial|merge|parent|move|none", "candidates_checked": ["<slug>", ...], "why": "<one sentence>", "store_gap": "<what the store lacked to decide, or null>", "statement_before": "<only when the statement changed>", "statement_after": "<only when the statement changed>"}`

Write `action: move` when you move an implementation line from one concept to another (name both in `why`). Write `action: none` for a source that yields no concept in scope. Write `action: hub` (with `concept: null` and the hub slug in `why`) for a hub you create, alias or merge.

## Do not

- Do not touch files outside `concepts/`, `hubs/`, `consumption/projects/` and `log.jsonl`. Do not run git.
- Quote YAML values that contain commas or colons.
- Do not read the source repositories; the note is the source for this test.
