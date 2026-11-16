---
name: Record the harness version with every result
aliases: [harness drift, pin the scaffold version]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: select-changes-with-the-deployed-agent, type: overlaps, why: "shared: a result belongs to one model plus harness; differs: that idea is about who picks a change"}
  - {to: ablation-ladder, type: supports, why: "an unrecorded harness change is an ingredient that moved between rungs"}
  - {to: scaffolding-expires-with-the-model, type: overlaps, why: "shared: harness and model interact; differs: this treats harness drift as a confound in any comparison, not as aids to retire"}
---
A change in an agent's quality or cost can come from its harness (prompt, tools, context handling, loop) with the model unchanged. Record harness and model version with every result, and compare results only within one version.

## Implementations
- notes/items/arxiv-org-abs-2607-03691.md: 35 releases of one coding-agent harness run with the model fixed and self-hosted, so no silent provider updates
- notes/items/arxiv-org-abs-2610-38610.md: each recorded repair score names its executor (model id, harness version, decoding settings), so scores go stale when the model behind a pinned name changes (unmeasured)
- notes/items/gh-humanlayer-advanced-context-engineering-for-coding-agents-blob-main-benchmark.md: reasoning effort changes cost 2-4x and outcome direction by model, so pin it beside the model in the run record and treat any change as a new baseline (unmeasured)
- notes/items/arxiv-org-abs-2410-03492.md: record provider route, exact model string, sampling settings, date and repeat count with each run, and freeze sampling settings per run series (unmeasured)
- notes/items/arxiv-org-abs-2505-20411.md: SWE-rebench runs every model in one minimal scaffold with one system prompt and fixed settings, so scores compare models, not scaffolds (unmeasured)
- bound: notes/items/arxiv-org-abs-2601-11868.md: Terminal-Bench 2.0 authors say model choice matters more than scaffold (unmeasured; contrasts model-scaffold-interaction)

## History
- 2026-11-16 b10: created from the harness-evolution study; no idea covered harness drift as a confound
- 2026-11-16 b11: refined with Repairs for Whom; overlaps relation to select-changes-with-the-deployed-agent; statement unchanged
- 2026-11-16 b11: refined with runner-images issue 14326; statement unchanged
- 2026-11-16 f-b11: runner-images issue 14326 line removed (verifier b11: antivirus state on a machine is not the agent harness or model); statement unchanged
- 2026-11-16 b13: pin-the-verifier (technique) attached; statement unchanged
- 2026-11-16 b14: refined with the SlopCodeBench post; statement unchanged
- 2026-11-16 b14: frame-attribute-copied (evidence+) attached from Pydantic AI; statement unchanged
- 2026-11-16 b15: refined with Ronacher's The Coming Loop; statement unchanged
- 2026-11-16 b15: refined with Parsimony; statement unchanged
- 2026-11-16 b15: log-compaction-per-run (technique) attached from OpenAI's compaction-summary misalignment reports; statement unchanged
- 2026-11-16 b16: refined with the benchmark-nondeterminism study; provider-and-settings-move-the-mean (evidence+) attached; statement unchanged
- 2026-11-16 b16: refined with SWE-rebench; statement unchanged
- 2026-11-16 f-b15: Ronacher's The Coming Loop line removed (verifier b15: a wish for legible loop changes says nothing about recording versions); Parsimony line removed and split to pin-metric-tool-version and preregister-runs-keep-failures (verifier b15: the analyzer is the scoring tool, not the harness); statement unchanged
- 2026-11-16 b17: bound from Terminal-Bench 2.0; statement unchanged
