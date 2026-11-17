---
repo: IcyFeather233__Awesome-LLM-Agent-Trajectory-Analysis
url: https://github.com/IcyFeather233/Awesome-LLM-Agent-Trajectory-Analysis
commit: 85ff46a3f791a67de0e7bfdb6863449e1a12dd7d
studied: 2026-11-16
files_read: [README.md]
---
A curated paper list accompanying an IEEE TSE 2026 survey on LLM agent trajectory analysis: failure taxonomy, failure attribution, enhancement/repair, monitoring tools and benchmarks. The repo holds only the README, the survey PDF and a cover image; no code.

## Items

### 1. finding: Survey of 55 papers (from 1,652 retrieved) reports step-level failure attribution is still around 40% in common benchmark settings
file: `README.md`
> - Step-level attribution remains challenging (around 40% in common benchmark settings).
file: `README.md`
> From 1,652 initially retrieved papers, 55 were retained for final analysis.
limits: survey summary; benchmarks, models and metric behind the ~40% are not named in the README; time window early 2025 to April 2026.

### 2. idea: Agent failures live in long, language-heavy multi-step trajectories rather than in deterministic code, so trajectory analysis is the route to diagnosis, root-cause attribution and system fixes
file: `README.md`
> LLM-based agent systems increasingly behave like a new software paradigm. Their failures are often not deterministic code bugs, but are embedded in long, language-heavy, multi-step trajectories (reasoning, communication, tool use, environment feedback). This makes trajectory analysis the core path for:
> - Diagnosing failures
> - Attributing root causes
> - Guiding system-level fixes and optimization

### 3. idea: Judge failure-attribution methods by whether they help repair the agent, not by attribution accuracy alone, and judge agents on multiple dimensions (constraints, alignment, safety) rather than binary task success
file: `README.md`
> - Move from attribution accuracy metrics to repair-utility and enhancement-oriented metrics.
> - Build richer, larger, and more diverse full-observability benchmarks.
> - Shift evaluation from binary success/failure to multi-dimensional capability assessment.
file: `README.md`
> - Extend failure definitions beyond task completion to constraint fulfillment, alignment, and safety.
