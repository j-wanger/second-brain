# verification/11: governing-idea rewordings and metadata inventory (2026-11-26)
Drafts for the reviewer's review, not applied or filed. Source: sources/owner/2026-11-26-walkthrough-verification-11-improving-retiring-checks.md (owner answer "Yes"). Reading basis: review/codex-review/verification-11-preread-2026-11-26.json (targeted: 91 of 202 filed items, all three governing ideas, 52 findings and 36 techniques, six existing local research notes, the approved map/3 main text and the reviewer's incoming main, frontmatter and relations-only reads); not all 202 items, the primary studies or runtime experiments. Signed ideas go through ./sb propose and owner acceptance at the verification theme closeout; unsigned and READ-recorded ones are direct edits with History then (scripts/propose.py accepts only agreed records).

## checks-judged-by-action (direct READ record 2026-11-16T21:21:39.209Z, not agreed)
- Conflict: its statement counts an unacted finding as a false positive whether or not it is right and retires checks by their unacted rate; verification/11 judges correctness, worth and action apart, counts misses, blocks, severity, coverage and effort, uses proportionate evidence without a per-check tracker or action rate, and considers repair as well as removal.
- Current (35 words): "Applied to checks: count a finding nobody acts on as a false positive, whether or not it is technically right. Track that rate per check, and reword, demote or retire checks whose findings go unacted."
- Draft (38 words): "Applied to checks: judge a finding's correctness, worth and whether it was acted on apart, beside severity, misses, blocks and effort. An unacted finding is not thereby wrong; weigh repairing a noisy check beside reducing or retiring it."
- Display name: "Judge a check by its contribution, not by action alone" (slug kept; current "Judge a check by whether its findings get acted on").
- Path: direct edit with History; the READ record and its document are preserved exactly, including its override of inherited bundle agreement; no proposal, acceptance question or invented agreement at the theme closeout.

## exceptions-retire-by-check (signed 2026-11-16T21:21:55.035Z)
- Conflict: its statement has every entry state when it retires and code check it; verification/11 records reason, scope, follow-up, authority and remaining coverage, lets a lasting exclusion carry a continuing justification instead of an arbitrary expiry, needs no script per entry and verifies exits by code where it helps and review where judgment is needed.
- Current (34 words): "An exception list (known flakes, skipped tests, rules) states for each entry when it retires, and code checks that condition. Entries with no checked exit go stale unseen and keep hiding what they cover."
- Draft (37 words): "An exception (known-failure label, skip, suppression or waiver) records its reason, scope, follow-up, required authority and remaining coverage, with an ending or reconsideration condition. Verify its exit, by code where it helps; silence does not prove repair."
- Display name: "Every exception records its scope and an exit or reconsideration condition" (slug kept; current "Every exception entry carries a retirement check").
- Path: ./sb propose (signed rewording), owner acceptance, pull; signature intact until then at the theme closeout.

## more-findings-dilute-each (unsigned; no direct record, not covered by any agreed bundle)
- Conflict: its statement asks to measure the acted-on share against findings per review on your own runs; verification/11 requires no per-check action rate, rejects treating this evidence as a universal cap and judges filtering by useful findings lost as well as noise removed.
- Current (34 words): "More findings per review may dilute attention to each, so findings get weaker and resolution slower. The evidence is weak and correlational; measure the acted-on share against findings per review on your own runs."
- Draft (36 words): "More findings per review may dilute attention to each; the evidence is weak and correlational and sets no universal cap. Judge any filtering by the useful findings it loses as well as the noise it removes."
- Display name: kept.
- Path: direct edit with History at the theme closeout.

## Reconciliation with verification/6 (flagged for review)
- review/verification-6-metadata-2026-11-26.json already queues advise-not-gate-quality-checks's relation why (to checks-judged-by-action), replacing only the suffix "this one sets checks to advise only" with "this one keeps unvalidated signals advisory". That entry and its review history stay byte-identical in the verification/6 files.
- The relation's first clauses (judged by what the agent does with it; tunes or retires checks by their acted-on rate) also conflict with verification/11, so this inventory carries one full substitution of the original why: before is the whole current string, after keeps verification/6's approved advisory wording ("this one keeps unvalidated signals advisory") and corrects the rest.
- At the closeout this full verification/11 substitution supersedes the narrower verification/6 candidate for that one field: apply it once, from the original text, and do not also apply the verification/6 suffix replacement. The JSON entry records this as supersedes.

