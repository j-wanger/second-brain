import pw from '/Users/jwang/second-brain/node_modules/playwright/index.js';
import fs from 'node:fs'; import vm from 'node:vm';import assert from 'node:assert/strict';import {execFileSync} from 'node:child_process';
const root='/Users/jwang/second-brain', site=root+'/site';
const snapshot=process.env.ATLAS_SNAPSHOT; if(!snapshot)throw Error('ATLAS_SNAPSHOT required');
const html=fs.readFileSync(site+'/index.html','utf8');
const d3='/Users/jwang/na-na-research/.repos/aaif-goose__goose/crates/goose-mcp/src/autovisualiser/templates/assets/d3.min.js';
const state=Object.fromEntries(fs.readdirSync(snapshot+'/state').filter(f=>f.endsWith('.json')).map(f=>[f.slice(0,-5),JSON.parse(fs.readFileSync(snapshot+'/state/'+f,'utf8'))]));
const proposals=JSON.parse(fs.readFileSync(root+'/review/proposal-decisions.json','utf8'));
const py="import sys,json;sys.path.insert(0,'scripts');from coverage import Coverage;from store import agreed;p=json.load(sys.stdin);a=agreed();a.update(p.get('set',{}));[a.pop(k,None) for k in p.get('remove',[])];c=Coverage(ag=a);print(json.dumps({s:c.of(s)['effective'] for s in c.items}))";
function backend(overrides={}){return JSON.parse(execFileSync('uv',['run','-q','--offline','--with','pyyaml','python','-c',py],{cwd:root,input:JSON.stringify(overrides),encoding:'utf8',maxBuffer:10000000}).trim().split('\n').pop());}
async function parity(page,overrides,label){
 const expected=backend(overrides);
 const actual=await page.evaluate(()=>Object.fromEntries(DATA.nodes.filter(n=>['idea','evidence','technique'].includes(n.type)).map(n=>[n.slug,stateOf(n).k])));
 const bad=Object.keys(expected).filter(k=>actual[k]!==expected[k]);
 assert.equal(bad.length,0,label+': '+bad.slice(0,4).map(k=>k+' '+actual[k]+' / '+expected[k]).join(', '));
 return Object.keys(expected).length;
}
for(const [label,viewport] of [['desktop',{viewport:{width:1440,height:1000}}],['phone',pw.devices['iPhone 13']]]){
 const browser=await pw.chromium.launch({args:['--single-process','--no-zygote']});
 try{
 const ctx=await browser.newContext(viewport);
 await ctx.addInitScript(({state,proposals})=>{
  const store={state,proposals};window.__store=store;window.__writes=[];const subs={state:[],proposals:[]};
  const snap=c=>({docs:Object.entries(store[c]).map(([id,v])=>({id,data:()=>JSON.parse(JSON.stringify(v))}))});
  const fire=c=>subs[c].forEach(cb=>cb(snap(c)));
  window.__put=(c,id,v)=>{if(v===null)delete store[c][id];else store[c][id]=v;fire(c);};
  const db={collection:c=>({onSnapshot:cb=>{subs[c].push(cb);setTimeout(()=>cb(snap(c)),0);return()=>{};},doc:id=>{
   if(id.includes('/'))throw Error('Invalid slash in DB key');
   return {set:async v=>{window.__writes.push([c,id]);window.__put(c,id,v);},delete:async()=>{window.__writes.push([c,id]);window.__put(c,id,null);}};
  }})};
  window.claude={use:async n=>n==='db'?db:n==='user'?{isOwner:()=>true,canEdit:()=>true,id:async()=>'local-reviewer-test'}:null};
 },{state,proposals});
 const page=await ctx.newPage();const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.route('**/*',r=>{const u=r.request().url();if(u.includes('d3.min.js'))return r.fulfill({path:d3,contentType:'text/javascript'});
  if(u.startsWith('http://atlas.test/')){
   const p=new URL(u).pathname;if(p==='/'||p==='/index.html')return r.fulfill({contentType:'text/html',body:'<!doctype html><html><head><meta name="viewport" content="width=device-width,initial-scale=1"></head><body>'+html+'</body></html>'});
   if(p==='/detail.json')return r.fulfill({path:site+'/detail.json',contentType:'application/json'});
  }return r.abort();
 });
 await page.goto('http://atlas.test/');
 await page.waitForFunction(()=>typeof STATE!=='undefined'&&STATE['q:theme-cite-gate']&&document.querySelector('#reader .drow'));
 assert.equal(await page.evaluate(()=>/^[0-9a-f]{40}$/.test(DATA.buildCommit||'')),true,'Real build must have a committed content revision');
 const n=await parity(page,{},label+' baseline');
 const memory=await page.evaluate(()=>{
  const t=DATA.themes.find(t=>t.slug==='agent-memory');
  return {theme:stateOf(t).k, count:t.decisions.length, decisions:t.decisions.map(d=>({id:d.id,state:stateOf(d).k,problem:bundleOf(d)[1],items:bundleOf(d)[0]?.items.length})),oldOverride:stateOf(byId.get('c:required-set-from-pinned-source')).k,hybrid:stateOf(byId.get('c:hybrid-retrieval')).k};
 });
 assert.equal(memory.theme,'agreed');assert.equal(memory.count,8);
 for(const d of memory.decisions){assert.equal(d.state,'agreed',d.id);assert.equal(d.problem,null,d.id);assert.ok(d.items>0,d.id);}
 assert.equal(memory.oldOverride,'reworded');assert.equal(memory.hybrid,'agreed');
 console.log(label+': memory theme and eight decision agreements, all bundles valid, earlier override and accepted rewording preserved PASS');
 const context=await page.evaluate(()=>{
  const t=DATA.themes.find(t=>t.slug==='context-engineering');
  const cue=byId.get('c:remove-false-cue-before-adding-instruction');
  return {theme:stateOf(t).k,count:t.decisions.length,decisions:t.decisions.map(d=>({id:d.id,state:stateOf(d).k,problem:bundleOf(d)[1],items:bundleOf(d)[0]?.items.length})),cue:{state:stateOf(cue).k,statement:cue.statement,record:STATE[skey(cue)]}};
 });
 assert.equal(context.theme,'agreed');assert.equal(context.count,9);
 for(const d of context.decisions){assert.equal(d.state,'agreed',d.id);assert.equal(d.problem,null,d.id);assert.ok(d.items>0,d.id);}
 assert.equal(context.cue.state,'agreed');
 assert.equal(context.cue.record.statement,context.cue.statement);
 assert.ok(!context.cue.statement.includes('Removal cannot induce new behaviour'));
 console.log(label+': context theme and nine agreements, valid bundles and corrected direct idea PASS');


 const signed=await page.evaluate(async()=>{
  const d=DECISIONS.find(d=>decIdeas(d).length>=2 && DATA.nodes.some(n=>n.type==='evidence' && (n.attachedTo||[])[0] && decIdeas(d).includes(n.attachedTo[0].to)));
  await setState(d,'agreed');
  const rec=STATE[skey(d)];
  return {did:d.id, key:skey(d), dbkey:dbId(skey(d)),rec, build:DATA.buildCommit};
 });
 assert.ok(signed.rec?.bundle,'Signing the actual built page must store a bundle');
 assert.equal(signed.rec.bundle.build,signed.build);
 assert.equal(signed.rec.bundle.v,1);
 assert.equal(await page.evaluate(k=>!!window.__store.state[k]?.bundle,signed.dbkey),true,'Encoded DB document holds bundle');
 await parity(page,{set:{[signed.key]:signed.rec}},label+' signed bundle');
 const tampered=structuredClone(signed.rec);tampered.bundle.items[0].rev='0'.repeat(16);
 await page.evaluate(({key,doc})=>window.__put('state',key,doc),{key:signed.dbkey,doc:tampered});
 await parity(page,{set:{[signed.key]:tampered}},label+' altered payload reused fingerprint');
 await page.evaluate(({key,doc})=>window.__put('state',key,doc),{key:signed.dbkey,doc:signed.rec});
 await page.evaluate(async id=>setState(decById.get(id),'proposed'),signed.did);
 assert.equal(await page.evaluate(k=>window.__store.state[k]===undefined,signed.dbkey),true);
 await parity(page,{remove:[signed.key]},label+' withdrawn');
 const empty=await page.evaluate(async()=>{const d=decById.get('map/3');await setState(d,'agreed');return {doc:STATE[skey(d)],why:bundleOf(d)[1]};});
 assert.equal(empty.doc.bundle.items.length,0);assert.equal(empty.why,null,'Empty decision has a valid zero-item snapshot');
 await page.evaluate(async()=>setState(decById.get('map/3'),'proposed'));
 await page.locator('#vQuestions').click();
 assert.match(await page.getByRole('button',{name:/^Blocking/}).innerText(),/0 open/,'Nine actual answers loaded');
 assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),true);
 assert.deepEqual(errors,[]);
 console.log(label+': '+n+' item parity at baseline, agreement, malformed replacement, withdrawal; actual bundle DB save; empty decision; live-answer counts PASS');
 }finally{await browser.close();}
}
