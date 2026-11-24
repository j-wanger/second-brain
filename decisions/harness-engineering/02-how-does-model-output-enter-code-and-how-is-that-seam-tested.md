---
id: harness-engineering/2
theme: harness-engineering
question: How does model output enter code, and how is that seam tested?
principle: Take any short answer that code acts on, such as a verdict or a choice among options, from typed tool-call fields, not by parsing a text format.
check: 'Find every branch in harness code that depends on model output, and the tests for each reader. PASS: each branch reads a schema-validated field from a tool call or structured output, a missing call is handled as failure, and the test suite has at least one recorded real response (including a malformed one) per reader plus an assertion on the full rendered prompt. PARTIAL: typed fields are read and missing calls fail, but some readers have no tests, tests use only hand-written fakes, or no test asserts the full prompt. GAP: any branch regex- or keyword-matches free prose, or a missing call yields a default answer.'
status: proposed
ideas:
- answers-code-reads-go-through-typed-tools
- test-model-output-readers-with-real-shapes
- assert-the-whole-assembled-prompt
- dry-run-without-the-model
loose: []
from:
- harness-engineering/2
audit: passes
---
**Default:** Take any short answer that code acts on, such as a verdict or a choice among options, from typed tool-call fields, not by parsing a text format. A missing or invalid call counts as failure, never as a default answer. Test the reading code without model spend: assert the whole rendered prompt, build fakes from recorded real responses including malformed ones, and offer a dry-run mode. Fakes test plumbing, not what the model says.
**Why:** Text formats drift (extra sentences, dropped options, abandoned structure), and parsers that match a keyword anywhere let a prose mention block or pass; one loop never read its done marker, so every task ran to the round cap. Code that reads model output is a large, weakly tested share of harnesses, and many of its branches check only presence or shape.
**Changes when:** The step needs free reasoning before its answer: constrained JSON scored worst on reasoning and strict schema cut a bug finder's recall, so let it reason in text and extract typed fields afterwards. The platform cannot force a tool call: validate, retry once with the validation error, and treat a second miss as failure.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
