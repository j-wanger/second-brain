A private owner-memory store keeps immutable record files plus immutable event files; events are `retract`, `confirm`, or `supersede` with a `target` record. `effectiveState` is the single reader that derives each record's trust and whether it is live, and which records it absorbed (`supersedes`). A curation command lets a model propose merges (keep one record, drop others) and retirements; on the owner's accept, `nana-curate` writes `supersede` or `retract` events. Proposals are accepted one batch at a time over days, and two synchronized clones may each add events.

Review the design: list at most three concrete defects, most important first, each with the mechanism (what goes wrong and when).

`packages/nana-pack/lib/profile-store.mjs`, lines 63-67

```js
export function writeProfileEvent(dir,id,action,{quote,target},{now=()=>new Date(),random=randomBytes}={}) {
 if(!quote?.trim()) throw Error(W.quote); if(quote.length>PROFILE_LIMITS.quote) throw Error(W.quoteCap);
 const stamp=profileStamp(now()); const event={id,action,quote,stamp,...(target?{target}:{})};
 exclusiveJson(dir,L.events,id,event,stamp,random); return event;
}
```

`packages/nana-pack/lib/profile-store.mjs`, lines 81-121

```js
/** Stored trust/invalidAt are write-time values; this is the single effective-state reader. */
export function effectiveState(recordFiles,events) {
 const groups=new Map();
 for(const file of recordFiles) {
  const record=file.record??file; const stamp=file.stamp??record.date;
  if(!groups.has(record.id)) groups.set(record.id,[]); groups.get(record.id).push({record,stamp});
 }
 const states=[...groups.values()].map(files=>{
  files.sort((a,b)=>a.stamp.localeCompare(b.stamp)); const first=files[0].record; const sessions=new Set(),seenSessions=new Set(),quotes=new Set();
  for(const {record} of files) {
   // Session keys may themselves contain colons; remove only the fixed prefix/runtime/day.
   const key=record.evidence.split(':').slice(2,-1).join(':'); const quote=normalizeProfileText(record.quote);
   if(!seenSessions.has(key)&&!quotes.has(quote)) sessions.add(key);
   seenSessions.add(key); quotes.add(quote);
  }
  const own=events.filter(e=>e.id===first.id); const high=own.some(e=>e.action==='confirm'&&normalizeProfileText(e.quote)&&!files.some(f=>f.stamp<=e.stamp&&normalizeProfileText(f.record.quote)===normalizeProfileText(e.quote)));
  const trust=high?W.trust[2]:sessions.size>=PROFILE_MEDIUM_SESSIONS?W.trust[1]:W.trust[0];
  return {...first,trust,live:!own.some(e=>e.action==='retract'),stamp:files.at(-1).stamp,repeats:files.length-1,supersedes:[]};
 });
 const byId=new Map(states.map(r=>[r.id,r]));
 const edges=events.filter(e=>e.action==='supersede'&&byId.has(e.id)&&byId.has(e.target));
 const incoming=new Map(states.map(r=>[r.id,edges.filter(e=>e.id===r.id)]));
 // DFS settles chains. On a cycle, the newest supersede's target wins; remaining nodes
 // are suppressed, not all removed. Unrelated retractions remain authoritative.
 const resolved=new Map(); const visiting=[];
 const live=id=>{
  if(resolved.has(id)) return resolved.get(id);
  if(!byId.get(id).live) {resolved.set(id,false);return false;}
  const cycleAt=visiting.indexOf(id);
  if(cycleAt>=0) {
   const cycle=visiting.slice(cycleAt); const newest=edges.filter(e=>cycle.includes(e.id)&&cycle.includes(e.target)).sort((a,b)=>b.stamp.localeCompare(a.stamp)||b.target.localeCompare(a.target))[0];
   for(const node of cycle) resolved.set(node,node===newest.target);
   return resolved.get(id);
  }
  visiting.push(id); const hidden=incoming.get(id).some(e=>live(e.target)); visiting.pop();
  if(!resolved.has(id)) resolved.set(id,!hidden); return resolved.get(id);
 };
 for(const r of states) r.live=live(r.id);
 for(const edge of edges) if(byId.get(edge.target).live) byId.get(edge.target).supersedes.push(edge.id);
 return states;
}
```

`packages/nana-pack/bin/nana-curate.mjs`, lines 78-98

```js
  const keys=locked(()=>{
   recoverProfile(dir,runGit,()=>{},{now});commitProfile(dir,runGit,'Keep private memory');
   const states=readMemoryStore(dir),data=readCuration(dir),unique=[...new Map(data.proposals.map(p=>[p.key,p])).values()];
   const selected=args.prefixes.map(prefix=>{const matches=unique.filter(p=>p.key.startsWith(prefix));if(matches.length!==1)throw Error(W.unknown);return matches[0];});
   // Validate every decision before the first exclusive-create or event write.
   for(const proposal of selected) {
    if(alreadyDecided(proposal,data.decisions))throw Error(W.decided);
    if(staleProposal(proposal,states))throw Error(W.stale);
   }
   const named=selected.flatMap(proposalIds);
   if(args.command==='accept'&&new Set(named).size!==named.length)throw Error(W.usage);
   if(args.command==='accept')for(const proposal of selected) {
    if(proposal.op==='merge')for(const id of proposal.drop)writeStateEvent(dir,states.find(r=>r.id===id),'supersede',{target:proposal.keep,quote:args.quote},{now});
    else {
     const target=states.find(r=>r.id===proposal.id);
     for(const id of new Set([target.id,...target.supersedes]))writeStateEvent(dir,states.find(r=>r.id===id),'retract',{quote:args.quote},{now});
    }
   }
   for(const proposal of selected)writeCuration(dir,LAYOUT.decisions,{key:proposal.key,action:args.command,proposal},{now});
   commitProfile(dir,runGit,'Decide private memory curation');sync();return selected.map(p=>p.key.slice(0,12));
  });
```
