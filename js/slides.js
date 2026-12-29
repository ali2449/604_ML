/* IAF 604 slide lessons: navigation, narration, code cells. Used by every s_module*.html page. */
{
const NARR=JSON.parse(document.getElementById('narration').textContent);
const $=id=>document.getElementById(id), slides=[...document.querySelectorAll('.slide')], KEY='iaf604_slides2_'+document.body.dataset.module;
let st={i:0,seen:[],stars:[],theme:'',cc:false,spd:'1'};
try{Object.assign(st,JSON.parse(localStorage.getItem(KEY)||'{}'))}catch{}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(st))}catch{}};
let cur=0;

/* ---------- navigation and progress ---------- */
{let g=null;slides.forEach((s,i)=>{if(s.dataset.sec){g=document.createElement('optgroup');g.label=s.dataset.sec;$('sel').append(g)}(g||$('sel')).append(new Option((i+1)+'. '+s.dataset.title,i))})}
function show(i,talk=true){
  cur=Math.max(0,Math.min(i,slides.length-1));
  slides.forEach((s,k)=>s.classList.toggle('on',k===cur)); slides[cur].scrollTop=0;
  $('sel').value=cur; $('cnt').textContent=(cur+1)+' / '+slides.length; $('pb').style.width=(cur+1)/slides.length*100+'%';
  $('prev').disabled=cur===0; $('next').disabled=cur===slides.length-1;
  $('runs').disabled=!slides[cur].querySelector('.run');
  st.i=cur; if(!st.seen.includes(cur))st.seen.push(cur); save(); prog();
  try{history.replaceState(null,'','#slide-'+(cur+1))}catch{}
  slides[cur].querySelectorAll('.ed').forEach(size);
  const was=on; stop(); $('cap').textContent=''; if(was&&talk)speak();
}
window.iafStar=id=>{if(!st.stars.includes(id)){st.stars.push(id);save();prog()}};
function prog(){const p=Math.round(st.seen.length/slides.length*100);$('pct').textContent=p+'%'+(st.stars.length?' ★'+st.stars.length:'');$('ptx').textContent=st.seen.length+' of '+slides.length+' slides visited. '+st.stars.length+' stars earned from quizzes and games. Saved only in this browser.'}
$('prev').onclick=()=>show(cur-1); $('next').onclick=()=>show(cur+1); $('sel').onchange=e=>show(+e.target.value);
$('modb').onclick=()=>$('dmod').showModal();
$('progb').onclick=()=>{$('plist').replaceChildren(...slides.map((s,i)=>{const b=document.createElement('button');b.type='button';b.textContent=(i+1)+'. '+s.dataset.title;b.className=st.seen.includes(i)?'seen':'';b.onclick=()=>{$('dprog').close();show(i)};return b}));$('dprog').showModal()};
$('preset').onclick=()=>{st.seen=[cur];st.stars=[];save();prog();$('dprog').close()};
document.querySelectorAll('dialog').forEach(d=>d.addEventListener('click',e=>{if(e.target===d||e.target.matches('[data-x]'))d.close()}));
document.addEventListener('keydown',e=>{
  if(e.ctrlKey||e.metaKey||e.altKey||e.target.closest('textarea,select,input,dialog,.w svg'))return;
  if(e.key==='ArrowRight'||e.key==='PageDown'){e.preventDefault();show(cur+1)}
  if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();show(cur-1)}
});
addEventListener('hashchange',()=>{const m=location.hash.match(/^#slide-(\d+)$/);if(m&&m[1]-1!==cur)show(m[1]-1)});

/* ---------- theme ---------- */
const root=document.documentElement, setT=t=>{root.dataset.theme=t;$('theme').textContent=t==='dark'?'Light':'Dark'};
if(st.theme)setT(st.theme);else if(root.dataset.theme==='dark')setT('dark');
$('theme').onclick=()=>{st.theme=root.dataset.theme==='dark'?'light':'dark';setT(st.theme);save()};

/* ---------- narration: the browser's built-in voice, one sentence at a time ---------- */
const syn=window.speechSynthesis; let on=false, run=0;
const parts=t=>t.match(/[^.!?]+[.!?]+(?=\s|$)/g)||[t];
function voice(){const v=syn.getVoices().filter(x=>/^en/i.test(x.lang));return v.find(x=>/natural|premium|enhanced/i.test(x.name)&&/US/i.test(x.lang))||v.find(x=>/US/i.test(x.lang))||v[0]}
function speak(){
  if(!syn||!window.SpeechSynthesisUtterance){transcript();return}
  syn.cancel(); on=true; $('play').textContent='Stop narration'; const me=++run, ss=parts(NARR[cur]); let k=0;
  const say=()=>{ if(me!==run)return; if(k>=ss.length){on=false;$('play').textContent='Play narration';$('cap').textContent='';return}
    const s=ss[k++].trim(), u=new SpeechSynthesisUtterance(s); u.lang='en-US'; u.rate=+$('spd').value; const v=voice(); if(v)u.voice=v;
    if(st.cc)$('cap').textContent=s; u.onend=say;
    u.onerror=()=>{if(me===run){stop();$('cap').textContent='No voice is available in this browser. Open the transcript to read along.'}};
    window._utt=u; syn.speak(u)};
  say();
}
function stop(){run++;on=false;syn?.cancel();$('play').textContent='Play narration'}
function transcript(){$('trh').textContent='Slide '+(cur+1)+': '+slides[cur].dataset.title;$('trt').textContent=NARR[cur];$('dtr').showModal()}
$('play').onclick=()=>{if(on){stop();$('cap').textContent=''}else speak()};
$('tr').onclick=transcript;
$('cc').onclick=()=>{st.cc=!st.cc;$('cc').setAttribute('aria-pressed',st.cc);if(!st.cc)$('cap').textContent='';save()};
$('cc').setAttribute('aria-pressed',st.cc); $('spd').value=st.spd; $('spd').onchange=e=>{st.spd=e.target.value;save()};
addEventListener('pagehide',()=>syn?.cancel());

/* ---------- code editor: plain textarea over a highlighted copy ---------- */
const esc=s=>s.replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const RE=/("""[\s\S]*?"""|[fr]?"(?:\\.|[^"\\\n])*"|[fr]?'(?:\\.|[^'\\\n])*')|(#[^\n]*)|\b(def|return|for|in|if|else|elif|import|from|as|and|or|not|while|None|True|False|lambda|with)\b|\b(\d[\d_.]*)\b|([A-Za-z_]\w*)(?=\()/g;
function hl(t){let o='',p=0;for(const m of t.matchAll(RE)){o+=esc(t.slice(p,m.index))+`<span class="${m[1]?'s':m[2]?'c':m[3]?'k':m[4]?'n':'f'}">${esc(m[0])}</span>`;p=m.index+m[0].length}return o+esc(t.slice(p))+'\n'}
function size(ed){const a=ed.querySelector('textarea'),h=ed.querySelector('pre');h.innerHTML=hl(a.value);a.style.width='100%';a.rows=a.value.split('\n').length;if(a.offsetParent)a.style.width=Math.max(ed.clientWidth,a.scrollWidth)+'px';h.style.width=a.style.width}
document.querySelectorAll('.cell').forEach(c=>{
  const a=c.querySelector('textarea'),ed=c.querySelector('.ed'),orig=a.value; size(ed);
  a.addEventListener('input',()=>size(ed));
  a.addEventListener('keydown',e=>{
    if((e.ctrlKey||e.metaKey)&&e.key==='Enter'){e.preventDefault();runCell(c)}
    else if(e.key==='Tab'&&!e.shiftKey){e.preventDefault();a.setRangeText('    ',a.selectionStart,a.selectionEnd,'end');size(ed)}
  });
  const rb=c.querySelector('.run'); if(rb)rb.onclick=()=>rb.classList.contains('stop')?halt(c):runCell(c);
  c.querySelector('.reset').onclick=()=>{a.value=orig;size(ed);c.querySelector('.live').replaceChildren()};
  c.querySelector('.copy').onclick=async e=>{const b=e.target;try{await navigator.clipboard.writeText((c.querySelector('.setup pre')?c.querySelector('.setup pre').textContent+'\n':'')+a.value);b.textContent='Copied'}catch{b.textContent='Copy failed'}setTimeout(()=>b.textContent='Copy',1400)};
  const sb=c.querySelector('.show'); if(sb)sb.onclick=e=>{const s=c.querySelector('.saved');s.hidden=!s.hidden;e.target.textContent=s.hidden?'Show expected output':'Hide expected output'};
});
addEventListener('resize',()=>slides[cur].querySelectorAll('.ed').forEach(size));

/* ---------- Python: the same worker as the Python Lab (js/pylab-worker.js) ---------- */
let wk=null, job=null, ready=false; const wait=[];
const rt=t=>$('rt').textContent=t;
const BASE=new URL('.',location.href).href;
function boot(){
  if(wk)return; rt('Loading Python...');
  try{wk=new Worker(BASE+'js/pylab-worker.js?v=3',{type:'module'})}catch{return dead()}
  wk.onerror=dead; wk.onmessage=e=>msg(e.data); wk.postMessage({type:'init',base:BASE});
}
function kill(){wk?.terminate();wk=null;ready=false;rt('Python not loaded')}
function dead(){kill();rt('Python unavailable');const j=job;job=null;wait.splice(0).forEach(c=>idle(c));if(!j)return;
  j.pre.className='msg';const s=j.c.querySelector('.saved');
  if(s){j.pre.textContent='Python could not load, so this is the expected output for the original code. Check your connection and press Run again, or use Colab.';s.hidden=false;j.c.querySelector('.show').textContent='Hide expected output'}
  else j.pre.textContent='Python could not load. Check your connection and press Run again, or use Colab.';
  idle(j.c)}
function idle(c){const b=c.querySelector('.run');b.textContent='Run';b.classList.remove('stop')}
function msg(d){
  if(d.type==='ready'){ready=true;rt('Python ready');return}
  if(d.type==='fatal')return dead();
  const j=job; if(!j)return;
  if(d.type==='status'){if(!j.got)j.pre.textContent=d.text}
  else if(d.type==='out'||d.type==='err'){
    if(d.type==='err'&&/Warning/.test(d.text)&&!/Error/.test(d.text))return;
    if(!j.got){j.pre.textContent='';j.got=true}
    if(!j.last||j.last.tagName!=='PRE'||j.last.dataset.k!==d.type){if(j.first){j.last=document.createElement('pre');j.live.append(j.last)}else{j.last=j.pre;j.first=true}j.last.dataset.k=d.type;if(d.type==='err')j.last.className='err'}
    j.last.textContent+=d.text}
  else if(d.type==='fig'){if(!j.got){j.pre.textContent='';j.got=true}const im=new Image();im.alt='Plot produced by this cell';im.src='data:image/png;base64,'+d.png;j.live.append(im);j.last=im;j.first=true}
  else if(d.type==='done'){if(!j.got)j.pre.textContent=d.ok?'Ran without errors. Nothing was printed.':'Stopped with an error.';idle(j.c);job=null;next()}
}
function next(){const c=wait.shift();if(c)start(c)}
function runCell(c){if(job?.c===c||wait.includes(c))return;const b=c.querySelector('.run');if(!b)return;b.textContent='Stop';b.classList.add('stop');if(job)wait.push(c);else start(c)}
function start(c){
  const live=c.querySelector('.live'),pre=document.createElement('pre');live.replaceChildren(pre);pre.textContent=ready?'Running...':'Loading Python. The first run takes 10 to 30 seconds...';
  job={c,live,pre,got:false,first:false,last:null}; boot();
  const setup=c.querySelector('.setup pre')?.textContent; wk?.postMessage({type:'run',code:(setup?setup+'\n':'')+c.querySelector('textarea').value});
}
function halt(c){const i=wait.indexOf(c);if(i>=0){wait.splice(i,1);idle(c);return}if(job?.c===c){job.pre.textContent+='\nStopped.';job=null;kill();idle(c);next()}}
$('runs').onclick=()=>slides[cur].querySelectorAll('.cell').forEach(runCell);

const h=location.hash.match(/^#slide-(\d+)$/); show(h?h[1]-1:st.i,false);
}
