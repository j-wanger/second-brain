---
repo: jisuzzzz__haechi
url: https://github.com/jisuzzzz/haechi
commit: 723110c95babfa120ac272f854ec12ff02d0bf70
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/design.md, docs/evaluation-results.md, docs/verification-scope.md, docs/worker-validation.md, docs/core-validation.md, docs/document-validation.md, evals/failures.md, evals/pilot/decision.md, evals/pilot/baseline.md, evals/pilot/candidate.md, evals/harbor/README.md, skills/eval/SKILL.md, hooks/rules.md, hooks/rules.ts, hooks/claude/register.ts, principles/agent-defects.md, principles/evidence-levels.md, tools/eval-report.mjs, tools/verify-default.mjs, tools/delegate-task.mjs]
---
Haechi is a Claude Code / Codex plugin of task playbooks (bug, feature, refactor, review, perf), session-rule hooks, a delegation-packet builder and verification tools that make an agent report evidence before calling work done. It is unusual for publishing its own null and negative evaluation results of the plugin and its prompt changes.

## Items

### 1. finding: On 6 real repositories, first use: baseline solved 12/12, haechi 0/12 (it waited for setup confirmation); after setup both 12/12; added quality checks 145/146 vs 146/146; constructed tasks 8/8 vs 8/8 and 16/16 vs 16/16, so no advantage shown.
file: `docs/evaluation-results.md`
> | React·FastAPI 자체 과제 4개 | 8/8 성공 | 8/8 성공 | 두 조건의 우위 불충분 |
> | 확장 자체 과제 8개 | 16/16 성공 | 16/16 성공 | 더 복잡한 과제에서도 우위 불충분 |
> | 실제 저장소 6개, 첫 사용 | 12/12 해결 | 0/12 해결 | 해치가 초기 설정 확인을 기다려 코딩 효과를 분리하지 못함 |
> | 같은 실제 저장소, 설정 완료 | 12/12 해결 | 12/12 해결 | 해결률 우위 불충분 |
> | 설정 완료 패치의 고정 추가 품질 검사 | 145/146 | 146/146 | 기본 패치 하나의 빈 Blob 업로드 결함. 정확성 우위가 두 반복 모두 재현되지는 않음 |
file: `docs/evaluation-results.md`
> 이 결과는 당시 고정 패키지 SHA-256 `9b95c49b873a7f8a44aa9e7f329700ddf9212b61c6aeb7627fd7754410ecb8c5`에 관한 것이다. 현재 clean-core 버전의 효과를 새로 측정한 결과가 아니다. 실제 저장소 코딩은 같은 모델 `openai/gpt-6-astra`, reasoning effort `medium`, 600초 상한을 사용했다. 총 토큰 상한은 없었다. 해치의 시간·토큰 사용량이 더 컸다는 이전 관찰도 품질 점수와 별개다.
limits: one historical frozen package, not the current version; model openai/gpt-6-astra at reasoning effort medium, 600 s cap, no token cap; two repetitions per issue and the quality and report-accuracy differences (11/12 vs 12/12) did not reproduce in both; haechi used more time and tokens; authors refuse to publish a weighted score or general superiority; a new pre-frozen holdout is needed for larger claims.

### 2. finding: Replacing seven role agents with one generic worker: on six fresh CLI tasks all runs chose direct main execution, all 36 frozen criteria passed, tokens 303,830 vs 300,601, time 151.444 vs 158.631 s; no superiority claimed.
file: `docs/worker-validation.md`
> Six fresh CLI tasks compared the local draft immediately before graph integration with the candidate: implementation, review and audit once per side. All chose direct main execution, and the independent evaluator passed all 36 frozen criteria. Total workload tokens were 303,830 versus 300,601; episode time was 151.444 versus 158.631 seconds. The new graph publication path was not used, so these differences do not establish its performance effect. Cache was uncontrolled and each task had one trial. Native plugin lifecycle and Claude execution were not measured.
limits: one trial per task, cache uncontrolled, the new path was never exercised, Claude execution not measured; comparison with earlier forced-delegation runs "describes different execution strategies, not a controlled release speedup".

### 3. finding: A restored A/B/C answer-shaping prompt: 8 synthetic cases, 32 fresh Codex responses, both variants passed content criteria; two blind model judges preferred baseline/candidate/tie 5/4/7 and 5/3/8, so readability gain was inconclusive.
file: `docs/core-validation.md`
> The original A/B/C foundation was restored at the user's request, with a local editing check that keeps useful explanation and summaries. Eight synthetic cases produced 32 fresh Codex responses. Both variants passed the frozen content criteria; two blind model judges preferred baseline/candidate/tie in 5/4/7 and 5/3/8 pairs. The aggregate was **inconclusive**: better readability or reduced repetition was not established. Three additional installed Codex sessions read the exact candidate and retained the requested behavior. Human comprehension and Claude live behavior were not measured.
limits: synthetic cases; model judges only, no human comprehension measured; Claude live behavior not measured; evidence retained in an unpublished local branch.

