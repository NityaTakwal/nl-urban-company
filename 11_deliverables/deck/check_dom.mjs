// DOM checks on deck.html: min font size, clipping, words per slide. Usage: node check_dom.mjs <file-url>
import { spawn } from 'node:child_process';
import { mkdtempSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
const url = process.argv[2];
const CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
const port = 9300 + Math.floor(Math.random() * 500);
const proc = spawn(CH, ['--headless=new', '--disable-gpu', `--remote-debugging-port=${port}`, `--user-data-dir=${mkdtempSync(join(tmpdir(), 'dk-'))}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ws, id = 0; const pend = new Map();
const send = (method, params = {}) => new Promise((res, rej) => { const i = ++id; pend.set(i, { res, rej }); ws.send(JSON.stringify({ id: i, method, params })); });
for (let k = 0; k < 50 && !ws; k++) { try { const l = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json(); const p = l.find(t => t.type === 'page'); if (p) { ws = new WebSocket(p.webSocketDebuggerUrl); await new Promise((r, j) => { ws.onopen = r; ws.onerror = j; }); } } catch (e) { ws = null; await sleep(200); } }
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pend.has(d.id)) { const p = pend.get(d.id); pend.delete(d.id); p.res(d.result); } };
await send('Page.enable'); await send('Page.navigate', { url }); await sleep(2500);
const fn = `(()=>{
  const out={minFont:1e9,minAt:'',small:[],clipped:[],slides:[],words:[],outside:[]};
  const slides=[...document.querySelectorAll('.slide')];
  slides.forEach((s,i)=>{
    const sr=s.getBoundingClientRect();
    out.slides.push({i:i+1,w:sr.width,h:sr.height,scroll:s.scrollHeight<=s.clientHeight});
    if(s.scrollHeight>s.clientHeight+0.5||s.scrollWidth>s.clientWidth+0.5)out.clipped.push('slide'+(i+1));
    s.querySelectorAll('*').forEach(e=>{
      const cs=getComputedStyle(e); if(cs.display==='none')return;
      if((e.scrollHeight>e.clientHeight+1&&e.clientHeight>0)||(e.scrollWidth>e.clientWidth+1&&e.clientWidth>0&&cs.display!=='inline'))
        out.clipped.push('s'+(i+1)+' '+e.tagName+'.'+e.className+' sh'+e.scrollHeight+'/ch'+e.clientHeight+' sw'+e.scrollWidth+'/cw'+e.clientWidth+' "'+e.textContent.slice(0,30)+'"');
      const r=e.getBoundingClientRect();
      if(r.width>0&&(r.right>sr.right+0.5||r.bottom>sr.bottom+0.5||r.left<sr.left-0.5))out.outside.push('s'+(i+1)+' '+e.tagName+' '+e.textContent.slice(0,30));
    });
    const bd=s.querySelector('.body'),ft=s.querySelector('.foot');
    if(bd&&ft){ [...bd.querySelectorAll('*')].forEach(e=>{const r=e.getBoundingClientRect(); if(r.width&&r.bottom>ft.getBoundingClientRect().top-2)out.outside.push('s'+(i+1)+' overlaps footer '+e.tagName+' '+e.textContent.slice(0,30));});}
    const wk=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);let n;
    while(n=wk.nextNode()){ if(!n.nodeValue.trim())continue; const p=n.parentElement; if(getComputedStyle(p).display==='none')continue;
      const f=parseFloat(getComputedStyle(p).fontSize); if(f<out.minFont){out.minFont=f;out.minAt=n.nodeValue.trim().slice(0,30);} if(f<26)out.small.push(f+' '+n.nodeValue.trim().slice(0,30)); }
    const cnt=t=>t.split(/\\s+/).filter(w=>/[A-Za-z0-9]/.test(w)).length;
    const clone=s.cloneNode(true); const fc=clone.querySelector('.foot'); const total=cnt(clone.innerText||clone.textContent);
    const tg=s.querySelector('.tag'); 
    let body=0; fc&&fc.remove(); body=cnt(clone.textContent);
    out.words.push({slide:i+1,total:total,noFooter:body});
  });
  return out;})()`;
const r = await send('Runtime.evaluate', { expression: fn, returnByValue: true });
console.log(JSON.stringify(r.result.value, null, 1));
ws.close(); proc.kill(); process.exit(0);
