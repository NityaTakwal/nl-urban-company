// Screenshots of the running engine and Fault Check via Chrome DevTools Protocol.
// Uses Node's built-in WebSocket (nothing installed). Usage: node shoot.mjs <base> <outdir>
import { spawn } from 'node:child_process';
import { mkdtempSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const base = process.argv[2] || 'http://localhost:8765';
const out = process.argv[3] || 'img';
const CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const port = 9300 + Math.floor(Math.random() * 500);
const prof = mkdtempSync(join(tmpdir(), 'dk-'));
const proc = spawn(CH, ['--headless=new', '--disable-gpu', '--hide-scrollbars', `--remote-debugging-port=${port}`, `--user-data-dir=${prof}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ws, id = 0; const pend = new Map();
function send(method, params = {}) { return new Promise((res, rej) => { const i = ++id; pend.set(i, { res, rej }); ws.send(JSON.stringify({ id: i, method, params })); }); }
async function connect() {
  for (let k = 0; k < 50; k++) {
    try {
      const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
      const pg = list.find(t => t.type === 'page'); if (pg) { ws = new WebSocket(pg.webSocketDebuggerUrl); await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; }); break; }
    } catch (e) {} await sleep(200);
  }
  ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pend.has(d.id)) { const p = pend.get(d.id); pend.delete(d.id); d.error ? p.rej(new Error(JSON.stringify(d.error))) : p.res(d.result); } };
}
const ev = async expr => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result.value;
async function shot(file, w, h, clipFn, dsf = 1) {
  await send('Emulation.setDeviceMetricsOverride', { width: w, height: h, deviceScaleFactor: dsf, mobile: false });
  const full = Math.ceil(await ev('document.documentElement.scrollHeight'));
  await send('Emulation.setDeviceMetricsOverride', { width: w, height: Math.max(h, full), deviceScaleFactor: dsf, mobile: false });
  await sleep(300);
  const c = clipFn ? await clipFn() : { x: 0, y: 0, width: w, height: h };
  const r = await send('Page.captureScreenshot', { format: 'png', clip: { ...c, scale: 1 } });
  writeFileSync(join(out, file), Buffer.from(r.data, 'base64'));
  console.log('wrote', file);
}
async function go(url, ms) { await send('Page.navigate', { url }); await sleep(ms); }

const rectJs = sel => `(()=>{const e=document.querySelector('${sel}');const r=e.getBoundingClientRect();return {t:r.top+scrollY,b:r.bottom+scrollY}})()`;
async function ask(text){
  await ev(`(()=>{const t=document.getElementById('problem');t.value=${JSON.stringify(text)};t.dispatchEvent(new Event('input',{bubbles:true}));document.getElementById('go').click();})()`);
  for (let k=0;k<45;k++){ await sleep(1000); if (await ev(`document.getElementById('out').innerText.length>40 && !document.querySelector('#out .spin')`)) { await sleep(600); return true; } }
  return false;
}
// phone width: the page is mobile-first, and at this width it scrolls as one column
const W=390, H=760, DSF=1.5;
const clip = (t,b)=>async()=>({x:0,y:Math.max(0,t),width:W,height:Math.min(H,b-t)});
let code=0;
try{
  await connect(); await send('Page.enable');
  await send('Emulation.setEmulatedMedia',{features:[{name:'prefers-color-scheme',value:'light'}]});
  await send('Emulation.setDeviceMetricsOverride',{width:W,height:H,deviceScaleFactor:DSF,mobile:false});
  const fresh = async()=>{ await go(base+'/app/',2500); await ev(`new Promise(r=>{let n=0;const i=setInterval(()=>{if(!document.querySelector('#home .spin')||++n>40){clearInterval(i);r()}},250)})`); };
  await fresh();
  await shot('1-landing.png',W,H,clip(0,H),DSF);
  const runs=process.env.RUNS?JSON.parse(process.env.RUNS):[['2-verdict.png','geyser se paani nahi aa raha'],['3-safety.png','a burning smell near the switchboard'],['4-call-someone.png','washing machine drum is shaking and makes a grinding noise'],['5-refusal.png','please book a plumber for tomorrow']];
  for (const [f,q] of runs){
    await fresh();
    if(!await ask(q)){console.log('NO ANSWER',f);code=2;continue;}
    const a=await ev(rectJs('#asked')), o=await ev(rectJs('#out'));
    const g=await ev(`(()=>{const h=[...document.querySelectorAll('#out h4')].find(h=>/get it fixed/i.test(h.textContent));return h?h.getBoundingClientRect().top+scrollY:null})()`);
    const t=f==='4-call-someone.png'&&g?g-12:(f==='5-refusal.png'||f==='2-verdict.png')?a.t-12:o.t-12;
    await shot(f,W,H,clip(t,o.b+16),DSF);
    console.log(f,'height',Math.min(H,o.b+16-t),await ev(`document.getElementById('out').innerText.slice(0,160)`));
    if(f==='2-verdict.png'){
      await ev(`document.querySelector('#out details.trace').open=true`); await sleep(300);
      const d=await ev(rectJs('#out details.trace'));
      await shot('6-how-it-decided.png',W,H,clip(d.t-12,d.b+12),DSF);
      console.log('6 height',Math.min(H,d.b-d.t+24));
    }
  }
}catch(e){console.log('ERR',e.message);code=1}
try{ws&&ws.close()}catch(e){} proc.kill(); process.exit(code);
