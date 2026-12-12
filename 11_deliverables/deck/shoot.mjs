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
let code = 0;
try {
  await connect();
  await send('Page.enable');
  await send('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: 'light' }] });
  await go(base + '/engine/', 6000);
  await shot('engine.png', 1000, 633, async()=>({x:0,y:0,width:1000,height:633}), 2);
  // Fault Check at phone width: home screen, then the "get it fixed" part of a call-a-pro answer
  const W = 390, H = 755;
  await go(base + '/app/', 2500);
  await ev(`new Promise(r=>{let n=0;const i=setInterval(()=>{if(!document.querySelector('#home .spin')||++n>40){clearInterval(i);r()}},250)})`);
  await shot('app_landing.png', W, H, async()=>({x:0,y:0,width:W,height:H}), 2);
  await ev(`(()=>{const t=document.getElementById('problem');t.value='washing machine drum is shaking and makes a grinding noise';t.dispatchEvent(new Event('input',{bubbles:true}));document.getElementById('go').click();})()`);
  let ok = false;
  for (let k = 0; k < 45; k++) { await sleep(1000); if (await ev(`document.getElementById('out').innerText.length > 40 && !document.querySelector('#out .spin')`)) { ok = true; break; } }
  if (ok) { await sleep(600); await shot('app_verdict.png', W, H, async()=>{const t=await ev(`(()=>{const h=[...document.querySelectorAll('#out h4')].find(h=>/get it fixed/i.test(h.textContent));return Math.round((h||document.getElementById('out')).getBoundingClientRect().top+scrollY)-12})()`);return {x:0,y:t,width:W,height:H};}, 2); console.log(await ev(`document.getElementById('out').innerText.slice(0,200)`)); }
  else { console.log('NO VERDICT STATE CAPTURED'); code = 2; }
} catch (e) { console.log('ERR', e.message); code = 1; }
try { ws && ws.close(); } catch (e) {}
proc.kill(); process.exit(code);
