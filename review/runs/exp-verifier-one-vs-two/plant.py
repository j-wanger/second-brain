import json, os, sys
S = sys.argv[1]
os.chdir(S)
lines = open('log.jsonl', encoding='utf-8').read().split('\n')
trail = lines[-1] == ''
def getl(n): return json.loads(lines[n-1])
def setl(n, d): lines[n-1] = json.dumps(d, ensure_ascii=False)
def rep(path, old, new):
    t = open(path, encoding='utf-8').read()
    assert t.count(old) == 1, (path, old)
    open(path, 'w', encoding='utf-8').write(t.replace(old, new))
def logmod(n, **kw):
    d = getl(n); assert d['batch'] == 'b160'
    for k, v in kw.items(): d[k] = v
    setl(n, d)
def word_count(s): return len(s.split())

# ---- support
rep('evidence/reachable-eval-files-contaminated-baselines.md',
    'baselines that read the skill off disk scored up to 1.00.',
    'baselines that read the skill off disk scored 1.00 on every case.')
rep('evidence/one-agent-with-class-list-matched-pipeline.md',
    'a bare single prompt once beat the pipeline on recall',
    'a bare single prompt consistently beat the pipeline on recall')
rep('evidence/grader-pilots-found-grader-wrong.md',
    'two fixtures labelled safe that were exploitable and three rubric defects',
    'three fixtures labelled safe that were exploitable and two rubric defects')
rep('evidence/workflow-tool-description-5k-tokens.md',
    'a full agent tool description ran about 1,400 tokens and',
    'a full agent tool description ran about 1,400 tokens whatever agents were defined, and')
rep('evidence/workflow-tool-description-5k-tokens.md',
    'approximate sizes, the 1,400 with default agents; no method',
    'approximate sizes; no method')

# ---- use
rep('concepts/ablation-ladder.md',
    'recall and precision reported apart, never F1; oracle arms excluded (unmeasured)',
    'recall and precision reported apart, never F1; oracle arms excluded (the case to avoid, unmeasured)')
logmod(21240, why='fixed comparison arms run on every orchestration change, with the knowledge and structure arms held constant, are the case that idea warns against')
rep('concepts/share-full-traces-between-agents.md',
    'skips tool results as too verbose (the case to avoid, unmeasured)',
    'skips tool results as too verbose (unmeasured)')
logmod(21172, why='an inherited parent conversation passed to a child is an unmeasured instance of sharing earlier turns between agents')
rep('concepts/flaky-results-mislead-agents.md',
    '- sources/repos/trailofbits__necessist.md: the triage skill lists',
    '- bound: sources/repos/trailofbits__necessist.md: the triage skill lists')
rep('concepts/flaky-results-mislead-agents.md',
    '- 2026-11-18 b160: Implementations line from the trailofbits necessist repo study; statement unchanged',
    '- 2026-11-18 b160: bound line from the trailofbits necessist repo study; statement unchanged')
logmod(21219, why='a triage skill that rules out nondeterminism first and distrusts a single rerun is a stated condition under which a flaky result does not mislead, an unmeasured bound')
# U2: duplicate evidence instead of Sources line on existing (existing was checked)
rep('evidence/context-string-with-each-hit.md',
    '- sources/repos/tobi__qmd.md: src/store.ts: all matching global and path-prefix contexts are returned, shortest prefix first (unmeasured)\n', '')
rep('evidence/context-string-with-each-hit.md',
    '- 2026-11-18 b160: Sources line from the qmd repo study; statement unchanged\n', '')
open('evidence/contexts-ordered-general-to-specific.md', 'w', encoding='utf-8').write('''---
name: Return every matching context with a hit, most general first
kind: technique
attached_to:
  - {to: reading-is-a-stage, as: technique}
---
Store descriptions for the global scope and for path prefixes, and return all that match a search result with it, sorted by prefix length so the most general context comes first.

## Sources
- sources/repos/tobi__qmd.md: src/store.ts: all matching global and path-prefix contexts are returned, shortest prefix first (unmeasured)

## History
- 2026-11-18 b160: created from the qmd repo study
''')
logmod(21182, concept='contexts-ordered-general-to-specific',
       why='new technique: all matching contexts returned with each hit, ordered general to specific; context-string-with-each-hit attaches one collection and folder string, not a set ordered by prefix')

