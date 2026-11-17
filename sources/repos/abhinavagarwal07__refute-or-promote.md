---
repo: abhinavagarwal07__refute-or-promote
url: https://github.com/abhinavagarwal07/refute-or-promote
commit: 7a1e1393d6d4ac4736cf3efa1ed73dca5cf256e2
studied: 2026-11-16
files_read: [README.md, strat.md]
---
A single orchestration prompt (plus an arXiv link) that drives a lead coding agent to hunt for CVEs by running candidate vulnerabilities through escalating rounds of creative versus adversarial sub-agents.

## Items

### 1. instance: Adversarial "kill rounds": per candidate, creative sub-agents argue it is a bug while more adversarial sub-agents try to refute it concurrently; survivors are promoted to rounds with more agents and a stronger model (unmeasured).
file: `strat.md`
> 1. Launch 1 creative sonnet to analyze the candidate and think how it can be a vulnerability
file: `strat.md`
> 2. Launch 2 adversarial sonnet to critique/kill the candidate as not a CVE and not a bug
file: `strat.md`
> 2. Launch 2 adversarial sonnet + 1 adversarial opus to critique/kill. Provide varying level of existing context to each agent.
file: `strat.md`
> 6. We must avoid false positives - you can launch more (but not less) kill rounds/agents per candidate.

### 2. instance: Final check by a different vendor's model with a deliberately minimal prompt, whose objections must be addressed before a candidate is accepted (unmeasured).
file: `strat.md`
> if a candidate passes the final round, you must do a codex critique on it (super-final round) and address all of its concern (launch more agents if required) before declaring candidate as likely_cve. To do that use:
file: `strat.md`
> Ask session-name to user. In the prompt, provide minimal info about the bug and why its a problem. you can add reference to any .md file if required. Ask codex to critique & analyze. Provide very concise prompt to codex (its smart itself). Ask codex to return concise technical points and analysis (avoid long english prose). If codex kills a candidate only partially, you can launch more creative agents to improve the candidate considering codex analysis (move back to "Final round"). Provide poc code (just the filepath) and its output (filepath) to codex as well (if any). Give codex maximum timeout and expect it to be slow.

### 3. instance: Varying how much context each parallel sub-agent gets, to diversify their judgments (unmeasured).
file: `strat.md`
> 1. Launch 2 creative sonnet to analyze the candidate and think how it can be a vulnerability. Provide more context to 1 agent and less to another.

### 4. instance: Long-running hunt state lives in files: a candidate queue, an analyzed list with status, one directory per candidate, and archived sub-agent outputs (unmeasured).
file: `strat.md`
> 2. Maintain list of potential candidates in claudy/potential_candidates.md
file: `strat.md`
> 3. When you analyze a candidate, move it from claudy/potential_candidates.md to claudy/analyzed_candidates.md. Keep it updated concisely with the status per candidate
file: `strat.md`
> 7. archive the findings of subagents instead of throwing it away in claudy/research or claudy/cand_{N}/research as appropriate.

### 5. instance: Verification rounds run on one candidate at a time, never batched or concurrent across candidates (unmeasured).
file: `strat.md`
> 9. "Analysis & kill rounds" are supposed to be done for ONLY 1 candidate at a time - do NOT batch multiple candidates together or run these rounds concurrently for different candidates.
