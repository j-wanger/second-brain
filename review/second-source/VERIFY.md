# Verifying the second-source pass (b176)

review/second-source/proposals.json holds one proposal per single-source idea, written under review/second-source/BRIEF.md. Code has already checked that quotes are verbatim and line numbers are in the source. You judge whether each proposal is right. Read-only: write only the output file named in your prompt.

For each proposal read the idea (concepts/<idea>.md), its one source item, and what the proposal points to (the new source note, the evidence item, or the target idea), in full.

- `line`: correct only if the source is independent of the idea's source (a different system, paper or author; an older note and a repo study of one repository count once) AND the proposed line shows the idea's rule itself, not only its topic, AND the line claims no more than the quote and its item say (scope, frequency, necessity, effect, certainty). A source that supports one clause of a two-clause rule is not enough unless the line says which clause.
- `attach`: correct only if the evidence item carries out or tests the idea's claim, with a matching comparison (rule 8 of review/promote/BRIEF.md), and comes from a source independent of the idea's.
- `demote`: correct only if (a) your own search (`./sb find` with 2-3 phrasings, a grep of the notes for the rule's distinctive terms) finds no independent second source, and (b) the parent's claim covers the idea, so a reader of the parent would accept it as a technique or finding of that claim. Topic overlap is not coverage. With no parent named, it is wrong unless no idea in the store could hold it.
- `merge`: correct only if the two ideas state the same rule.

Verdicts: `accept`, or `reject` with `should_be`: one of `hold` (keep the idea unchanged and list it as single-source for the owner), a different parent, or the second source you found. Output a JSON list: {"idea", "verdict", "should_be", "why"} (why: one sentence, with a quote if it settles it).
