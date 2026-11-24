This code waits for GitHub Actions CI on an immutable commit and reports the verdict that decides whether a lane may land. `waitForCi` polls the runs for a pull-request tip under one deadline, diagnoses failed jobs and reruns capacity-cancelled attempts; `mainCi` reports the newest main push run, reading its jobs and suite-record artifacts, and can post one issue when main is red. All GitHub reads go through the `gh` CLI via an injected runner.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/lib/ci-wait.mjs` lines 20-39

```js
const sleepSync = ms => Atomics.wait(new Int32Array(new SharedArrayBuffer(4)),0,0,ms);
const sleepAsync = ms => new Promise(resolve=>setTimeout(resolve,ms));
const repoName = r => `${r.owner}/${r.repo}`;
const endpoint = (pattern,r) => pattern.replace('<owner>',r.owner).replace('<repo>',r.repo);
const targetedEnv = env => ({...ghEnvironment(env),GH_HOST:CI_HOST});
const expired = () => new Error('CI did not finish before the wait deadline');

/** One clock/deadline covers all reads, writes and sleeps, including readiness. */
function budget({now=()=>performance.now(),deadline,runGh=ghDefault(),cwd=process.cwd(),env=process.env}={}) {
 const end=deadline??now()+CI_WAIT_TIMEOUT_MS;
 const remaining=()=>Math.floor(end-now());
 const call=args=>{
  const left=remaining();if(left<1) throw expired();
  const result=ghResult(runGh,cwd,args,{env:targetedEnv(env),timeoutMs:Math.min(CI_READ_TIMEOUT_MS,left)});
  if(remaining()<1) throw expired();
  if(!result.ok) throw new Error(result.reason);
  return result.stdout;
 };
 return {call,remaining,deadline:end};
}
```

`packages/nana-pack/lib/ci-wait.mjs` lines 99-175

```js
/** Return every job from the exact attempt, failing closed on a partial or changing collection. */
export function ciRunJobs(run,options={}) {
 const b=options.budget??budget(options),jobs=[];let total;
 for(let page=1;;page++) {
  const api=options.latest
   ? `repos/${repoName(options.repository)}/actions/runs/${run.id}/jobs`
   : endpoint(CI_JOBS_PATH,options.repository).replace('<run>',run.id).replace('<attempt>',run.run_attempt);
  const body=JSON.parse(b.call(['api','--hostname',CI_HOST,`${api}?${options.latest?'filter=latest&':''}per_page=${CI_RUNS_PAGE_SIZE}&page=${page}`]));
  if(!Number.isSafeInteger(body?.total_count)||body.total_count<0||!Array.isArray(body.jobs)||(total!==undefined&&total!==body.total_count)) throw new Error('CI jobs are incomplete');
  total=body.total_count;jobs.push(...body.jobs);
  if(jobs.length>total || (jobs.length<total && !body.jobs.length)) throw new Error('CI jobs are incomplete');
  if(jobs.length===total) return jobs;
 }
}