### 4. finding: Adding an optional eval skill to the feature guidance (5,663 to 11,630 bytes) changed nothing: both bundles passed 2/2 on each of two constructed cases across eight fresh subagents, so the result was inconclusive and not adopted.
file: `evals/pilot/decision.md`
> | Retaining one unavailable-tool incident | 2/2 pass | 2/2 pass |
> | Keeping an ordinary parser fix scoped | 2/2 pass | 2/2 pass |
file: `evals/pilot/decision.md`
> - Baseline: saved feature guidance, 5,663 bytes. Candidate: the same guidance plus the new optional eval skill, 11,630 bytes. This tested adding instructions to a decision context, not the installed plugin's end-to-end execution.
file: `evals/pilot/decision.md`
> These are constructed scenarios and saved final responses, not full host transcripts or live failures. The exact inherited model identifier was unavailable. The requested 180-word response limit was advisory: s01/s05 used 184 words and s02 used 183, as recorded in the dispatch log. No claim about runtime, token cost, long-term memory or general behavioral improvement follows.
limits: constructed scenarios, prompt-only decisions, final responses not full transcripts; model identifier unavailable; no baseline failure reproduced, so the comparison could not show improvement.

### 5. finding: Two reader/decision studies of proposed document-template routing changes (4 cases with 16/16/4 writers/readers/judges; 5 cases with 20/20/5) both rejected the candidate; candidates lost qualifiers and stated unknown assignment as unassigned.
file: `docs/document-validation.md`
> | First reader/decision comparison | 4 | 16 / 16 / 4 | Rejected |
> | Revised comparison | 5 | 20 / 20 / 5 | Rejected |
file: `docs/document-validation.md`
> Each used two trials per variant and case. The cases retained the three full original request scopes and added neighboring retirement/cache cases. Candidate failures included lost contract qualifiers, decision conditions moved out of the main text, and unknown assignment stated as unassigned. Baseline documents also had errors. Audits found inconsistent answer aggregation and questions that did not expressly ask for all the answer-key details; historical results remain unchanged rather than being regraded into success.
limits: two trials per variant and case; model readers and judges, human participants 0; exact model identifier not exposed; file-access separation instructed and audited, not enforced; audits found inconsistent answer aggregation; baseline documents also had errors.

### 6. technique: Prompt-change adoption gate: a frozen, hashed plan needs at least 2 trials, a target and a regression case; "supported" only if a target fails on baseline and passes on candidate in every trial with no candidate failure; reused evidence files (same inode) count once.
file: `tools/eval-report.mjs`
> requireThat(Number.isSafeInteger(plan.trials) && plan.trials >= 2, 'plan needs at least two trials per side and case')
file: `tools/eval-report.mjs`
> for (const kind of ['target', 'regression']) requireThat(plan.cases.some((item) => item.kind === kind), `plan needs a ${kind} case`)
file: `tools/eval-report.mjs`
>   requireThat(results.planSha256 === planSha256, 'plan hash differs from the one recorded before execution')
file: `tools/eval-report.mjs`
>   const improvedCases = plan.cases.filter((item) => item.kind === 'target' &&
>     Array.from({ length: plan.trials }, (_, i) => i + 1).every((trial) =>
>       completed.get(key(item.id, trial, 'baseline'))?.outcome === 'fail' && completed.get(key(item.id, trial, 'candidate'))?.outcome === 'pass',
>     ),
>   ).map((item) => item.id)
>   const failures = [...completed.values()].filter((run) => run.variant === 'candidate' && run.outcome === 'fail')
>   const verdict = gaps.length ? 'inconclusive' : failures.length ? 'rejected' : improvedCases.length ? 'supported' : 'inconclusive'
file: `evals/failures.md`
> - Confirmed cause: deduplication used resolved path strings rather than filesystem device/inode identity.