# ---- kind
rep('evidence/location-fanout-matched-class-partition.md', 'kind: finding', 'kind: technique')
rep('evidence/location-fanout-matched-class-partition.md', '{to: ablation-ladder, as: evidence+}', '{to: ablation-ladder, as: technique}')
logmod(21232, why='new technique: fan generic review agents out over contiguous line ranges instead of one agent per bug class, an equal-count ladder rung separating structure from compute')
rep('evidence/self-test-assertion-floor.md', 'kind: technique', 'kind: finding')
rep('evidence/self-test-assertion-floor.md', '{to: guard-fails-closed, as: technique}', '{to: guard-fails-closed, as: evidence+}')
rep('evidence/self-test-assertion-floor.md',
    "Give a validator's self-test known-bad fixtures and a floor set to the exact number of assertions they run, 113 here,",
    "A validator's self-test runs known-bad fixtures against a floor set to the exact number of assertions they run, 113,")
logmod(21249, why='new finding: a self-test held to an exact assertion-count floor of 113, support for the guard failing closed; the generator floor counts output entries, not assertions run')
rep('evidence/redirect-github-fetch-to-cli.md', 'kind: technique', 'kind: finding')
rep('evidence/redirect-github-fetch-to-cli.md', '{to: enforce-advice-at-action-points, as: technique}', '{to: enforce-advice-at-action-points, as: evidence+}')
rep('evidence/redirect-github-fetch-to-cli.md',
    'A pre-tool hook catches web fetches of GitHub URLs, including batched URLs, and redirects the agent',
    'A pre-tool hook caught web fetches of GitHub URLs, including batched URLs, and redirected the agent')
rep('evidence/redirect-github-fetch-to-cli.md', 'it reads only URL fields, so a prompt merely mentioning GitHub is not denied.',
    'it read only URL fields, so a prompt merely mentioning GitHub was not denied.')
logmod(21250, why='new finding: a pre-tool hook redirected web fetches to the hosting CLI without denying prompts that only mention GitHub, support for checks at the action point')

# ---- wording
def restate(path, before, after, hist_old, hist_new):
    rep(path, before + '\n', after + '\n')
    rep(path, hist_old, hist_new)
W = [
 (21198, 'concepts/required-set-from-pinned-source.md',
  "Applied to what a gate requires: take the required set from a pinned source, such as the workflow file, not the evidence present. Built from what ran, a missing job drops its requirement; this needs each run's source revision recorded.",
  "Applied to what a gate requires: read the project's CI configuration first and take the required set from it, not from the evidence present. Built from what ran, a missing job drops its requirement.",
  '- 2026-11-18 b160: Implementations line from the trailofbits claude-code-config repo study; statement unchanged',
  '- 2026-11-18 b160: Implementations line from the trailofbits claude-code-config repo study; statement reworded to name the CI configuration as the source',
  'reading CI configuration to learn which checks to run takes the required set from the workflow file; statement reworded minimally to name that source'),
 (21183, 'concepts/agent-search-over-memory-backend.md',
  "Applied to retrieve: how the agent runs it (writing its own queries, searching until it can answer) can matter more than the store behind it: graph, vector or files. Compare designs with plain search by the same agent.",
  "Applied to retrieve: how the agent runs it (writing its own queries, searching until it can answer) matters more than the store behind it: graph, vector or files. Let the calling agent write sub-queries, not a built-in expander.",
  '- 2026-11-18 b160: Implementations line from the qmd repo study; statement unchanged',
  '- 2026-11-18 b160: Implementations line from the qmd repo study; statement reworded to say who writes the queries',
  'the skill hands sub-query writing to the calling agent over a built-in expander, an instance of how the agent runs retrieval mattering; statement reworded minimally to say who writes the queries'),
 (21199, 'concepts/grade-by-world-evidence.md',
  "Applied to grading: the agent's words are the maker's report, so judge by resulting state first, by the commands it ran second (a call does not prove its effect), and by its words only as a last resort.",
  "Applied to grading: the agent's words are the maker's report, so audit each claim it makes against a tool result from the session, and accept only the claims a tool result backs.",
  '- 2026-11-18 b160: Implementations line from the trailofbits claude-code-config repo study; statement unchanged',
  '- 2026-11-18 b160: Implementations line from the trailofbits claude-code-config repo study; statement reworded to the audit-each-claim form',
  'auditing each progress claim against a tool result is an instance of judging by evidence, not words; statement reworded minimally to that audit form'),
]
for n, p, b, a, ho, hn, why in W:
    assert word_count(a) <= 40, a
    restate(p, b, a, ho, hn)
    logmod(n, why=why, statement_before=b, statement_after=a)

