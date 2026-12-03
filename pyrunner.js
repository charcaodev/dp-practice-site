let cur=null,worker=null,wstate="none",lastFocus=null,runId=0,active=null;
const DATA={},CATOF={};for(const p of P)CATOF[p[0]]=p[4];
const getProblem=id=>{const c=CATOF[id];if(DATA[c])return Promise.resolve(DATA[c][id]);
  return fetch(`practice/${c}.json`).then(r=>{if(!r.ok)throw new Error("HTTP "+r.status);return r.json()}).then(d=>{DATA[c]=d;return d[id]})};
const store={get(k){try{return localStorage.getItem(k)}catch(e){return null}},set(k,v){try{localStorage.setItem(k,v)}catch(e){}},del(k){try{localStorage.removeItem(k)}catch(e){}}};
const fmt=(v,max=400)=>{let s;try{s=JSON.stringify(v)}catch(e){s=String(v)}if(s===undefined)s="None";s=s.replace(/\bnull\b/g,"None").replace(/\btrue\b/g,"True").replace(/\bfalse\b/g,"False");return s.length>max?s.slice(0,max)+` … (${s.length.toLocaleString()} chars)`:s};
const md=t=>t.split(/\n\n+/).map(p=>"<p>"+esc(p).replace(/`([^`]+)`/g,"<code>$1</code>")+"</p>").join("");
const PYT={"number":"int","number[]":"List[int]","number[][]":"List[List[int]]","string":"str","string[]":"List[str]","string[][]":"List[List[str]]","boolean":"bool","boolean[]":"List[bool]","TreeNode":"Optional[TreeNode]"};
function starter(d){
  const ret=d.cmp==="float"?"float":PYT[d.ret];
  const tree=d.params.some(p=>p[1]==="TreeNode")?"# TreeNode is provided: TreeNode(val, left=None, right=None)\n":"";
  return tree+`class Solution:\n    def ${d.fn}(self, ${d.params.map(([n,t])=>`${n}: ${PYT[t]}`).join(", ")}) -> ${ret}:\n        \n`;
}
function openP(id){
  const meta=P.find(p=>p[0]===id);if(!meta||!SV.has(id))return;
  lastFocus=document.activeElement;cur=null;
  $("prt").textContent=`${id}. ${meta[1]}`;
  $("prl").className="lv "+meta[3];$("prl").textContent=LV[meta[3]];
  $("prx").href=`https://leetcode.com/problems/${meta[5]}/`;
  $("prd").innerHTML='<p class="muted">Loading problem…</p>';ed.value="";
  out.innerHTML=`<p class="muted">Write your solution, then Run the examples or Submit against all tests.</p>`;
  pr.classList.add("on");document.body.style.overflow="hidden";
  if(location.hash!=="#p-"+id)location.hash="p-"+id;
  boot();
  getProblem(id).then(d=>{
    if(!d)throw new Error("problem not found");
    cur={id,d,meta};
    const ex=d.tests.slice(0,d.ex).map((t,i)=>`<div class="ex"><b>Example ${i+1}</b>\n${esc(d.params.map((p,j)=>p[0]+" = "+fmt(t[0][j],300)).join(", "))}\n<b>Output:</b> ${esc(fmt(t[1],300))}</div>`).join("");
    $("prd").innerHTML=md(d.text)+ex+`<p class="muted">${d.tests.length} tests in total. ${d.cmp==="sorted"?"Order of the returned list does not matter.":d.cmp==="float"?"Answers within 1e-5 are accepted.":""}</p>`;
    ed.value=store.get("dpPy:"+id)||starter(d);ed.focus();const k=ed.value.indexOf("\n        \n");ed.setSelectionRange(k<0?0:k+9,k<0?0:k+9);
  }).catch(err=>{$("prd").innerHTML=`<p class="bad">Couldn't load the problem (${esc(err.message)}). Reload the page and try again.</p>`});
}
function closeP(){if(active)cancel();pr.classList.remove("on");document.body.style.overflow="";cur=null;if(location.hash.startsWith("#p-"))location.hash="list";if(lastFocus)lastFocus.focus()}
$("prc").addEventListener("click",closeP);
document.addEventListener("keydown",e=>{if(e.key==="Escape"&&pr.classList.contains("on"))closeP()});
window.addEventListener("hashchange",()=>{const m=location.hash.match(/^#p-(\d+)$/);if(m){if(!cur||cur.id!==+m[1])openP(+m[1])}else if(pr.classList.contains("on"))closeP()});

ed.addEventListener("input",()=>{if(cur)store.set("dpPy:"+cur.id,ed.value)});
ed.addEventListener("keydown",e=>{
  if(e.key==="Tab"&&!e.shiftKey){e.preventDefault();document.execCommand("insertText",false,"    ")||ins("    ")}
  else if(e.key==="Enter"&&(e.ctrlKey||e.metaKey)){e.preventDefault();judge(false)}
  else if(e.key==="Enter"){const s=ed.value.slice(0,ed.selectionStart),line=s.slice(s.lastIndexOf("\n")+1),ind=line.match(/^\s*/)[0]+(/:\s*(#.*)?$/.test(line)?"    ":"");e.preventDefault();document.execCommand("insertText",false,"\n"+ind)||ins("\n"+ind)}
});
function ins(t){const a=ed.selectionStart,b=ed.selectionEnd;ed.value=ed.value.slice(0,a)+t+ed.value.slice(b);ed.selectionStart=ed.selectionEnd=a+t.length;ed.dispatchEvent(new Event("input"));return true}
$("brst").addEventListener("click",()=>{if(!cur)return;ed.value=starter(cur.d);store.del("dpPy:"+cur.id);ed.focus()});
$("brun").addEventListener("click",()=>judge(false));
$("bsub").addEventListener("click",()=>judge(true));

/* Python runs in a worker with Pyodide; the worker stays warm between runs and is restarted after a time-out. */
const PYODIDE="https://cdn.jsdelivr.net/pyodide/v0.26.4/full/";
const PRELUDE=`
import sys, io, json, time, math, traceback, string, re, random, operator
import collections, heapq, bisect, itertools, functools
from typing import *
from collections import *
from functools import *
from itertools import *
from heapq import *
from bisect import *
from math import inf, gcd, comb, factorial, isqrt, sqrt, log2, ceil, floor
sys.setrecursionlimit(3000)
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right
    def __repr__(self): return f"TreeNode({self.val})"
def _tree(a):
    if not a or a[0] is None: return None
    r = TreeNode(a[0]); q = deque([r]); i = 1
    while q and i < len(a):
        n = q.popleft()
        if i < len(a) and a[i] is not None: n.left = TreeNode(a[i]); q.append(n.left)
        i += 1
        if i < len(a) and a[i] is not None: n.right = TreeNode(a[i]); q.append(n.right)
        i += 1
    return r
_BASE = dict(globals())
def _load(code, fn):
    global _make
    ns = dict(_BASE)
    try:
        exec(compile(code, "solution.py", "exec"), ns)
    except SyntaxError as e:
        return f"SyntaxError on line {e.lineno}: {e.msg}" + (f"\\n    {e.text.rstrip()}" if e.text else "")
    except BaseException:
        return _tb()
    S = ns.get("Solution")
    if isinstance(S, type) and callable(getattr(S, fn, None)):
        _make = lambda: getattr(S(), fn)
    elif callable(ns.get(fn)):
        _make = lambda: ns[fn]
    else:
        return f"No method named {fn} was found. Keep class Solution and the method name from the starter code."
    return ""
def _tb():
    et, ev, tb = sys.exc_info()
    fr = [f for f in traceback.extract_tb(tb) if f.filename == "solution.py"]
    where = f" (line {fr[-1].lineno})" if fr else ""
    if et is RecursionError: return "RecursionError: maximum recursion depth exceeded" + where + ". Try an iterative approach or a smaller recursion depth."
    return f"{et.__name__}: {ev}{where}"
def _run(args_json, types_json):
    args = json.loads(args_json); types = json.loads(types_json)
    args = [_tree(a) if t == "TreeNode" else a for a, t in zip(args, types)]
    buf = io.StringIO(); old = sys.stdout; sys.stdout = buf
    err = None; out = None; t0 = time.perf_counter()
    try:
        out = _make()(*args)
    except BaseException:
        err = _tb()
    finally:
        sys.stdout = old
    ms = (time.perf_counter() - t0) * 1000
    if isinstance(out, (set, frozenset, tuple)): out = list(out)
    try: o = json.dumps(out)
    except Exception: o = json.dumps(repr(out))
    return json.dumps({"err": err, "ms": ms, "logs": buf.getvalue()[-3000:]})[:-1] + ', "o": ' + o + "}"
`;
const WORKER=`importScripts(${JSON.stringify(PYODIDE+"pyodide.js")});
let py=null;
loadPyodide({indexURL:${JSON.stringify(PYODIDE)}}).then(p=>{py=p;py.runPython(${JSON.stringify(PRELUDE)});self.postMessage({ready:true})})
 .catch(e=>self.postMessage({loadError:String(e&&e.message||e)}));
self.onmessage=e=>{const {id,code,fn,types,cases}=e.data;
 const load=py.globals.get("_load"),run=py.globals.get("_run");
 const msg=load(code,fn);if(msg){self.postMessage({id,fatal:msg});return}
 self.postMessage({id,start:true});
 const tj=JSON.stringify(types);
 for(let i=0;i<cases.length;i++){const r=JSON.parse(run(JSON.stringify(cases[i]),tj));r.id=id;r.i=i;self.postMessage(r);if(e.data.stopOnFail&&r.err)break}
 self.postMessage({id,end:true})};`;
let readyWaiters=[];
function setStatus(t){const s=$("pys");if(s)s.textContent=t}
function boot(){
  if(worker)return;
  wstate="loading";setStatus("Loading Python… (about 10 MB the first time, then cached)");
  try{worker=new Worker(URL.createObjectURL(new Blob([WORKER],{type:"text/javascript"})))}
  catch(e){wstate="error";setStatus("Python could not start in this browser: "+e.message);return}
  worker.onmessage=e=>{const m=e.data;
    if(m.ready){wstate="ready";setStatus("Python 3.12 ready");const w=readyWaiters;readyWaiters=[];w.forEach(f=>f());return}
    if(m.loadError){wstate="error";setStatus("Python failed to load: "+m.loadError);readyWaiters.forEach(f=>f("Python failed to load ("+m.loadError+"). Check your connection and reload."));readyWaiters=[];return}
    if(active&&m.id===active.id)active.on(m)};
  worker.onerror=e=>{e.preventDefault();if(wstate!=="ready"){wstate="error";setStatus("Python failed to load");readyWaiters.forEach(f=>f("Python failed to load. Check your connection and reload."));readyWaiters=[]}};
}
const whenReady=()=>new Promise(res=>{boot();if(wstate==="ready")res();else if(wstate==="error")res("Python failed to load. Reload the page to try again.");else readyWaiters.push(res)});
function cancel(){if(active){clearTimeout(active.timer);active=null}if(worker&&wstate==="ready"){/* a running worker can't be interrupted: restart it */}busy(false)}
function restart(){if(worker)worker.terminate();worker=null;wstate="none";boot()}
function busy(on){$("brun").disabled=$("bsub").disabled=on}
function same(d,o,e){
  if(d.cmp==="float")return typeof o==="number"&&Math.abs(o-e)<=1e-5;
  if(d.cmp==="sorted"){if(!Array.isArray(o))return false;const k=x=>JSON.stringify(x);return k(o.map(k).sort())===k(e.map(k).sort())}
  return JSON.stringify(o)===JSON.stringify(e);
}
async function judge(all){
  if(!cur||active)return;
  const c=cur,{d}=c,tests=all?d.tests:d.tests.slice(0,d.ex);
  busy(true);
  if(wstate!=="ready")out.innerHTML='<p class="verdict muted">Starting Python…</p><p class="muted">The first run downloads Python (about 10 MB); later runs start instantly.</p>';
  const err=await whenReady();
  if(err){busy(false);out.innerHTML=`<p class="verdict bad">Error</p><p>${esc(err)}</p>`;return}
  if(cur!==c){busy(false);return}
  out.innerHTML=`<p class="verdict muted">Running ${tests.length} test${tests.length>1?"s":""}…</p>`;
  const id=++runId,res=[],LIMIT=all?20000:10000;
  const finish=m=>{clearTimeout(active&&active.timer);active=null;busy(false);if(cur===c)report(all,tests,res,m)};
  active={id,timer:0,on:m=>{
    if(m.fatal)return finish({fatal:m.fatal});
    if(m.start){active.timer=setTimeout(()=>{active=null;restart();busy(false);if(cur===c)report(all,tests,res,{tle:true})},LIMIT);return}
    if(m.end)return finish({});
    const r={...m,pass:!m.err&&same(d,m.o,tests[m.i][1])};res.push(r);
    if(all&&!r.pass){restart();finish({})}
  }};
  worker.postMessage({id,code:ed.value,fn:d.fn,types:d.params.map(p=>p[1]),cases:tests.map(t=>t[0]),stopOnFail:all});
}
