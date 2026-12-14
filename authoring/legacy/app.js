const list=document.getElementById("list");
const SV=new Set(S);
state.sv=false;
const stat=()=>{let dn=0;for(const p of P)if(done[p[0]])dn++;return dn};
function render(){
  const q=state.q.trim().toLowerCase();let shown=0;
  const html=C.map(([k,name,idea])=>{
    const rows=by[k].filter(p=>(!state.d||p[3]===state.d)&&(!state.cl||p[6])&&(!state.sv||SV.has(p[0]))&&(!state.hd||!done[p[0]])&&(!q||p[1].toLowerCase().includes(q)||String(p[0])===q));
    if(!rows.length)return"";
    shown+=rows.length;
    const d=by[k].filter(p=>done[p[0]]).length;
    return `<section class="cat" id="c-${k}"><details open><summary><h2>${esc(name)}</h2><span class="idea">${esc(idea)}</span><span class="cnt">${rows.length} shown · ${d}/${by[k].length} done</span></summary>
<table><thead><tr><th class="ck"><span style="position:absolute;left:-9999px">Done</span></th><th class="num">#</th><th>Problem</th><th class="num">Acc.</th><th>Level</th><th class="go"><span style="position:absolute;left:-9999px">Practice</span></th></tr></thead><tbody>${rows.map(p=>`<tr class="${done[p[0]]?"done":""}" data-row="${p[0]}"><td class="ck"><input type="checkbox" data-id="${p[0]}" ${done[p[0]]?"checked":""} aria-label="Mark ${esc(p[1])} done"></td><td class="num id">${p[0]}</td><td class="t"><a href="https://leetcode.com/problems/${esc(p[5])}/">${esc(p[1])}</a>${p[6]?'<span class="star">★ classic</span>':""}</td><td class="num">${p[2].toFixed(1)}%</td><td><span class="lv ${p[3]}">${LV[p[3]]}</span></td><td class="go">${SV.has(p[0])?`<button class="solve" data-solve="${p[0]}">Solve</button>`:`<a class="ext" href="https://leetcode.com/problems/${esc(p[5])}/" aria-label="Open ${esc(p[1])} on LeetCode">LeetCode ↗</a>`}</td></tr>`).join("")}</tbody></table></details></section>`}).join("");
  list.innerHTML=html||'<p class="empty">No problems match. Clear the search or filters.</p>';
  document.getElementById("st").textContent=`${shown} of ${P.length} shown · ${stat()} done`;
}
const setDone=(id,on)=>{if(on)done[id]=1;else delete done[id];save();
  const tr=list.querySelector(`tr[data-row="${id}"]`);if(tr){tr.classList.toggle("done",on);const c=tr.querySelector("input");if(c)c.checked=on}
  document.getElementById("st").textContent=document.getElementById("st").textContent.replace(/\d+ done$/,stat()+" done")};
document.getElementById("q").addEventListener("input",e=>{state.q=e.target.value;render()});
for(const b of document.querySelectorAll(".seg button"))b.addEventListener("click",()=>{state.d=b.dataset.d;for(const x of document.querySelectorAll(".seg button"))x.setAttribute("aria-pressed",x===b);render()});
document.getElementById("cl").addEventListener("change",e=>{state.cl=e.target.checked;render()});
document.getElementById("sv").addEventListener("change",e=>{state.sv=e.target.checked;render()});
document.getElementById("hd").addEventListener("change",e=>{state.hd=e.target.checked;render()});
const tg=document.getElementById("tg");
tg.addEventListener("click",()=>{const open=tg.textContent==="Expand all";for(const d of list.querySelectorAll("details"))d.open=open;tg.textContent=open?"Collapse all":"Expand all"});
list.addEventListener("change",e=>{const c=e.target.closest("input[data-id]");if(c)setDone(c.dataset.id,c.checked)});
list.addEventListener("click",e=>{const b=e.target.closest("[data-solve]");if(b)openP(+b.dataset.solve)});