### 7. idea: Keep observed agent failures as evaluation inputs, not as lessons injected into future sessions; a single failure should never silently become a permanent rule, and guidance changes only after a frozen baseline/candidate comparison supports them.
file: `skills/eval/SKILL.md`
> There is no scheduled self-rewrite and no learning of model weights. Later evaluation jobs may read relevant failure records and decision history. A single failure never silently becomes a permanent rule. Two repeatable trials are a conservative screening floor, not statistical proof; widen cases or repetitions when the intended claim needs it.
file: `evals/failures.md`
> These seed records distinguish reports and regression tests from actual host-agent replay. They are evaluation inputs, not rules injected into future sessions. Add only task-relevant observations; preserve raw evidence and alternate explanations before proposing a lesson.

### 8. technique: Session rules are injected in full on the first prompt and on the first prompt after compaction, a one-line reminder otherwise; because prompt-time context does not reach subagents, repo facts are appended to each subagent's spawn prompt.
file: `hooks/rules.ts`
> // Full block on the first prompt and on the first prompt after a compaction; a reminder otherwise
> export const nextInjection = (state: InjectionState): { mode: 'full' | 'reminder'; state: InjectionState } =>
>   !state.shown || state.compacted
>     ? { mode: 'full', state: { shown: true, compacted: false } }
>     : { mode: 'reminder', state }
file: `hooks/claude/register.ts`
>   // prompt.submit context does not reach subagents; their task message is the only way in
>   on('agent.spawn', async ($, e, next) => {
>     const loaded = await load($)
>     return next({ ...e, prompt: `${e.prompt}\n\n${spawnAppendix(loaded, $.plugin.root)}` })
>   })

### 9. technique: The verifier parses runner summaries instead of trusting exit codes: zero tests, skips or missing summaries make a check "unverified" (exit 2), and reported failures count as failed even when the wrapper exits 0.
file: `tools/verify-default.mjs`
>     if (values.failed) return 'failed'
>     if (!valid || (total !== undefined && values.passed + values.failed + values.skipped !== total)) return 'unverified'
>     return values.skipped || !values.passed ? 'unverified' : 'passed'
file: `tools/verify-default.mjs`
>   if (summaries.includes('failed')) return 'failed'
>   if (/no tests (?:found|collected)|collected 0 items/i.test(text)) return 'unverified'
>   return executed && summaries.every((status) => status === 'passed') ? 'passed' : 'unverified'
file: `evals/failures.md`
> - Source: the earlier verifier printed completion after successful commands, including commands that could collect no tests.

### 10. technique: Delegation packets: a playbook step's contract selects required skills and principle sections, whose full bodies are assembled with per-source SHA-256s; packets over 128 KiB are refused ("narrow the task instead of truncating"), and a stale playbook hash forces re-review.
file: `tools/delegate-task.mjs`
> const limit = 128 * 1024
file: `tools/delegate-task.mjs`
>   if (Buffer.byteLength(text) > limit) throw new Error('Packet exceeds 128 KiB; narrow the task instead of truncating instructions')
file: `tools/delegate-task.mjs`
>   if (brief.playbookSha256 && brief.playbookSha256 !== playbookSource.sha256) throw new Error('Playbook changed since input form; describe the step again and review the changed contract')
file: `docs/design.md`
> A packet hash proves consistency, not receipt, compliance or quality.

### 11. instance: Four completion states (passed, failed, unverified, needs decision); work lacking proof is reported as "implemented · unverified", and exit 0, test names or a worker's PASS do not count as evidence (unmeasured).
file: `hooks/rules.md`
> - Distinguish passed (expected behavior observed), failed (contrary result observed), unverified (missing, skipped, stale or insufficient evidence), and needs decision (expected behavior unresolved). Report partial results accurately; zero tests, all-skipped tests or an unavailable environment cannot pass a required behavior check. Skips outside the required behavior may be explained, but never count as its evidence.
file: `hooks/rules.md`
> - Stopping is not success. When access, information, authorization or an unresolved choice prevents progress, report the failed, unverified or undecided outcomes, the reason and what would unblock them. Report implemented work lacking proof as "implemented · unverified: X (why)". A replacement check must prove the required behavior; explaining a missing check does not waive it.

### 12. instance: Evidence-strength ladder for agent claims (1 stated to 5 reproduced in the running app); a defect needs level 3 (traced failing path) or higher, otherwise it is an open question (unmeasured).
file: `principles/evidence-levels.md`
> Say how strong each claim is: 1 stated, 2 pointed to file:line, 3 traced the failing path step by step, 4 ran a script or test, 5 reproduced in the running app. Push the facts that matter to 3 or higher.
file: `principles/evidence-levels.md`
> A defect needs level 3 or higher: a failing path traced to a wrong result, a sibling rule missing with both locations quoted, a contract mismatch with both sides quoted, or execution output. Below that it is an open question.
