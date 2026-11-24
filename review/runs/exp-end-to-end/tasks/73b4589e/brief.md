This function waits for every GitHub Actions push workflow on the main branch at one commit, re-runs failed jobs once at that same commit, records files that failed and then passed on retry as flakes, and finally prints the ordinary main CI report. The waiter can be stopped and started again at any point (a restart sees the run at whatever attempt GitHub is on). `ciRunJobs(run, {latest:true})` returns the latest attempt of each job in the run; without `latest` it returns the jobs of attempt `run.run_attempt`.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/lib/ci-wait.mjs` lines 177-272

```js
/** Wait every main push workflow at one immutable commit, then emit the ordinary main report. */
export async function waitForMainCi(options={}) {
 const {cwd=process.cwd(),sleep=sleepAsync,writeLine=()=>{}}=options;
 const b=budget(options), lines=[], states=new Map();let last=[];
 const line=text=>{lines.push(text);writeLine(text);};
 const logFiles=(run,job,repository)=>{
  try {return failedJobFiles(run,job,{repository:repoName(repository),call:b.call});}
  catch(error) {line(`Main CI: ${job.name}: log unavailable: ${error.message}`);return [];}
 };
 const finish=code=>({code,text:lines.join('\n')+'\n'});
 try {
  const runGit=(root,args)=>{
   const left=b.remaining();if(left<1) throw expired();
   const settings={timeoutMs:Math.min(CI_READ_TIMEOUT_MS,left)};
   const result=options.runGit?options.runGit(root,args,settings):spawnSync('git',args,{cwd:root,encoding:'utf8',timeout:settings.timeoutMs,maxBuffer:CHILD_OUTPUT_MAX_BYTES});
   if(b.remaining()<1) throw expired();
   return result;
  };
  let sha=options.sha;
  if(!sha) {
   const r=runGit(cwd,['rev-parse','--verify',`${MAIN_REF}^{commit}`]);
   if(r.error||r.status!==0) throw new Error('local main does not resolve to a commit; set --sha');
   sha=String(r.stdout??'').trim();
  }
  const {repository}=ciTarget({cwd,branch:'main',tip:sha,runGit});
  // Pin the final report's repo lookup too; ambient GH_REPO must not redirect it.
  const runGh=(_root,args)=>({status:0,stdout:b.call(args[0]==='repo'&&args[1]==='view'?['repo','view',`${CI_HOST}/${repoName(repository)}`,...args.slice(2)]:args)});
  for(;;) {
   const body=JSON.parse(b.call(['api','--hostname',CI_HOST,`${endpoint(CI_RUNS_PATH,repository)}?head_sha=${sha}&event=push&branch=main&per_page=${CI_RUNS_PAGE_SIZE}`]));
   if(!Array.isArray(body.workflow_runs)||body.workflow_runs.length>=CI_RUNS_PAGE_SIZE) throw new Error('main workflow runs are unreadable or incomplete');
   const newest=new Map();
   for(const run of body.workflow_runs.filter(r=>r.head_sha===sha&&r.event==='push'&&r.head_branch==='main')) {
    if(!Number.isSafeInteger(run.id)||!Number.isSafeInteger(run.run_attempt)||!run.path) throw new Error('main run identity is unreadable');
    const key=run.workflow_id??run.path, prior=newest.get(key);
    if(!prior||run.id>prior.id||(run.id===prior.id&&run.run_attempt>prior.run_attempt)) newest.set(key,run);
   }
   last=[...newest.values()];
   let pending=!last.length, red=false;
   for(const run of last) {
    const key=String(run.id), state=states.get(key)??{count:0,failures:new Map()};states.set(key,state);
    if(state.waiting && run.run_attempt<=state.attempt) {pending=true;continue;}
    if(run.status!==CI_DONE_STATUS) {pending=true;continue;}
    state.waiting=false;
    const jobs=ciRunJobs(run,{...options,repository,budget:b,latest:true});
    if(run.run_attempt>1 && !state.failures.size && !state.recovered) {
     const first={...run,run_attempt:1};
     const prior=ciRunJobs(first,{...options,repository,budget:b});
     for(const job of prior.filter(job=>job.run_attempt===1&&job.status===CI_DONE_STATUS&&![CI_PASS_CONCLUSION,'skipped','neutral'].includes(job.conclusion))) {
      state.failures.set(job.name,logFiles(first,job,repository));
     }
     state.recovered=true;
    }
    for(const [name,files] of state.failures) {
     const job=jobs.find(job=>job.name===name);
     if(job?.status===CI_DONE_STATUS&&job.conclusion===CI_PASS_CONCLUSION) {
      recordMainFlakes(run,new Map([[name,files]]),{cwd,runGit,writeLine:line});
      state.recovered=true;
      line(`Main CI: ${name}: green after rerun`);
      state.failures.delete(name);
     }
    }
    const failed=jobs.filter(job=>job.status===CI_DONE_STATUS&&![CI_PASS_CONCLUSION,'skipped','neutral'].includes(job.conclusion));
    if(jobs.some(job=>job.status!==CI_DONE_STATUS)) {pending=true;continue;}
    if(failed.length && run.run_attempt<=MAIN_CI_RED_RERUNS) {
     for(const job of failed) {
      const files=logFiles(run,job,repository);
      state.failures.set(job.name,files);
      line(`Main CI: ${job.name}: red${files.length?': '+files.join(', '):''}`);
     }
     b.call(['run','rerun',String(run.id),'--failed','--repo',`${CI_HOST}/${repoName(repository)}`]);
     state.count++;state.attempt=run.run_attempt;state.waiting=true;pending=true;
     line(`Main CI: rerun ${run.id} at ${sha} (${state.count}/${MAIN_CI_RED_RERUNS})`);
     continue;
    }
    if(failed.length||run.conclusion!==CI_PASS_CONCLUSION) red=true;
    if(!state.reported) {
     for(const job of failed) {
      const files=logFiles(run,job,repository);
      line(`Main CI: ${job.name}: red${files.length?': '+files.join(', '):''}`);
     }
     line(`Main CI: workflow ${run.name??run.path} run ${run.id} ${failed.length||run.conclusion!==CI_PASS_CONCLUSION?'red':run.run_attempt>1?'green after rerun':'green'}`);
     state.reported=true;
    }
   }
   if(!pending) {
    const report=mainCi({...options,cwd,runGit,runGh,expectedSha:sha,atSha:true,writeLine:line});
    return finish(red||report.code!==0||report.red?1:0);
   }
   const delay=Math.min(CI_POLL_INTERVAL_MS,b.remaining());if(delay<1) throw expired();
   await sleep(delay);if(b.remaining()<1) throw expired();
  }
 } catch(error) {
  line(`Main CI: ${error.message}${error.message.includes('CI did not finish')?': '+(last.map(r=>`${r.name??r.path} run ${r.id} attempt ${r.run_attempt} (${r.status})`).join('; ')||'no run'):''}`);
  return finish(1);
 }
}
```
