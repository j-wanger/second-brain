---
id: verification/3
theme: verification
question: What form does a check take?
principle: 'Match each check''s form to its spec: example tests where each input has one expected output, property checks over generated inputs or recorded runs where correctness is a relation.'
check: 'Inspect each check against the form of its spec. PASS: behaviour specified as a relation (round trip, ordering, an invariant over a sequence of states) has property tests over generated inputs or recorded runs, not only fixed examples; every model judge''s criteria are stored as a file written in a separate step; each judging call groups only criteria that read the same evidence. PARTIAL: one of the three missing. GAP: relation-type specs are checked only by a few examples and judges run on a generic ''is this correct'' prompt.'
status: proposed
ideas:
- checker-kind-follows-the-spec-form
- check-properties-over-the-trace
- judge-criteria-over-judge-model
- batch-judgments-by-shared-evidence
loose: []
from:
- verification/4
audit: passes
---
**Default:** Match each check's form to its spec: example tests where each input has one expected output, property checks over generated inputs or recorded runs where correctness is a relation. Where the spec needs a model judge, a strong model with the repository in view writes the judge's criteria in a separate step, and criteria share one judging call only when they need the same evidence. Whether code or a model checks at all follows [decision: "Which steps run as code rather than model calls?"], and a judge's verdict reaches code per [decision: "How does model output enter code, and how is that seam tested?"].
**Why:** Property-test writers found bugs, mostly wrong results, that only a property oracle could catch, and a check of one snapshot cannot see behaviour that unfolds across states. In one study, criteria written by a strong model with the repository in view mattered more than the judge model.
**Changes when:** Swapping the judge model flips verdicts on your runs (one judge swap flipped a verdict in one repository): there the judge model matters too, so choose it by measurement as well as the criteria.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
