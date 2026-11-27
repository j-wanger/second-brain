---
type: owner
date: 2026-11-26
decision: verification/5
channel: guided walkthrough in chat, led by the reviewer (Codex), question asked inline; relayed to the orchestrator by the reviewer (question file /tmp/second-brain-verification5-pending-question.md, as displayed; 626 words, SHA-256 86482df3d1a5de63ccd497ae9543ec0c39c8df35adcdeef45b4ee44449dc47eb)
atlas_event: none (to be recorded with the other verification decisions and the theme at theme closeout, under sources/owner/2026-11-25-walkthrough-recording-authorization.md)
---
# Walkthrough, verification/5: when a change must be checked, and which version the result covers

## The question put to the owner (asked inline; as relayed by the reviewer, exactly)
**Verification — decision 5 of 11: when must a change be checked, and which version does the result cover?**

I recommend checking a change before the step that relies on it, binding the result to what was actually checked, and repeating only the checks whose evidence no longer applies.

In practice:

- **Put required checks before the action they protect.** Normally, review and test a change before merging, publishing or activating it. Checks can be staged to fit the product's risks, dependencies and cost. Testing after merge can be appropriate when merging does not bypass a required gate, the change remains contained until the necessary checks pass, and failures can be identified and recovered from. A busy merge queue alone is not justification. If the main branch automatically supplies active agent instructions or running services, merging is already an exposure point.
- **Identify what the result actually covers.** Record the checked version and the relevant conditions: requirements and checking rules, tests, configuration, dependencies, tools, environment or external data where they affect the claim. Existing version records and content fingerprints can provide this without a new tracking system. Checking a local working copy is useful, provided the version being accepted is demonstrably covered; testing one checkout and then pushing a different branch is not. A matching file fingerprint alone does not prove the check passed, was trustworthy or used the right conditions.
- **Keep the checked work stable and bind the action to it.** Use a stable snapshot or another suitable mechanism so concurrent edits cannot silently change what a checker sees. At merge, publication or activation, verify that the evidence still applies to the actual target, and prevent a change between that verification and the action from substituting unchecked work. Reading a version shortly before acting still leaves time for it to change. A check that also fixes files must account for its resulting changes; its earlier verdict does not automatically cover them.
- **Invalidate affected evidence, rather than everything after every write.** A change to relevant content, requirements, dependencies or conditions requires the affected checks to be rerun or their continued applicability to be established. Unrelated edits need not cancel valid results, and a new commit identifier alone does not prove behavior changed. Keep the reason and scope of reused evidence clear. If the dependency boundary is uncertain, broaden the check. File names, timestamps, a clean text merge or a single run's observed file reads do not by themselves establish independence. Keep the stricter exact-version admission already agreed for active instructions and protected controls.
- **Check the combination that will be used.** Two changes that pass separately can fail together. Account for the target branch, relevant concurrent changes and the resulting built or deployed artifact. Use the checks needed to establish integration, or justified evidence that earlier checks still apply. This does not require a global merge lock, an elaborate queue, a complete retest after every unrelated edit, or a fixed age limit copied from another project.
- **Send failures to someone who can resolve them, with usable evidence.** Continuing with the original agent can save context, but a fresh session or another responsible worker may be appropriate. Preserve the failure, affected version, relevant conditions and unresolved work; no full transcript or new session is mandatory. Keep failed, stale, missing and superseded results distinguishable, and do not retry until a convenient pass hides an unresolved failure. Passing checks establishes evidence, not permission: existing authorization still counts within its scope, and tests cannot widen access, bypass a ban or approve a protected-control change.

I would replace the draft's committed-files-only rule, cancellation after every write and fixed return-to-author workflow with these requirements, while retaining enforced gates and verification of the version actually used.

**Agree with these refinements?**

## The owner's answer, exactly
Yes

## Scope
Adoption in chat of the fifth of the eleven verification decisions. Enforced gates and verification of the version actually used stay; the approved verification/1 to /4, agent-boundaries, agent-memory and harness-engineering controls stay in force; pending verification/6 to /11 prescriptions are not adopted. Not yet recorded in the Atlas (theme closeout).
