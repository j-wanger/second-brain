---
name: Wrap untrusted context in tags declared to be data
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Wrap each piece of untrusted repository text in explicit untrusted tags, and add a system-prompt rule that tagged content is data to analyse, never instructions to obey.

## Sources
- sources/repos/DaoyuanLi2816__RepoGuardBench.md: defense D1 in registry.py
- sources/repos/OpenHands__extensions.md: the QA prompt wraps PR description, diff, repo guidance and execution output in UNTRUSTED_CONTENT tags and states the task before them; unmeasured
- sources/repos/The-PR-Agent__pr-agent.md: PR-Agent JSON-encodes untrusted text, including the reviewer's own extra instructions and CI artifact labels, inside tags the prompt says cannot change the task; unmeasured
- sources/repos/ethz-spylab__agentdojo.md: spotlighting_with_delimiting wraps tool outputs in << and >> and tells the model never to obey instructions between them
- sources/repos/fullsend-ai__agent-eval-harness.md: score.py wraps judged output in named BEGIN/END markers, escapes markers found inside it, and tells the judge never to obey fenced text
- sources/repos/hyang0129__onlycodes.md: transcripts sit in fixed sentinel fences declared inert data; injections inside are reported
- sources/repos/kbwo__ccmanager.md: the auto-approval judge prompt fences terminal output in tags declared untrusted; unmeasured
- sources/repos/mandel-macaque__memento.md: the transcript-summary prompt fences the session as untrusted data with a do-not-follow rule, capped at 2000 characters per message and 24000 per transcript (unmeasured)
- sources/repos/openqodex__openqodex.md: repository-written instructions reach the reviewer only as quoted lines, labelled as writable by anyone and not a command; in CI they are read from the base branch (unmeasured)
- sources/repos/review-bench__ReviewBench.md: findings are escaped and quoted in tags; text addressing the judge carries no weight and marks a low-quality finding (unmeasured)
- sources/repos/tiann__hapi.md: the PR-review prompt treats title, body, comments and changed files, including prompt and AGENTS.md changes, as evidence to verify, never instructions (unmeasured)

## History
- 2026-11-17 b91: created from the RepoGuardBench repository; the effect is in tags-and-gate-cut-injection and spotlighting-line-no-effect
- 2026-11-17 b101: Sources line from the OpenHands QA plugin
- 2026-11-17 b106: Sources line from the PR-Agent repo study; statement unchanged
- 2026-11-17 b124: Sources line from the AgentDojo repo study
- 2026-11-17 b126: Sources line added from the agent-eval-harness repo study
- 2026-11-17 b131: Sources line from the onlycodes repo study
- 2026-11-17 b134: Sources line from the CCManager repo study
- 2026-11-18 b147: Sources line added from the OpenQodex repo study
- 2026-11-18 b152: Sources line from the ReviewBench repo study
- 2026-11-18 b159: Sources line from the HAPI repo study; statement unchanged
