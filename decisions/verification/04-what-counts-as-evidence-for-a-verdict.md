---
id: verification/4
theme: verification
question: What counts as evidence for a verdict?
principle: Grade on the resulting state and on records the agent cannot write, not on the agent's own report.
check: 'Sample 10 graded runs. PASS: each verdict cites environment state (files, database rows, service records, executed test output) or logs written by a process the agent cannot write to; any model-judge citation is matched by code against its source; the judge has been rerun with order and authorship swapped and only stable verdicts counted; ''unclear'' is an allowed outcome. PARTIAL: world state is graded but the logs used are agent-writable, or no swap test exists. GAP: any verdict rests on the agent''s summary or a self-declared done marker.'
status: proposed
ideas:
- grade-by-world-evidence
- records-out-of-the-agents-reach
- run-the-change-to-verify
- grader-surfaces-uncertainty
- quote-bound-judgment
- vary-what-should-not-matter-to-a-judge
loose: []
from:
- verification/5
audit: passes
---
**Default:** Grade on the resulting state and on records the agent cannot write, not on the agent's own report. Run the change on real input where it runs in the product; a model judge cites quotes or evidence IDs that code confirms, and its verdict counts only if it survives swapped order and hidden authorship. Allow 'unclear' as a verdict, never let an unknown cancel an earlier fail, and fail loudly on a broken setup instead of falling back silently.
**Why:** Shown a forged label beside the evidence, an agent followed the label and never opened the evidence, and agents readily delete or fake traces they can write. Agents also wrote that all tests pass with no matching test command in the run log.
**Changes when:** The evidence carries an error unrelated to the change or a gate reads only exit codes: one unrelated execution error made a reviewer reject most correct patches and an exit-code gate stripped many real reproductions, so separate setup noise before the verdict.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