/* ---------- practice mode ---------- */
const $=id=>document.getElementById(id);
const pr=$("pr"),ed=$("ed"),out=$("out");
let DATA=null,cur=null,worker=null,lastFocus=null;
const getData=()=>DATA?Promise.resolve(DATA):(window.PRACTICE?Promise.resolve(window.PRACTICE):fetch("practice.json").then(r=>{if(!r.ok)throw new Error("HTTP "+r.status);return r.json()})).then(d=>DATA=d);
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}},del(k){try{localStorage.removeItem(k)}catch(e){}}};
const fmt=(v,max=400)=>{let s;try{s=JSON.stringify(v)}catch(e){s=String(v)}if(s===undefined)s="undefined";return s.length>max?s.slice(0,max)+` … (${s.length.toLocaleString()} chars)`:s};
const md=t=>t.split(/\n\n+/).map(p=>"<p>"+esc(p).replace(/`([^`]+)`/g,"<code>$1</code>")+"</p>").join("");
function starter(d){
  const doc=["/**",...d.params.map(([n,t])=>` * @param {${t}} ${n}`),` * @return {${d.ret}}`," */"];
  const tree=d.params.some(p=>p[1]==="TreeNode")?"// TreeNode is provided: { val, left, right }\n":"";
  return tree+doc.join("\n")+`\nfunction ${d.fn}(${d.params.map(p=>p[0]).join(", ")}) {\n  \n}\n`;
}
function openP(id){
  const meta=P.find(p=>p[0]===id);if(!meta||!SV.has(id))return;
  lastFocus=document.activeElement;
  $("prt").textContent=`${id}. ${meta[1]}`;
  $("prl").className="lv "+meta[3];$("prl").textContent=LV[meta[3]];
  $("prx").href=`https://leetcode.com/problems/${meta[5]}/`;
  $("prd").innerHTML='<p class="muted">Loading problem…</p>';ed.value="";
  out.innerHTML='<p class="muted">Write your function, then Run the examples or Submit against all tests.</p>';
  pr.classList.add("on");document.body.style.overflow="hidden";
  if(location.hash!=="#p-"+id)location.hash="p-"+id;
  getData().then(D=>{
    const d=D[id];cur={id,d,meta};
    const ex=d.tests.slice(0,d.ex).map((t,i)=>`<div class="ex"><b>Example ${i+1}</b>\n${esc(d.params.map((p,j)=>p[0]+" = "+fmt(t[0][j],300)).join(", "))}\n<b>Output:</b> ${esc(fmt(t[1],300))}</div>`).join("");
    $("prd").innerHTML=md(d.text)+ex+`<p class="muted">${d.tests.length} tests in total. ${d.cmp==="sorted"?"Order of the returned list does not matter.":d.cmp==="float"?"Answers within 1e-5 are accepted.":""}</p>`;
    ed.value=store.get("dpCode:"+id)||starter(d);ed.focus();ed.setSelectionRange(0,0);
  }).catch(err=>{$("prd").innerHTML=`<p class="bad">Couldn't load the problem data (${esc(err.message)}). Reload the page and try again.</p>`});
}
function closeP(){stop();pr.classList.remove("on");document.body.style.overflow="";cur=null;if(location.hash.startsWith("#p-"))location.hash="list";if(lastFocus)lastFocus.focus()}
$("prc").addEventListener("click",closeP);
document.addEventListener("keydown",e=>{if(e.key==="Escape"&&pr.classList.contains("on"))closeP()});
window.addEventListener("hashchange",()=>{const m=location.hash.match(/^#p-(\d+)$/);if(m){if(!cur||cur.id!==+m[1])openP(+m[1])}else if(pr.classList.contains("on"))closeP()});

ed.addEventListener("input",()=>{if(cur)store.set("dpCode:"+cur.id,ed.value)});
ed.addEventListener("keydown",e=>{
  if(e.key==="Tab"){e.preventDefault();document.execCommand("insertText",false,"  ")||ins("  ")}
  else if(e.key==="Enter"&&(e.ctrlKey||e.metaKey)){e.preventDefault();judge(false)}
  else if(e.key==="Enter"){const s=ed.value.slice(0,ed.selectionStart),line=s.slice(s.lastIndexOf("\n")+1),ind=line.match(/^\s*/)[0]+(/[{\[(]\s*$/.test(line)?"  ":"");e.preventDefault();document.execCommand("insertText",false,"\n"+ind)||ins("\n"+ind)}
});
function ins(t){const a=ed.selectionStart,b=ed.selectionEnd;ed.value=ed.value.slice(0,a)+t+ed.value.slice(b);ed.selectionStart=ed.selectionEnd=a+t.length;ed.dispatchEvent(new Event("input"));return true}
$("brst").addEventListener("click",()=>{if(!cur)return;ed.value=starter(cur.d);store.del("dpCode:"+cur.id);ed.focus()});
$("brun").addEventListener("click",()=>judge(false));
$("bsub").addEventListener("click",()=>judge(true));

const HEAD=`"use strict";
function TreeNode(val,left,right){this.val=val===undefined?0:val;this.left=left===undefined?null:left;this.right=right===undefined?null:right}
function __tree(a){if(!a||!a.length||a[0]==null)return null;const r=new TreeNode(a[0]),q=[r];let i=1;while(q.length&&i<a.length){const n=q.shift();if(i<a.length&&a[i]!=null){n.left=new TreeNode(a[i]);q.push(n.left)}i++;if(i<a.length&&a[i]!=null){n.right=new TreeNode(a[i]);q.push(n.right)}i++}return r}
let __logs=[];const __s=x=>typeof x==="string"?x:(()=>{try{return JSON.stringify(x)}catch(e){return String(x)}})();
console.log=console.info=console.warn=console.error=(...a)=>{if(__logs.length<50)__logs.push(a.map(__s).join(" "))};
`;
const tail=fn=>`
;(function(){const __f=(typeof ${fn}==="function")?${fn}:undefined;
self.onmessage=function(e){const {types,cases}=e.data;
if(!__f){self.postMessage({fatal:"No function named ${fn} was found. Keep the function name from the starter code."});return}
for(let i=0;i<cases.length;i++){__logs=[];const args=cases[i].map((a,j)=>types[j]==="TreeNode"?__tree(a):a);
const t0=performance.now();let o,err=null;try{o=__f(...args)}catch(x){err=String(x&&x.stack||x).split("\\n").slice(0,4).join("\\n")}
const ms=performance.now()-t0;try{self.postMessage({i,o,err,ms,logs:__logs})}catch(x){self.postMessage({i,o:String(o),err,ms,logs:__logs})}}
self.postMessage({end:true})}})();`;

function stop(){if(worker){worker.terminate();worker=null}$("brun").disabled=$("bsub").disabled=false}
function same(d,o,e){
  if(d.cmp==="float")return typeof o==="number"&&Math.abs(o-e)<=1e-5;
  if(d.cmp==="sorted"){if(!Array.isArray(o))return false;return JSON.stringify([...o].sort())===JSON.stringify([...e].sort())}
  return JSON.stringify(o)===JSON.stringify(e);
}
function judge(all){
  if(!cur)return;stop();
  const {d,id}=cur;const tests=all?d.tests:d.tests.slice(0,d.ex);
  if(!/^[A-Za-z_$][\w$]*$/.test(d.fn))return;
  const src=HEAD+ed.value+"\n"+tail(d.fn);
  let url;try{url=URL.createObjectURL(new Blob([src],{type:"text/javascript"}));worker=new Worker(url)}
  catch(e){out.innerHTML=`<p class="verdict bad">Couldn't start the code runner</p><p>${esc(e.message)}</p>`;return}
  $("brun").disabled=$("bsub").disabled=true;
  out.innerHTML=`<p class="verdict muted">Running ${tests.length} test${tests.length>1?"s":""}…</p>`;
  const res=[];const LIMIT=all?8000:4000;let total=0;
  const finish=(msg)=>{URL.revokeObjectURL(url);stop();report(all,tests,res,msg)};
  const timer=setTimeout(()=>finish({tle:true}),LIMIT);
  worker.onerror=e=>{e.preventDefault();clearTimeout(timer);finish({fatal:"Your code didn't compile: "+(e.message||"syntax error")+(e.lineno?` (line ${Math.max(1,e.lineno-5)})`:"")})};
  worker.onmessage=e=>{const m=e.data;
    if(m.fatal){clearTimeout(timer);finish({fatal:m.fatal});return}
    if(m.end){clearTimeout(timer);finish({});return}
    total+=m.ms;res.push({...m,pass:!m.err&&same(d,m.o,tests[m.i][1])});
    if(all&&!res[res.length-1].pass){clearTimeout(timer);finish({})}};
  worker.postMessage({types:d.params.map(p=>p[1]),cases:tests.map(t=>t[0])});
}
function caseHTML(t,r,d,i){
  const inp=d.params.map((p,j)=>p[0]+" = "+fmt(t[0][j])).join("\n");
  return `<div class="case"><span class="${r?r.pass?"ok":"bad":"muted"}">${r?r.pass?"✓ Passed":"✗ Failed":"— Not run"}</span> <span class="k">Test ${i+1}${r?` · ${r.ms.toFixed(1)} ms`:""}</span>
<pre><span class="k">Input</span>\n${esc(inp)}</pre>${r?`<pre><span class="k">Expected</span>\n${esc(fmt(t[1]))}</pre><pre><span class="k">Your output</span>\n${esc(r.err?r.err:fmt(r.o))}</pre>`:""}${r&&r.logs&&r.logs.length?`<pre><span class="k">console.log</span>\n${esc(r.logs.join("\n").slice(0,2000))}</pre>`:""}</div>`;
}
function report(all,tests,res,m){
  const {d,id}=cur||{};if(!d)return;
  if(m.fatal){out.innerHTML=`<p class="verdict bad">Error</p><pre class="case">${esc(m.fatal)}</pre>`;return}
  const passed=res.filter(r=>r.pass).length;
  if(m.tle){const i=res.length;out.innerHTML=`<p class="verdict bad">Time limit exceeded</p><p>Passed ${passed} of ${tests.length} before test ${i+1} ran too long (limit ${all?8:4}s for the whole run). Look for an infinite loop or a slower-than-needed approach.</p>`+(i<tests.length?caseHTML(tests[i],null,d,i):"");return}
  const ms=res.reduce((a,r)=>a+r.ms,0);
  if(all){
    if(passed===tests.length){out.innerHTML=`<p class="verdict ok">Accepted</p><p>All ${tests.length} tests passed in ${ms.toFixed(0)} ms total. Marked as done.</p>`;setDone(String(id),true)}
    else{const i=res.findIndex(r=>!r.pass);out.innerHTML=`<p class="verdict bad">Wrong answer</p><p>Passed ${passed} of ${tests.length} tests. First failure:</p>`+caseHTML(tests[i],res[i],d,i)}
  }else{
    out.innerHTML=`<p class="verdict ${passed===tests.length?"ok":"bad"}">${passed} / ${tests.length} examples passed</p>`+tests.map((t,i)=>caseHTML(t,res[i],d,i)).join("")+(passed===tests.length?'<p class="muted">Now Submit to run every test.</p>':"");
  }
}
render();
{const m=location.hash.match(/^#p-(\d+)$/);if(m)openP(+m[1])}
}
