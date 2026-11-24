---
name: A human approval counts as oversight only when it was a real check
aliases: [authority evidence vs oversight evidence, more gates less oversight]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
  - {hub: agent-oversteps-its-limits, role: also}
relations:
  - {to: fixed-boundary-over-approvals, type: overlaps, why: "shared: approvals at volume stop being a check; differs: this keeps the gates and says when an approval counts as oversight, that one replaces approvals with a boundary"}
---
Count a human approval as oversight only when it rests on an independent prior expectation, resolved surprises and a real attempt to falsify the work; otherwise it only records who authorized it. More gates can mean less oversight.

## Implementations
- sources/repos/Agile-V__agile_v_skills.md: Agile V's oversight skill counts an approval as authority evidence by default, and as oversight-effectiveness evidence only with an independent expectation, resolved surprises, a falsification attempt and recovery capability; it tracks gate bypass and waiver frequency (unmeasured)
- sources/repos/anthropics__oncall-kit.md: the weekly handoff trends a rubber-stamp fraction, diagnoses a human acted on with no recorded verification step, as the only early warning that the team stopped cross-examining a confident diagnosis (unmeasured)
- sources/repos/binwiederhier__ntfy.md: a maintainer shipped a large AI-written backend only after weeks of repeated diff reading, AI-made before-and-after comparisons, load tests and manual regression tests (unmeasured)
- sources/repos/binwiederhier__ntfy.md: a contributor policy accepts AI-assisted pull requests only if the submitter reviewed and tested them first, and closes ones that look unreviewed (unmeasured)
- sources/repos/tanjalshukla__HedwigCLI.md: an approval policy counts approvals under 5 s at half weight as rubber stamps and adds trust for slow, deliberate reviews (unmeasured)
- bound: sources/web/anthropic-com-research-ai-assistance-coding-skills.md: a sign-off that leans on the reviewer's debugging skill counts for less when that skill was learned with AI assistance, which cut comprehension most on debugging; the link to validation is the authors' 'may' (unmeasured)

## History
- 2026-11-17 f-b87: created (verifier b87, log 13081): b87 filed this as an Implementations line on fixed-boundary-over-approvals, but Agile V keeps its gates and states when an approval counts, a different idea; the line moved here, overlaps relation on both sides
- 2026-11-17 b114: Implementations line from the oncall-kit repo; statement unchanged
- 2026-11-17 b116: refined from the ntfy repo note; statement unchanged
- 2026-11-17 b116: refined from the ntfy repo note; statement unchanged
- 2026-11-18 b158: HedwigCLI rubber-stamp line added; statement unchanged
- 2026-11-18 b161: refined with the revdiff repo note; statement unchanged
- 2026-11-18 f-b161: verifier b161 (log 21432): sources/repos/umputun__revdiff.md line removed: an empty review not authorizing later changes is not about whether an approval was a real check; it fits consent-names-the-dangerous-step, whose counted body is at 242 of 250 words with 7 counted lines, so the line is held for an owner ruling (precedent f-b122, f-b148); statement unchanged
- 2026-11-24 b187: bound line from the AI-assistance learning RCT (resolves hold log 23466); statement unchanged
