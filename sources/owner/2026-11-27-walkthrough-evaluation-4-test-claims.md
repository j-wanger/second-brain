---
type: owner
date: 2026-11-27
decision: evaluation/4
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; exact displayed question below (593 words; SHA-256 7939f35426132e40f303eaa70a689d9595769461d9f1d3390561842de1057e43)
atlas_event: none (to be recorded with the Evaluation decisions and theme at theme closeout under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, evaluation/4: what a test result can establish

## The question put to the owner (asked inline, exactly)
**Evaluation — decision 4 of 9: what can a test result legitimately tell us?**

I recommend matching the strength and scope of a conclusion to what the test actually establishes:

- **State the claim, then choose evidence that can support it.** A regression test can show that a known problem is fixed; a practice run can help improve the system. Neither alone establishes performance on unfamiliar work. Broader claims need suitably independent cases covering the relevant differences, such as projects, task types or domains. Repeatedly selecting changes against a hidden score can still fit that test. Keep development evidence and evidence of generalization distinguishable, without requiring a new holdout for every small check.

- **Define what information and learning belong in the test.** Normal retrieval, user clarification, project knowledge and learning across sessions may be exactly what the product needs. Test them under their intended conditions. Keep unintended answers and future information from reaching scored decisions through memory, helpers, simulated users, tools or feedback. A simulated user may know more than the agent, but its assistance must reflect the role being tested. Distinguish independent attempts from a continuing learning sequence; do not empty all memory by default or present a sequence that learned from earlier answers as independent tests.

- **Check relevant leakage and comparison conditions before relying on the result.** Inspect the actual setup and access boundaries, with logs and suitable probes where useful. A clean scan, a canary or an instruction to avoid answers does not by itself prove isolation. Public availability and training dates are clues, not proof that answers were or were not memorized. Distinguish possible exposure, observed use and demonstrated impact. If an affected result cannot support the claim, repair and rerun it, exclude it transparently or narrow the claim; preserve the original attempt and reason. Disclose problems discovered after scoring.

- **Make the test fair to valid solutions.** Expected behaviour should follow from the accessible task, project contract and relevant conventions. Correct mistaken instructions, tests or reference answers and keep material gaps visible. Close routes that bypass the capability being claimed or violate requirements, while allowing legitimate simpler solutions. Retrieval, caching or a different implementation can be valid. Check important production differences and relevant variations in wording or tools; verify that supposed meaning-preserving changes really preserve the task. No compulsory rewrite suite or fixed robustness formula.

- **Check whether the result answers the actual decision.** For example, predicting which tasks are difficult may help route work, but does not show which attempt at the same task should be stopped. Assess a monitor against its intended use and relevant simple alternatives. Revisit reused benchmarks when exposure, repeated tuning, saturation or changing product needs weaken their usefulness. Refresh, supplement or retire them as justified; age alone does not invalidate a test, and old regression cases may remain valuable.

- **Test security claims against the relevant adversary.** Specify the attacker's access, knowledge and resources, and include adaptation when the claim requires resistance to an adapting attacker. Fixed attack cases still help catch regressions. Check that the attack test actually exercised the boundary, whether the protected outcome held and whether legitimate work remains possible. An ineffective attack, broken test or finite set with no successes does not prove general safety. Simulated attackers are one useful method, not a required new platform.

I would replace the draft's universal six-route audit and blanket restrictions with these requirements, and repair the check accordingly. Existing records can suffice; this does not authorize new experiments, broader access or changes to protected controls.

**Agree with these refinements?**

## The owner's answer, exactly
Agreed

## Scope
Adoption in chat of Evaluation decision 4 with the displayed refinements. Evaluation decisions 1 through 3 remain approved; later decisions remain pending. Existing authority, acceptance requirements and protected limits remain. This authorizes policy and checker consistency work, not new runtime experiments, broader access or protected-control changes. Atlas recording is batched at theme closeout. Existing direct READ choices are preserved; this is not a direct agreement to each bundled idea.