# ---- layer
rep('evidence/worktree-agent-told-to-stay-in-copy.md',
    'an agent with shell access can still cd out (unmeasured)',
    "an agent with shell access can still cd out; nana-pi's worktree subagents carry no such directive (unmeasured)")
rep('concepts/single-writer-agents.md',
    'but keeps go.mod and go.sum edits in one coordinating agent (unmeasured)',
    "but keeps go.mod and go.sum edits in one coordinating agent, the split Jake's ingest resolver uses (unmeasured)")
rep('evidence/coverage-owed-from-parse.md',
    'the tool scope, not a prompt, is the control',
    'the tool scope, not a prompt, is the control, which our knowledge-wiki verifier lacks')

# ---- retrieval
def split_out(n, old_slug, old_src_line, old_hist, new_slug, new_text, new_cc, why):
    rep(f'evidence/{old_slug}.md', old_src_line + '\n', '')
    rep(f'evidence/{old_slug}.md', old_hist + '\n', '')
    open(f'evidence/{new_slug}.md', 'w', encoding='utf-8').write(new_text)
    logmod(n, concept=new_slug, candidates_checked=new_cc, why=why)
split_out(21217, 'finding-versus-lead-bar',
 '- sources/repos/trailofbits__necessist.md: the repo study of the same skill; when uncertain, classify as a lead and state the missing evidence (unmeasured)',
 '- 2026-11-18 b160: Sources line from the trailofbits necessist repo study; statement unchanged',
 'tool-result-is-lead-until-proven',
'''---
name: Treat each tool result as a lead until named elements are shown
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Report a tool result as a finding only when every required element is established; if any is missing, classify it as a lead and state what evidence is missing, and when uncertain, a lead.

## Sources
- sources/repos/trailofbits__necessist.md: the triage skill's classification rules; when uncertain, classify as a lead and state the missing evidence (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits necessist repo study
''', ['flag-only-fixable-introduced-bugs', 'grader-surfaces-uncertainty'],
 'new technique: results default to leads unless every required element is established; the fixable-introduced technique filters by fixability, a different statement')
split_out(21259, 'capped-stop-hook-then-human',
 '- sources/repos/tranhuuhuy297__narc.md: internal/hook/hook.go and config.go: max_blocks defaults to 3, then the human is warned and those findings stop for the session',
 '- 2026-11-18 b160: Sources line from the narc repo study; statement unchanged',
 'stop-hook-releases-after-max-blocks',
'''---
name: Release the agent after a set number of stop blocks and warn the human
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A stop hook sends the agent back while new findings remain, but after a set number of consecutive blocks, 3 by default, it lets the agent stop, warns the human and drops those findings for the session.

## Sources
- sources/repos/tranhuuhuy297__narc.md: internal/hook/hook.go and config.go: max_blocks defaults to 3, then the human is warned and those findings stop for the session

## History
- 2026-11-18 b160: created from the narc repo study
''', ['cap-consecutive-blocks', 'stop-hook-gate-with-release', 'enforce-advice-at-action-points'],
 'new technique: a stop hook that releases after max_blocks and warns the human; cap-consecutive-blocks caps blocks without the human hand-off, and the release gate has no count')
split_out(21190, 'path-scoped-rule-files',
 '- sources/repos/trailofbits__claude-code-config.md: rules/python.md loads by paths globs beside an always-loaded file kept to about 100 lines (unmeasured)',
 '- 2026-11-18 b160: Sources line from the trailofbits claude-code-config repo study; statement unchanged',
 'short-loaded-file-plus-glob-rules',
'''---
name: Keep a short always-loaded file and load language rules by path glob
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Keep the always-loaded instruction file to about 100 lines of what must hold before any file is read, and put language conventions in rule files with path globs that load when a matching file is touched.

## Sources
- sources/repos/trailofbits__claude-code-config.md: rules/python.md loads by paths globs beside an always-loaded file kept to about 100 lines (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits claude-code-config repo study
''', ['small-always-loaded-layer', 'count-loaded-directives'],
 'new technique: a 100-line always-loaded file paired with glob-loaded rule files; small-always-loaded-layer states the layering, not the glob mechanism')

open('log.jsonl', 'w', encoding='utf-8').write('\n'.join(lines))
print('ok')
