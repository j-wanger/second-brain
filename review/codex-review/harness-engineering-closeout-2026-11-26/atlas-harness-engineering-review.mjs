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
 const harness=await page.evaluate(()=>{const t=DATA.themes.find(t=>t.slug==='harness-engineering');return {theme:stateOf(t).k,decisions:t.decisions.map(d=>({id:d.id,state:stateOf(d).k,problem:bundleOf(d)[1],items:bundleOf(d)[0]?.items.length})),map:DECISIONS.filter(d=>d.id.startsWith('map/')).map(d=>({id:d.id,state:stateOf(d).k,problem:bundleOf(d)[1]})),read:stateOf(byId.get('c:hacks-spread-between-agents')).k,reworded:stateOf(DATA.nodes.find(n=>n.slug==='recheck-instructions-on-every-release')).k};});
 assert.equal(harness.theme,'agreed');assert.equal(harness.decisions.length,11);assert.equal(harness.map.length,3);
 for(const d of [...harness.decisions,...harness.map]){assert.equal(d.state,'agreed',d.id);assert.equal(d.problem,null,d.id);}
 assert.equal(harness.read,'read');assert.equal(harness.reworded,'reworded');
 const expectedIdeas=JSON.parse(fs.readFileSync(new URL('./expected-idea-statements.json', import.meta.url),'utf8'));
 const actualIdeas=await page.evaluate(slugs=>Object.fromEntries(slugs.map(s=>{const n=byId.get('c:'+s);return [s,{statement:n.statement,state:stateOf(n).k}];})),Object.keys(expectedIdeas));
 for(const [s,e]of Object.entries(expectedIdeas)){assert.equal(actualIdeas[s].statement,e.statement,s+' statement');assert.equal(actualIdeas[s].state,'agreed',s+' effective state');}
 const counts=await page.evaluate(()=>Object.fromEntries(['map','agent-boundaries','agent-memory','context-engineering','harness-engineering'].map(s=>{const t=DATA.themes.find(t=>t.slug===s);return [s,t.decisions.filter(d=>stateOf(d).k==='agreed'&&!bundleOf(d)[1]).length];})));
 assert.deepEqual(counts,{map:3,'agent-boundaries':8,'agent-memory':8,'context-engineering':9,'harness-engineering':11});
 await page.locator('#vQuestions').click();assert.match(await page.getByRole('button',{name:/^Blocking/}).innerText(),/0 open/);
 assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),true);assert.deepEqual(errors,[]);assert.equal(await page.evaluate(()=>window.__writes.length),0);
 console.log(label+': '+n+' item frontend/backend parity;39 valid decision agreements;11 Harness bundles;theme agreement;'+Object.keys(expectedIdeas).length+' exact idea statements and agreements;direct READ and REWORDED preserved;0 Blocking questions;no writes/errors/overflow PASS');
 }finally{await browser.close();}
}