/** Wait outside nana-land; never retry an observed attempt twice or mask a genuine red. */
export async function waitForCi(options={}) {
 const {repository,tip,sleep=sleepAsync,writeLine=()=>{}}=options;
 const b=budget(options), notes=[], states=new Map();let last=[];
 const finish=(code,text)=>({code,text:[...notes,text].filter(Boolean).join('\n')+'\n'});
 const pause=async ms=>{const delay=Math.min(ms,b.remaining());if(delay<1) throw expired();await sleep(delay);if(b.remaining()<1) throw expired();};
 try {
  // Share the same budget but await readiness pauses rather than blocking the command's event loop.
  for(let i=0;;i++) {
   const ready=ciReadiness({...options,reads:1,budget:b});
   if(ready.ok) break;
   if(!ready.unknown || i+1>=CI_READY_READS) return finish(1,ready.message);
   await pause(CI_READY_DELAY_MS);
  }
  for(;;) {
   const api=endpoint(CI_RUNS_PATH,repository);
   const raw=b.call(['api','--hostname',CI_HOST,`${api}?head_sha=${tip}&per_page=${CI_RUNS_PAGE_SIZE}`]);
   const verdict=judgeRuns(raw,tip,repository);
   if(!verdict.runs) return finish(1,verdict.message);
   last=verdict.runs;
   // An accepted rerun must be observed at a greater attempt before even a success can decide.
   const awaiting=last.some(run=>{const s=states.get(String(run.workflow_id));return s?.waiting && String(run.id)===s.id && run.run_attempt<=s.attempt;});
   if(verdict.ok && !awaiting) return finish(0,verdict.lines.join('\n'));
   for(const run of last) {
    const key=String(run.workflow_id);const state=states.get(key)??{count:0,requested:new Set()};states.set(key,state);
    const identity=`${run.id}/${run.run_attempt}`;
    if(state.requested.has(identity)) continue;
    if(state.waiting && String(run.id)===state.id && run.run_attempt<=state.attempt) continue;
    state.waiting=false;
    if(run.status!==CI_DONE_STATUS||run.conclusion===CI_PASS_CONCLUSION) continue;
    const jobs=ciRunJobs(run,{...options,budget:b});
    const kind=classifyRun(run,jobs,{workflowText:options.workflowText});
    if(kind!=='capacity-cancelled') {
     const lines=[];
     for(const job of jobs.filter(j=>j.status===CI_DONE_STATUS && ![CI_PASS_CONCLUSION,'skipped','neutral'].includes(j.conclusion))) {
      try {
       const files=failedJobFiles(run,job,{repository:repoName(repository),call:b.call});
       lines.push(`ci: ${job.name}: ${files.length?files.join(', '):job.conclusion}`);
      } catch(error) {lines.push(`ci: ${job.name}: ${job.conclusion}; log unavailable: ${error.message}`);}
     }
     return finish(1,[verdict.message,...lines].join('\n'));
    }
    if(state.count>=CI_CANCEL_RERUNS) return finish(1,`${verdict.message}; capacity-cancelled after ${state.count+1} attempts`);
    // Re-read the remote PR immediately before any write: an old waiter must not cancel its successor.
    const ready=ciReadiness({...options,reads:1,budget:b});
    const head=ready.pr?.headRefOid ?? ready.head;
    if(head && head!==tip) return finish(1,`ci: superseded at ${tip}: branch now at ${head}`);
    if(!ready.ok && !ready.unknown) return finish(1,ready.message);
    try {b.call(['run','rerun',String(run.id),'--failed','--repo',`${CI_HOST}/${repoName(repository)}`]);}
    catch(error) {return finish(1,`rerun ${run.id} failed: ${error.message}`);}
    state.requested.add(identity);
    state.count++;state.id=String(run.id);state.attempt=run.run_attempt;state.waiting=true;
    const note=`ci: rerun ${run.id} after capacity-cancelled attempt ${run.run_attempt} (${state.count}/${CI_CANCEL_RERUNS})`;
    notes.push(note);writeLine(note);
   }
   await pause(CI_POLL_INTERVAL_MS);
  }
 } catch(error) {
  const unfinished=last.length?last.map(r=>`${r.name} run ${r.id} attempt ${r.run_attempt} (${r.status})`).join('; '):`no run for ${tip}`;
  return finish(1,`${error.message}${error.message.includes('CI did not finish')?`: ${unfinished}`:''}`);
 }
}
```

`packages/nana-pack/lib/main-ci.mjs` lines 61-137

```js
export function mainCi({ cwd = process.cwd(), post = false, env = process.env, runGh = ghDefault({ timeoutMs: CI_READ_TIMEOUT_MS }), runGit, scanText = defaultScan, tempRoot, expectedSha, atSha = false, advisoryLinux = false, writeLine = console.log } = {}) {
	const line = (text) => writeLine(`Main CI: ${text}`);
	if (post && LAUNCHER_ROLES.includes(env.NANA_ROLE)) { line("posting refused under launcher role"); return { code: 1 }; }
	try {
		const repoResult = ghResult(runGh, cwd, ["repo", "view", "--json", "nameWithOwner"], { env });
		if (!repoResult.ok) throw new Error(repoResult.reason);
		const repository = JSON.parse(repoResult.stdout).nameWithOwner;
		if (typeof repository !== "string" || !/^[\w.-]+\/[\w.-]+$/.test(repository)) throw new Error("unreadable repository");
		const branch = MAIN_REF.replace("refs/heads/", "");
		const endpoint = `repos/${repository}/actions/workflows/${CI_WORKFLOW_RUN_PATH.split("/").at(-1)}/runs?branch=${branch}&event=push&per_page=${GH_PAGE_SIZE}${atSha ? `&head_sha=${expectedSha}` : ''}`;
		const result = ghResult(runGh, cwd, ["api", "--hostname", CI_HOST, endpoint], { env });
		if (!result.ok) throw new Error(result.reason);
		const runs = JSON.parse(result.stdout).workflow_runs;
		if (!Array.isArray(runs)) throw new Error("unreadable workflow runs");
		const pushes = runs.filter((run) => run.event === "push" && run.head_branch === branch && run.path === CI_WORKFLOW_RUN_PATH).sort((a, b) => Number(b.id) - Number(a.id) || Number(b.run_attempt) - Number(a.run_attempt));
		const run = atSha ? pushes.find(run => run.head_sha === expectedSha) : pushes[0];
		if (!run) { line("no main push run"); return { code: 1, red: true }; }
		if (expectedSha && run.head_sha !== expectedSha) { line(`no main push run for current main ${expectedSha.slice(0, TIP_DIGITS)}`); return { code: 1, red: true }; }
		if (run.status !== CI_DONE_STATUS) { line(`run ${run.id} unfinished (${run.status})`); return { code: 1, red: true, run }; }
		if (!/^[a-f0-9]{40,64}$/i.test(run.head_sha)) throw new Error(`run ${run.id}: unreadable SHA`);
		const records = readCiRecords([run.head_sha], { cwd, runGh: (root, args) => runGh(root, args, { env }), ...(runGit ? { runGit } : {}), ...(tempRoot ? { tempRoot } : {}), runId: run.id, writeLine: () => {} });
		let toolkit = Boolean(expectedSha);
		try { toolkit ||= toolkitCi(readFileSync(path.join(cwd, "package.json"), "utf8")); } catch { /* Adopted projects need no toolkit manifest. */ }
		const failures = toolkit ? requiredCiJobs((records.jobs ?? []).map(({ job }) => job), { main: true }).problems : [];
		// Land and main use the same per-shard latest-execution and completeness decision.
		const selected = ciSuiteLegs(records);
		if (!selected.ok) failures.push(selected.reason);
		for (const { leg, record } of selected.records) {
			const files = finalFiles(record).filter((file) => file.label === "FAIL").map((file) => file.path);
			if (files.length) for (const file of files) failures.push(`${leg}: ${file}`);
			else if (record.exitCode !== 0 || record.unnamedFailures?.length) failures.push(`${leg}: suite`);
		}
		for (const leg of records.missingLegs ?? []) failures.push(`${leg}: suite`);
		for (const problem of records.problems ?? []) { line(problem); }
		for (const { job } of records.jobs ?? []) {
			if (job.status === CI_DONE_STATUS && ![CI_PASS_CONCLUSION, "skipped", "neutral"].includes(job.conclusion)) {
				failures.push(job.name);
				try {
					const files = failedJobFiles(run, job, { repository, call: args => {
						const result = ghResult(runGh, cwd, args, { env });
						if (!result.ok) throw new Error(result.reason);
						return result.stdout;
					} });
					for (const file of files) failures.push(`${job.name}: ${file}`);
				} catch (error) { line(`${job.name}: log unavailable: ${error.message}`); }
			}
		}
		if (run.conclusion !== CI_PASS_CONCLUSION && !failures.length) failures.push("ci");
		const blocking = (text) => !advisoryLinux || !(text.startsWith("ubuntu-latest:") || text === CI_ADVISORY_JOB || text.startsWith(`${CI_ADVISORY_JOB}:`) || /^run \S+ ubuntu-latest:/.test(text));
		const evidenceReadable = records.code === 0 && !records.problems?.length && !records.missingLegs?.length;
		const red = run.conclusion !== CI_PASS_CONCLUSION || failures.some(blocking) || Boolean(records.problems?.some(blocking)) || records.code !== 0;
		line(`run ${run.id} ${run.head_sha.slice(0, TIP_DIGITS)} ${red ? "red" : "green"}`);
		for (const failure of failures) line(failure);
		if (run.conclusion === "cancelled") { line("cancelled main run; nothing to post"); return { code: 1, red: true, run, evidenceReadable }; }
		if (!red) return { code: 0, red, run, evidenceReadable };
		line(`post: ${mainCiCommand(cwd)} --post`);
		// Missing inputs are not permission to claim a known failure in a public issue.
		if (!failures.length) return { code: 1, red, run, evidenceReadable };
		const title = `main CI: ${failures[0].replace(/^[^:]+: /, "")}`;
		const body = `${WATCH_SEAT_MARKER}\nRun: ${run.id}\nSHA: ${run.head_sha.slice(0, TIP_DIGITS)}\n${[...new Set(failures)].join("\n")}`;
		if (!post) return { code: 0, red, run, title, body, evidenceReadable };
		const scanned = scanText(`${title}\n${body}`);
		if (scanned?.error || scanned?.status !== 0) throw new Error("identity scan refused the issue");
		const account = ghResult(runGh, cwd, ["api", "--hostname", CI_HOST, "user"], { env });
		if (!account.ok) throw new Error(account.reason);
		if (JSON.parse(account.stdout).login?.toLowerCase() !== repository.split("/")[0].toLowerCase()) throw new Error("posting requires the repository owner's local gh account");
		const listed = ghResult(runGh, cwd, ["issue", "list", "--repo", `${CI_HOST}/${repository}`, "--state", "open", "--search", `${title} in:title`, "--limit", String(GH_PAGE_SIZE), "--json", "title"], { env });
		if (!listed.ok) throw new Error(listed.reason);
		const issues = JSON.parse(listed.stdout);
		if (!Array.isArray(issues)) throw new Error("unreadable open issues");
		if (issues.some((issue) => issue.title === title)) { line("same-title open issue; skipped"); return { code: 0, red, title, body }; }
		const created = ghResult(runGh, cwd, ["issue", "create", "--repo", `${CI_HOST}/${repository}`, "--title", title, "--body", body, "--label", "next"], { env });
		if (!created.ok) throw new Error(created.reason);
		line("posted one next issue");
		return { code: 0, red, title, body };
	} catch (error) { line(error.message); return { code: 1 }; }
}
```
