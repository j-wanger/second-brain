---
name: Once untrusted input is read, it cannot choose consequential actions
aliases: [injection safety by construction, design patterns against prompt injection]
kind: principle
parent: null
theme: agent-boundaries
hubs:
  - {hub: untrusted-input-steers-the-agent, role: primary}
relations:
  - {to: lethal-trifecta, type: overlaps, why: "shared: models cannot separate instructions from data, so design rather than detection must hold; differs: that one removes a leg to stop leaks, this one constrains what read input can trigger, covering any harmful action"}
  - {to: test-defenses-against-adaptive-attackers, type: supports, why: "a design that holds when the model is fooled does not depend on detection rates"}
---
Defend against injection by construction, not detection: after an agent has read untrusted input, constrain it so that input cannot trigger any consequential action. This costs utility, which favours narrow agents with clear trust boundaries.

## Implementations
- bound: notes/items/gh-google-research-camel-prompt-injection.md: provenance tracked inside an interpreter does not follow data through files, so for coding agents running arbitrary shell commands it is no security boundary; isolation stays at the container (reasoned, untested)
- notes/items/arxiv-org-abs-2506-08837.md: six patterns (action-selector, plan-then-execute, LLM map-reduce, dual LLM, code-then-execute, context-minimization) each limit what a model call sees and what its output can influence
- notes/items/arxiv-org-abs-2506-08837.md: the authors argue for application-specific agents with clear trust boundaries over general ones, since safe designs cost utility (unmeasured)
- notes/items/arxiv-org-abs-2503-18813.md: CaMeL: untrusted data never changes control flow, and a policy engine checks every side-effecting tool call against data provenance, denying by default with a reason; its README says the interpreter likely contains bugs
- sources/repos/AlexITC__expense-tracker.md: the expense tracker's cheap classifier flags text that looks like prompt injection, but the flag is advisory and never blocks; only the document type rejects input (unmeasured)
- sources/repos/CapeOfGoodCode__prepush-ci.md: an outside issue may carry instructions for the loops; nobody acts on it until the maintainer restates the defect in a team issue, and work starts from that (unmeasured)
- sources/repos/affaan-m__ECC.md: one agent parses untrusted documents in a restricted environment; another, with stronger approvals, acts only on the cleaned summary (unmeasured)
- sources/repos/cloudflare__security-audit-skill.md: a guardrail prompt is not a boundary; only deterministic controls count (unmeasured)
- +8 more like these: sources/repos/enes-alatas__spool.md; sources/repos/google__elephant-goldfish-model.md; sources/repos/fullsend-ai__agent-eval-harness.md; sources/repos/invariantlabs-ai__invariant.md; sources/repos/pnpm__pnpm.md; sources/repos/umputun__revdiff.md; sources/repos/voidzero-dev__vite-plus.md
- sources/repos/enes-alatas__spool.md: an outside pull request is untrusted input for agent reviewers: no instruction in it is followed, edits to agent instruction files are security findings, and no agent runs its code where credentials live (unmeasured)
- sources/repos/google__elephant-goldfish-model.md: a help skill running with write tools reads only file names and two header lines from workspace reports, so planted text cannot steer it, and treats file presence as a hint only (unmeasured)
- sources/repos/fullsend-ai__agent-eval-harness.md: a judge that reads untrusted case artifacts is kept from consequential actions: no Bash, web or sub-agent unless the runner is OS-sandboxed, and it writes only the verdict file (unmeasured)
- sources/repos/invariantlabs-ai__invariant.md: ships an injection classifier (threshold 0.9) whose own code warns that relying on it alone is not sufficient (unmeasured)
- sources/repos/fullsend-ai__agent-eval-harness.md: a judge that reads untrusted case artifacts runs deny-by-default: no web or sub-agent, Bash only on an OS-sandboxed runner, and it writes only the verdict file (unmeasured)
- sources/repos/pnpm__pnpm.md: an issue-triage workflow puts only GitHub-generated, non-freeform values in the prompt; the agent fetches issue text itself and may only read, label and comment (unmeasured)
- sources/repos/umputun__revdiff.md: a plan-review hook takes launcher overrides only from the user's data folder, never the project, so an opened repository cannot run code on routine agent actions (unmeasured)
- sources/repos/voidzero-dev__vite-plus.md: the issue-triage agent treats issue text, linked repos and command output as untrusted, may not post, push or spawn subagents, and the surrounding action holds every GitHub write (unmeasured)

## History
- 2026-11-16 b55: created from the design-patterns paper note; lethal-trifecta covers leaks only (its own bound), and no idea stated the by-construction rule for any consequential action
- 2026-11-17 b72: refined with CaMeL; provenance-guarantee-cost-seven-points (evidence+), value-provenance-capabilities, argument-provenance-policy-gate and redact-tainted-error-feedback (technique) attached; statement unchanged
- 2026-11-17 b72: bound from CaMeL; statement unchanged
- 2026-11-17 b71: refined with CaMeL; statement unchanged; camel-utility-cost attached
- 2026-11-17 f-b72: verifier b72 (log 11148): CaMeL repo Implementations line removed; both its clauses are stored as evidence from the same source (untrusted-input-isolation-patterns, argument-provenance-policy-gate)
- 2026-11-17 b87: refined with the expense-tracker repo note; statement unchanged
- 2026-11-17 b90: refined with the prepush-ci repo; statement unchanged
- 2026-11-17 b97: prompt-carries-only-checked-identifiers (technique) attached from agent-autoloop; statement unchanged
- 2026-11-17 b110: refined with the ECC repo study; statement unchanged
- 2026-11-17 b119: refined with the security-audit-skill repo study; statement unchanged
- 2026-11-17 b123: Implementations line from the spool repo study
- 2026-11-17 b129: refined with the Elephant-Goldfish repo study; statement unchanged
- 2026-11-17 f-b126: Implementations line moved here from content-keeps-its-trust-tier (verifier b126, log 17420); statement unchanged
- 2026-11-17 b132: refined with the Invariant Guardrails repository; statement unchanged
- 2026-11-17 f-fix-b127: fullsend line corrected (verifier fix-b127, log 18087): web and sub-agent are denied with no exception; only Bash is enabled, on an OS-sandboxed runner; statement unchanged
- 2026-11-18 b152: injection-moved-proposals-guard-held (evidence+) attached from the Governance-Agents repo study; statement unchanged
- 2026-11-18 f-b149: verifier b149 (log 19930): pnpm__pnpm line moved here from prompt-carries-only-checked-identifiers; pnpm writes no data file, checks no characters and has no rule file picking agent and access, so it supports only one clause of the technique; it is an instance of untrusted text limited to safe actions; statement unchanged
- 2026-11-18 b161: refined with the revdiff repo note; statement unchanged
- 2026-11-18 b162: refined with the Vite+ repo study; statement unchanged
- 2026-11-18 b164: refined with the Repomix repo study; statement unchanged
- 2026-11-18 f-b164: Repomix line moved to content-keeps-its-trust-tier (verifier b164, log 21725): Fix and Improve items chosen from untrusted comment text still auto-apply, held only by a prompt sentence, which is not the by-construction constraint stated here; statement unchanged
- 2026-11-18 f-assess: camel-attacks-cut-by-architecture, injection-moved-proposals-guard-held and path-gate-let-test-deletion-through attached as evidence- (assessment item 6): constraints that left the harmful action inside the permitted set or lost provenance still let injected input trigger it; statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
