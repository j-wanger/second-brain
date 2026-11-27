---
name: "Judge a part's workflow benefit by the whole run"
aliases: [measure the share first, tool speed-up vs wall clock]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: "cost-beside-accuracy", type: "supports", why: "both judge a change by what the whole run costs, not only the part it targets"}
---
A faster or cheaper part alone does not establish an overall benefit. For workflow claims, check relevant outcomes and total costs, including downstream effects; component measurements remain useful within their stated scope.

## Implementations
- notes/items/linear-app-blog-ci-bottleneck-reworked.md: Linear measured fixed setup per shard before adding shards; at the old setup cost, eight shards would spend 15-19 runner-minutes on setup alone
- notes/items/linear-app-now-ci-bottleneck-reworked.md: at 110-140 s of setup per shard, eight shards would spend more time on setup than on tests, so setup cuts came first
- notes/items/gh-parcadei-continuous-claude.md: 95% token savings claimed for code summaries, no quality result (avoid)
- notes/items/gh-mksglu-context-mode.md: context-mode's benchmark covers 21 scenarios over captured fixtures and measures context bytes only, never task outcome (the case to avoid)
- sources/repos/OthmanAdi__planning-with-files.md: a whole-task with/without token figure (+68%) was labelled the cost of per-call plan re-injection, which it never isolated; the text now states the measured per-call figure (the case to avoid)
- notes/items/entire-com-blog-improving-agentic-search-in-coding-agents.md: before crediting a tool change with a time saving, split agent time into model time and tool time from the run journals (the note's advice, unmeasured)
- notes/items/arxiv-org-abs-2601-00753.md: a hard size cap forces work splits that each pay fixed CI overhead, so median time per unit can fall while total time rises (the note's inference)
- notes/items/pureadmin-qub-ac-uk-ws-portalfiles-portal-724967-lean-software-management-bbc-wo.md: a lead time that starts at 'ready' can improve when waiting moves into the unrecorded front end; record the full span when a cap changes (the note's inference)
- +7 more like these: notes/items/gh-jetbrains-research-the-complexity-trap.md; notes/items/openai-com-index-better-prompt-caching-for-gpt-6.md; notes/items/invariantlabs-ai-blog-mcp-security-notification.md; notes/items/gh-nodejs-node-issues-66584.md; notes/items/arxiv-org-abs-2607-02911.md; sources/repos/headroomlabs-ai__headroom.md; sources/repos/thedotmack__claude-mem.md
- notes/items/gh-jetbrains-research-the-complexity-trap.md: record turns and cost per run with every context change, since a change can cost more through extra turns than it saves in tokens (unmeasured recommendation drawn from the elongation result)
- notes/items/openai-com-index-better-prompt-caching-for-gpt-6.md: before building cache breakpoints or prewarming, measure hit rate as cached tokens over total input per run from existing runs (unmeasured)
- notes/items/invariantlabs-ai-blog-mcp-security-notification.md: since one element's text can change how other tools are used, a context element's effect can come through other tools, so credit whole-context variants (the note's inference)
- notes/items/gh-nodejs-node-issues-66584.md: setting or disabling a compile cache in CI is a one-line change that moves cost silently, so measure it on the affected platform first (unmeasured)
- notes/items/arxiv-org-abs-2607-02911.md: record steps and cached versus uncached tokens per run, not only total tokens, so a change that looks cheaper per call cannot hide extra recovery steps or cache breaks (the note's rule)
- sources/repos/headroomlabs-ai__headroom.md: before tuning compression defaults, a read-only audit of the agent's own transcripts sizes the addressable bytes for each candidate mechanism, so defaults come from traffic (unmeasured)
- sources/repos/thedotmack__claude-mem.md: the read gate denies a whole-file Read only from 32 KB up, since a deny costs turns that each re-read the whole context, set against the file it keeps out (design rationale, unmeasured)

## History
- 2026-11-16 b31: created from Entire's agentic-search post; no idea covered measuring a part's share of the run before crediting a change to it
- 2026-11-16 b35: fine-selection-slower-than-run-all (evidence+) attached from the Ekstazi paper; statement unchanged
- 2026-11-16 b39: refined with Linear's CI post; linear-ci-wait-flat-as-suite-grew, shard-setup-cut-to-40s, cache-restore-lost-to-rebuild, merged-short-checks-saved-ci, shared-module-registry-biggest-win (evidence+), non-gating-writes-off-critical-path and shard-by-measured-duration (technique) attached; statement unchanged
- 2026-11-16 b39: refined with the second Linear note; statement unchanged
- 2026-11-16 b41: refined with the agent PR review-effort paper; statement unchanged
- 2026-11-16 b40: selected-job-slower-than-sharded-full (evidence+) attached from Google's speculative testing paper; statement unchanged
- 2026-11-16 b40: queue-arrival-vs-service-rate (technique) attached from Tian Pan's merge-queue post; statement unchanged
- 2026-11-16 b44: hook-cost-per-firing (evidence+) attached from the rulestack post; statement unchanged
- 2026-11-16 b44: agent-time-mostly-local-work, tests-dominate-agent-session-time (evidence+) and bucket-agent-time-from-logs (technique) attached from the each::labs post; statement unchanged
- 2026-11-16 b48: refined with a note on the BBC Worldwide lean case study; statement unchanged
- 2026-11-16 b51: edit-helper-alone-raised-cost (evidence+) attached from SWE-Edit; statement unchanged
- 2026-11-16 b51: refined with the reasoning-effort study; design-prompt-cost-reliability (evidence+) attached; statement unchanged
- 2026-11-16 b52: codegraph-cut-reads-raised-cost and skipped-waste-saved-its-reasoning-too attached; statement unchanged
- 2026-11-16 b53: refined with the Complexity Trap repo study; statement unchanged
- 2026-11-16 b53: refined with context-mode; statement unchanged
- 2026-11-16 m-b51: reasoning-effort study Implementations line removed: it restated design-prompt-cost-reliability, which the b51 lane also attached here; one outcome per item; statement unchanged
- 2026-11-16 b60: refined with Continuous Claude; statement unchanged
- 2026-11-16 b66: refined with OpenAI's GPT-6 prompt caching guide; statement unchanged
- 2026-11-17 b69: refined with Invariant Labs' MCP post; statement unchanged
- 2026-11-17 b78: refined with Node issue 66584; per-file-cache-slower-under-scanner, cpu-profile-missed-filter-io and packed-cache-saved-few-percent (evidence+) attached; statement unchanged
- 2026-11-17 b81: refined with CoACT; token-level-compression-raised-steps (evidence+) attached; statement unchanged
- 2026-11-17 b83: time-only-the-agent-process (technique) attached from the Artificial Analysis index; statement unchanged
- 2026-11-17 b101: refined with the planning-with-files changelog; statement unchanged
- 2026-11-17 b130: refined with the headroom repo study; statement unchanged; savings-measured-only-by-holdout (technique), compressing-small-results-cost-turns, identical-reread-dedup-negligible and compression-latency-depends-on-prefill (evidence+) attached
- 2026-11-18 b159: Implementations line from the claude-mem repo study; statement unchanged
- 2026-11-18 c: profile-agent-budget-by-semantic-labels demoted to technique profile-agent-budget-by-semantic-labels, attached here (Aggregating traces 'under short stable labels ... weighted by tokens, time or operations' is a specific way to do judge-part-changes-by-whole-run's 'measuring that part's share' of the run.)
- 2026-11-18 f-assess: skipped-waste-saved-its-reasoning-too also attached as evidence- (assessment item 6): savings exceeded the removed part's attributed share 1.3-2.8x; statement unchanged, rewording proposed
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-27 evaluation closeout: relations revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
- 2026-11-27 p: owner accepted proposal judge-part-changes-by-whole-run@evaluation-walkthrough-2026-11-27; statement replaced
- 2026-11-27 evaluation closeout: display name revised per evaluation/7 (sources/owner/2026-11-27-walkthrough-evaluation-7-attribution-and-cost.md; review/evaluation-7-idea-rewordings-2026-11-27.md) after the accepted rewording was pulled.
