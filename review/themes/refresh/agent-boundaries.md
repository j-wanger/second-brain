# Changes since the reading was written (c803032d), theme agent-boundaries

## New ideas in this theme
- [[isolation-layer-matches-threat]] Pick the isolation layer by what the code might do: a container holds only with its escape surfaces closed, so code an attacker may steer gets its own kernel, such as a microVM or user-space kernel, at some compatibility cost.
- [[permission-rules-match-the-harm]] Write permission rules over what decides the harm, such as the resolved path, the endpoint and method, or where an argument came from, not over a tool name or command prefix alone.

## Cited ideas no longer live

## Cited ideas whose attached evidence changed (+ added, - removed; findings and techniques)
- [[agent-writable-state-is-attack-surface]]: 1 added, 2 removed: +summaries-add-unsupported-permissions (mixed); -summaries-add-unsupported-permissions (evidence+); -summaries-add-unsupported-permissions (evidence-)
- [[guard-fails-closed]]: 3 added, 3 removed: +listed-paths-must-exist (technique); +missing-hook-script-denies-everything (mixed); +test-asserts-its-own-precondition (technique); -missing-hook-script-denies-everything (evidence+); -missing-hook-script-denies-everything (evidence-); -status-scripts-wrong-unseen (evidence+)
- [[judgment-only-narrows-the-guard]]: 1 added, 2 removed: +model-clear-of-regex-deny-tradeoff (mixed); -model-clear-of-regex-deny-tradeoff (evidence+); -model-clear-of-regex-deny-tradeoff (evidence-)
- [[lethal-trifecta]]: 3 added, 0 removed: +allowlist-dns-resolver (technique); +dns-channel-open-under-proxy-block (evidence-); +seccomp-closes-side-channels (technique)
- [[restraint-needs-a-missing-permission]]: 4 added, 8 removed: +admin-folder-prohibition-zeroed-most (mixed); +do-less-rules-erode-under-pressure (mixed); +selectivity-prompt-failed (mixed); +text-rule-yields-to-authority-claim (mixed); -admin-folder-prohibition-zeroed-most (evidence+); -admin-folder-prohibition-zeroed-most (evidence-); -do-less-rules-erode-under-pressure (evidence+); -do-less-rules-erode-under-pressure (evidence-); -selectivity-prompt-failed (evidence+); -selectivity-prompt-failed (evidence-); -text-rule-yields-to-authority-claim (evidence+); -text-rule-yields-to-authority-claim (evidence-)
- [[scope-permission-wording]]: 1 added, 2 removed: +invented-rules-predate-summary (mixed); -invented-rules-predate-summary (evidence+); -invented-rules-predate-summary (evidence-)
- [[untrusted-input-cannot-choose-actions]]: 3 added, 2 removed: +camel-attacks-cut-by-architecture (mixed); +injection-moved-proposals-guard-held (mixed); +path-gate-let-test-deletion-through (evidence-); -camel-attacks-cut-by-architecture (evidence+); -injection-moved-proposals-guard-held (evidence+)

## Ideas of this theme not cited (signed ones must be cited)
- [[isolation-layer-matches-threat]]
- [[permission-rules-match-the-harm]]
