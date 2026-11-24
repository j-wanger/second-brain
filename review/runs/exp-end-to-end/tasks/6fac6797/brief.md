This is a bounded CI waiter used before landing a lane branch. It polls the GitHub Actions runs for a pull-request tip, classifies each finished run, and automatically re-runs the failed jobs (at most twice per workflow) only when the run is judged to have failed for runner-capacity reasons rather than because of the code; any other failure is reported red with the failing test files.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/lib/ci-wait.mjs` lines 100-193

```js
/** Success follows the run conclusion; recovery needs complete attempt-matched evidence. */
export function classifyRun(run,jobs,{workflowText='',complete=true}={}) {
 if(run.status!==CI_DONE_STATUS) return 'pending';
 if(run.conclusion===CI_PASS_CONCLUSION) return 'passed';
 if(!complete || !Array.isArray(jobs) || jobs.length===0) return 'failed';
 const advisory=run.path===CI_ADVISORY_WORKFLOW && CI_ADVISORY_RULE.test(workflowText);
 let cancelled=false;
 for(const job of jobs) {
  if(!job || job.status!==CI_DONE_STATUS || job.run_attempt!==run.run_attempt) return 'failed';
  if(job.conclusion==='cancelled') {cancelled=true;continue;}
  if([CI_PASS_CONCLUSION,'skipped','neutral'].includes(job.conclusion)) continue;
  if(job.conclusion==='failure' && advisory && job.name===CI_ADVISORY_JOB && run.conclusion==='cancelled') continue;
  return 'failed';
 }
 return cancelled ? 'capacity-cancelled' : 'failed';
}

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
 const pause=async ms=>{const delay=Math.min(ms,b.remaining());if(delay<1) throw b.timeout();await sleep(delay);if(b.remaining()<1) throw b.timeout();};
 try {
  // Share the same budget but await readiness pauses rather than blocking the command's event loop.
  for(let i=0;;i++) {
   const ready=await b.retry(()=>ciReadiness({...options,reads:1,budget:b}));
   if(ready.ok) break;
   if(!ready.unknown || i+1>=CI_READY_READS) return finish(1,ready.message);
   await pause(CI_READY_DELAY_MS);
  }
  for(;;) {
   const api=endpoint(CI_RUNS_PATH,repository);
   const raw=await b.retry(()=>b.call(['api','--hostname',CI_HOST,`${api}?head_sha=${tip}&per_page=${CI_RUNS_PAGE_SIZE}`]));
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
    const jobs=await b.retry(()=>ciRunJobs(run,{...options,budget:b}));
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
    const ready=await b.retry(()=>ciReadiness({...options,reads:1,budget:b}));
    const head=ready.pr?.headRefOid ?? ready.head;
    if(head && head!==tip) return finish(1,`ci: superseded at ${tip}: branch now at ${head}`);
    if(!ready.ok && !ready.unknown) return finish(1,ready.message);
    try {b.call(['run','rerun',String(run.id),'--failed','--repo',`${CI_HOST}/${repoName(repository)}`]);}
    catch(error) {if(!ghNetworkFailure(error.ghFailure)) return finish(1,`rerun ${run.id} failed: ${error.message}`);}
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
