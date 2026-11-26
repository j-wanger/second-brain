# Harness engineering theme: framing changes of 2026-11-26

Source: sources/owner/2026-11-26-walkthrough-harness-engineering-1-code-and-model.md (owner answer "agreed" on decision 1), for the opening's code-or-model clause, the code-or-model section's Default, Why and Changes when, and the opening of the second-brain project paragraph. Compared with themes/harness-engineering.md at 70910d48.

## The previous signed record (preserved, unchanged)
- consumption/agreed.json key theme:harness-engineering, state agreed, at 2026-11-22T02:37:51.500Z; statement SHA-256 7f3c278136e6f8b850b721847f06c3f59db588b4b353c7c806b54a1835db05aa, equal byte for byte to the theme body at 70910d48.
- Live copy: review/atlas-pulls/2026-11-26-4/state/theme:harness-engineering.json. Neither is edited, and no live acceptance is created.

## What changed in themes/harness-engineering.md
Only the lines below; every other line of the reading is unchanged. Status goes back to proposed, as ./sb batch pull sets it for text that differs from the signed record, until the Harness engineering theme closeout records the new text under the walkthrough recording authorization. ./sb propose is not used: it is not a full-theme path. The typed-answer and reader-testing sentences in the same section are decision 2's, marked pending, and not adopted by this change.

- Before:

      status: agreed

  After:

      status: proposed

- Before:

      Let code do every step it can, and take answers code reads through typed tools. Give a capable model a small, task-shaped tool set and do not script its investigation. Size compute and step caps from the task, not defaults. Split work only where it separates, with one writer per change. Supervise from outside the loop, never from silence. When work fails, retry only on a diagnosed cause, keep the run's state, and freeze what was accepted.

  After:

      Choose code or a model per step by need; take answers code reads through typed tools. Give a capable model a small, task-shaped tool set and do not script its investigation. Size compute and step caps from the task, not defaults. Split work only where it separates, with one writer per change. Supervise from outside the loop, never from silence. When work fails, retry only on a diagnosed cause, keep the run's state, and freeze what was accepted.

- Before:

      **Default:** where code can do a step, use code; build the rule-based version first, add a model call only if it beats that baseline, and let cheap code checks gate the paid model step [[deterministic-baseline-first]]. An abstaining checker answers fewer cases but answers them right [[abstaining-checkers-beat-models-on-their-subset]]. When code consumes an agent's answer, take it through a tool call with typed fields [[answers-code-reads-go-through-typed-tools]]. A write that must persist runs as a harness command, not a model tool call [[durable-writes-run-by-the-harness]]. Processes the agent operates live in files it can read [[keep-agent-operated-processes-as-code]]. Test the code that reads model output against real response shapes [[test-model-output-readers-with-real-shapes]].
      **Why:** text formats drift and tool calls go missing silently; one loop never read its done marker, so every task ran to the round cap [[done-signal-never-read]].
      **Changes when:** a step must classify input with no fixed form: there a rule-based baseline is no baseline, since rules phrased as facts escaped a regex classifier entirely while model calls caught most [[declarative-rules-escaped-form-classifiers]]. Typed answers and harness-run writes still hold.

  After:

      **Default:** choose code or a model by what each step needs: code for clear rules it performs reliably, a model for needed capability or worthwhile benefit; compare simpler adequate methods in proportion, and let reliable cheap checks gate costly work without silently excluding legitimate work [[deterministic-baseline-first]]. An abstaining checker answers fewer cases but answers them right [[abstaining-checkers-beat-models-on-their-subset]]. When code consumes an agent's answer, take it through a tool call with typed fields [[answers-code-reads-go-through-typed-tools]] (decision 2, pending). The workflow ensures a required authorized write completes or is reported pending or failed, checking its real destination; a model may draft it or call the tool [[durable-writes-run-by-the-harness]]. Processes the agent operates live in files it can read [[keep-agent-operated-processes-as-code]]. Test the code that reads model output against real response shapes [[test-model-output-readers-with-real-shapes]] (decision 2, pending).
      **Why:** choices are task-dependent and the evidence is bounded; optional tool calls went missing in anecdotes and small-model samples, and one loop never read its done marker, so every task ran to the round cap [[done-signal-never-read]].
      **Changes when:** representative checks show a method or filter missing required quality or legitimate work. Input form alone does not decide: rules phrased as facts escaped a regex classifier while model calls caught most, in a recall-only comparison [[declarative-rules-escaped-form-classifiers]].

- Before:

      - **second-brain** meets deterministic-baseline-first broadly: lint, fitcap, hub lists and consolidation are code, and workflow gates read schema-typed results. The agent sandbox checks settings by effect. Two-stage extraction meets fan-out-only-for-separable-work but is partial on full traces: resolvers get items and quotes, not the extractor's reading. Parallel lanes meet agent-per-working-copy, are partial on single-writer-agents (four resolvers write one store, a conscious trade) and on collisions (cross-lane duplicates go to a merge-repair agent), and have a gap on the parallel cap (trial 4). Workflow gates are partial on spend-before-the-run: a kept lane restarts cold (trial 3).

  After:

      - **second-brain** (prior recorded observations, not rechecked against the revised decision 1): lint, fitcap, hub lists and consolidation are code, and workflow gates read schema-typed results. The agent sandbox checks settings by effect. Two-stage extraction meets fan-out-only-for-separable-work but is partial on full traces: resolvers get items and quotes, not the extractor's reading. Parallel lanes meet agent-per-working-copy, are partial on single-writer-agents (four resolvers write one store, a conscious trade) and on collisions (cross-lane duplicates go to a merge-repair agent), and have a gap on the parallel cap (trial 4). Workflow gates are partial on spend-before-the-run: a kept lane restarts cold (trial 3).

## Related decision changes
- harness-engineering/1 replaced per its answer (principle, Default, Why, Changes when, check); its 2026-11-24 audit pass reopened for the new text; question title kept.
- Inherited-policy conflict: the owner-agreed map/1 is stricter (its check (b) and its Default and Why require code wherever code can do the work); a minimal alignment of only its code-versus-model clauses is drafted in review/harness-engineering-1-idea-rewordings-2026-11-26.md, not applied, for exact review and an actual replacement of its agreed record and bundle at the theme closeout, with the old record preserved.
- The pending harness-engineering/3 and /4 cross-references in harness-engineering/1 do not import their unapproved prescriptions.
- Governing-idea flag: deterministic-baseline-first (direct signed record 2026-11-16T05:55:50.816Z) and durable-writes-run-by-the-harness (no direct record, not yet covered by any agreed bundle) still state the replaced blanket rules. Faithful rewordings are drafted in review/harness-engineering-1-idea-rewordings-2026-11-26.md, not filed or applied; at the theme closeout the signed idea goes through an owner-accepted rewording proposal and the other through a direct statement edit, before the decision bundle is recorded, with the historical records preserved.