## Compatible, unchanged
- advise-not-gate-quality-checks's relation to enforce-advice-at-action-points (queued in verification/6 as type bounds) and record-why-each-instruction-exists's relation to scaffolding-expires-with-the-model are not touched here. scaffolding-expires-with-the-model's own policy is pending and not adopted; only its relation reason is a compatibility candidate below.
- For the theme closeout (not changed here): the cost line "These need code, not judgement." in Where being wrong costs most is to be checked against the approved evidence and control rules (code where it helps, review where judgment is needed).
- Excluded as archival records, not rewritten: confidence-from-outcome-records, self-granted-gate-exceptions-pile-up and obeyed-ban-hides-its-refutation (status dropped).
- Apart from the reconciled field above, no idea-and-field pair here duplicates the verification/1 to /10 or harness-engineering closeout inventories.

## Metadata inventory (exact before and after, each before string verified once in its file)

| idea | field | before | after |
|---|---|---|---|
| checks-judged-by-action | relation why (to enforce-advice-at-action-points) | a check placed where work happens is what gets acted on; this judges whether it was | a check placed where work happens can make action possible; this judges its contribution, action among other signs |
| enforce-advice-at-action-points | relation why (to checks-judged-by-action) | this judges whether a placed check gets acted on | this judges a placed check's contribution, including whether it is acted on |
| checks-judged-by-action | relation why (to exceptions-retire-by-check) | shared: entries in a rule or check list retire by a stated, checked condition; differs: here the condition is the measured rate of unacted findings | shared: checks and list entries change or retire on stated evidence; differs: here the evidence is a check's contribution, there an exception's verified exit |
| exceptions-retire-by-check | relation why (to checks-judged-by-action) | shared: checked retirement of list entries; differs: that idea retires checks by their measured rate of unacted findings | shared: retirement rests on stated evidence; differs: that idea judges checks by their contribution, this one verifies an exception's exit |
| exceptions-retire-by-check | relation why (to scaffolding-expires-with-the-model) | shared: an aid or exception is removed once the failure it answers stops; differs: this covers any exception list, and the exit is checked by code | shared: an aid or exception can be removed when evidence shows the need it answers has ended; differs: this covers any exception list, with its exit verified, by code where it helps |
| scaffolding-expires-with-the-model | relation why (to exceptions-retire-by-check) | shared: an aid or exception is removed once the failure it answers stops; differs: that idea covers any exception list with a code-checked exit | shared: an aid or exception can be removed when evidence shows the need it answers has ended; differs: that idea covers any exception list with a verified exit |
| record-why-each-instruction-exists | relation why (to exceptions-retire-by-check) | differs: that one is an exit condition code checks, | differs: that one is a verified exit condition, |
| more-findings-dilute-each | relation why (to checks-judged-by-action) | shared: a finding counts by whether it is acted on; differs: this one says the number of findings per review can lower that share | shared: whether findings are acted on is one sign of a check's contribution; differs: this one says the number of findings per review may lower that share |
| exceptions-retire-by-check | io.operation | state with each entry the condition that retires it, and have code check that condition | state with each entry its scope and the condition that ends it or triggers reconsideration, and verify that condition, by code where it helps or by review |
| exceptions-retire-by-check | io.output | a list that shrinks when entries stop holding | a list whose entries end when their exit is verified, while justified lasting exclusions stay visible |
| advise-not-gate-quality-checks | relation why (to checks-judged-by-action) | shared: a finding is judged by what the agent does with it; differs: that one tunes or retires checks by their acted-on rate, this one sets checks to advise only | shared: a finding is judged partly by what is done with it; differs: that one judges checks by their contribution with proportionate evidence, this one keeps unvalidated signals advisory |

## Bundle refreshes at the closeout
- decision:context-engineering/2: record-why-each-instruction-exists (new)
None of the three governing ideas is in an agreed bundle; each listed bundle includes an idea whose relation metadata these candidates would change. Re-record it with an exact reviewed bundle refresh at the closeout, its policy unchanged and no new approvals invented.

## Closeout queue (reviewer-accepted 2026-11-26 at 851c45fa; review/codex-review/verification-11-audit-2026-11-26.md)
- Accepted as unapplied candidates: the three drafts above (38, 37 and 36 words), with their display names, and the eleven metadata entries in review/verification-11-metadata-2026-11-26.json.
- Signed (./sb propose, owner acceptance, export, pull at the closeout; signature intact until then): exceptions-retire-by-check. Direct edit with History: checks-judged-by-action, its READ record (2026-11-16T21:21:39.209Z) and override preserved exactly, with no proposal or invented agreement; and more-findings-dilute-each.
- The advise-not-gate-quality-checks relation to checks-judged-by-action is applied once at the closeout from this full substitution, superseding the verification/6 suffix candidate for that field.
- Bundle refreshes: decision:context-engineering/2 new; ten queued in total.
