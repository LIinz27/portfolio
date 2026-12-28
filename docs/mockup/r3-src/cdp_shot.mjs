// cdp_shot.mjs — buka halaman di Chromium headless (SwiftShader), screenshot + bukti 3D.
// Pakai: node cdp_shot.mjs <jobs.json>
// jobs.json: [{url, out, w, h, wait, mobile?, actions?: [{type:'move'|'click'|'drag'|'eval'|'scroll', ...}], proof?:true}]
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';

const CHROME = process.env.CHROME_BIN || `${os.homedir()}/.hermes/tools/chromium-1208/chrome-linux64/chrome`;
const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const PORT = 9333 + Math.floor(Math.random() * 200);
const udd = fs.mkdtempSync(path.join(os.tmpdir(), 'cdp-'));

const chrome = spawn(CHROME, [
  '--headless=new', `--remote-debugging-port=${PORT}`, `--user-data-dir=${udd}`,
  '--no-sandbox', '--disable-dev-shm-usage', '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
  '--hide-scrollbars', '--force-device-scale-factor=1', '--disable-features=Translate',
  '--window-size=1280,800', 'about:blank',
], { stdio: ['ignore', 'ignore', 'pipe'] });
let chromeErr = '';
chrome.stderr.on('data', (d) => { chromeErr += d.toString(); });

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function getWs() {
  for (let i = 0; i < 60; i++) {
    try {
      const r = await fetch(`http://127.0.0.1:${PORT}/json/list`);
      const list = await r.json();
      const page = list.find((t) => t.type === 'page');
      if (page) return page.webSocketDebuggerUrl;
    } catch (e) { /* retry */ }
    await sleep(250);
  }
  throw new Error('CDP tidak siap: ' + chromeErr.slice(-400));
}

class CDP {
  constructor(ws) { this.ws = ws; this.id = 0; this.pending = new Map(); this.handlers = []; }
  static async connect(url) {
    const ws = new WebSocket(url);
    await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });
    const c = new CDP(ws);
    ws.onmessage = (ev) => {
      const m = JSON.parse(ev.data);
      if (m.id && c.pending.has(m.id)) {
        const { res, rej } = c.pending.get(m.id); c.pending.delete(m.id);
        if (m.error) rej(new Error(JSON.stringify(m.error))); else res(m.result);
      } else if (m.method) { c.handlers.forEach((h) => h(m)); }
    };
    return c;
  }
  send(method, params = {}) {
    const id = ++this.id;
    return new Promise((res, rej) => {
      this.pending.set(id, { res, rej });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  on(fn) { this.handlers.push(fn); }
  async eval(expr) {
    const r = await this.send('Runtime.evaluate', { expression: expr, returnByValue: true, awaitPromise: true });
    if (r.exceptionDetails) throw new Error('eval: ' + JSON.stringify(r.exceptionDetails).slice(0, 500));
    return r.result.value;
  }
}

async function runJob(cdp, job) {
  const logs = [];
  cdp.handlers = [];
  cdp.on((m) => { if (m.method === 'Runtime.consoleAPICalled') logs.push('console.' + m.params.type + ': ' + m.params.args.map((a) => a.value ?? a.description ?? '').join(' ')); if (m.method === 'Runtime.exceptionThrown') logs.push('EXC: ' + JSON.stringify(m.params.exceptionDetails).slice(0, 400)); });
  await cdp.send('Page.enable');
  await cdp.send('Runtime.enable');
  await cdp.send('Emulation.setDeviceMetricsOverride', { width: job.w, height: job.h, deviceScaleFactor: 1, mobile: !!job.mobile });
  if (job.media) await cdp.send('Emulation.setEmulatedMedia', { features: job.media }); else await cdp.send('Emulation.setEmulatedMedia', { features: [] });
  await cdp.send('Page.navigate', { url: job.url });
  await sleep(job.wait ?? 3500);

  const proof = {};
  if (job.proof) {
    proof.state = await cdp.eval(`(() => { const b=document.body; const c=document.getElementById('gl'); const st=document.querySelector('.stage'); const r=st?st.getBoundingClientRect():null; let rt=''; try{ if(c){ const gl=c.getContext('webgl2')||c.getContext('webgl'); if(gl){ const e=gl.getExtension('WEBGL_debug_renderer_info'); rt=e?gl.getParameter(e.UNMASKED_RENDERER_WEBGL):'no-ext'; if(gl.isContextLost&&gl.isContextLost()) rt+=' LOST'; } else rt='no-gl-ctx'; } }catch(e){ rt='err '+e.message; }
      return { gl: b.dataset.gl, view: document.documentElement.dataset.view, lang: document.documentElement.dataset.lang, stats: window.__r3Stats?window.__r3Stats():null, renderer: rt, canvas: c?{w:c.width,h:c.height}:null, stage: r?{x:Math.round(r.x),y:Math.round(r.y),w:Math.round(r.width),h:Math.round(r.height)}:null, scrollH: document.documentElement.scrollHeight }; })()`);
  }

  for (const a of (job.actions || [])) {
    if (a.type === 'move') { await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: a.x, y: a.y, button: 'none' }); await sleep(a.wait ?? 350); }
    else if (a.type === 'click') { await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: a.x, y: a.y }); await cdp.send('Input.dispatchMouseEvent', { type: 'mousePressed', x: a.x, y: a.y, button: 'left', clickCount: 1 }); await cdp.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: a.x, y: a.y, button: 'left', clickCount: 1 }); await sleep(a.wait ?? 600); }
    else if (a.type === 'drag') {
      const [x0, y0, x1, y1] = a.from.concat(a.to);
      await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: x0, y: y0 });
      await cdp.send('Input.dispatchMouseEvent', { type: 'mousePressed', x: x0, y: y0, button: 'left', clickCount: 1 });
      for (let i = 1; i <= 10; i++) { await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: x0 + (x1 - x0) * i / 10, y: y0 + (y1 - y0) * i / 10, button: 'left', buttons: 1 }); await sleep(30); }
      await cdp.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: x1, y: y1, button: 'left', clickCount: 1 });
      await sleep(a.wait ?? 500);
    }
    else if (a.type === 'scroll') { await cdp.send('Runtime.evaluate', { expression: `window.scrollTo(0, ${a.y})` }); await sleep(a.wait ?? 700); }
    else if (a.type === 'eval') { const v = await cdp.eval(a.expr); if (a.key) proof[a.key] = v; }
    else if (a.type === 'clickHit') {
      const hit = proof.pointerHit;
      if (hit) {
        await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: hit.x, y: hit.y, button: 'none' });
        await sleep(200);
        await cdp.send('Input.dispatchMouseEvent', { type: 'mousePressed', x: hit.x, y: hit.y, button: 'left', clickCount: 1 });
        await cdp.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: hit.x, y: hit.y, button: 'left', clickCount: 1 });
        await sleep(a.wait ?? 900);
      }
    }
    else if (a.type === 'dragCenter') {
      const r = await cdp.eval(`(() => { const r = document.getElementById('gl').getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; })()`);
      const x0 = r.x + r.w * 0.5, y0 = r.y + r.h * 0.28;
      const x1 = x0 + (a.dx ?? 90), y1 = y0 + (a.dy ?? 24);
      await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: x0, y: y0, button: 'none' });
      await cdp.send('Input.dispatchMouseEvent', { type: 'mousePressed', x: x0, y: y0, button: 'left', clickCount: 1 });
      for (let i = 1; i <= 12; i++) { await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x: x0 + (x1 - x0) * i / 12, y: y0 + (y1 - y0) * i / 12, button: 'left', buttons: 1 }); await sleep(25); }
      await cdp.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: x1, y: y1, button: 'left', clickCount: 1 });
      await sleep(a.wait ?? 600);
    }
    else if (a.type === 'wait') { await sleep(a.ms); }
    else if (a.type === 'hoverUntilPointer') {
      // scan grid di area kanvas sampai kursor jadi pointer (raycast kena objek)
      const rect = await cdp.eval(`(() => { const r = document.getElementById('gl').getBoundingClientRect(); return {x:r.x,y:r.y,w:r.width,h:r.height}; })()`);
      let hit = null;
      const cols = a.cols ?? 11, rows = a.rows ?? 9;
      for (let i = 1; i < cols && !hit; i++) {
        for (let j = 1; j < rows && !hit; j++) {
          const x = rect.x + (rect.w * i) / cols, y = rect.y + (rect.h * j) / rows;
          if (y > rect.y + rect.h * 0.72) continue; // hindari kartu info di bawah
          await cdp.send('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y, button: 'none' });
          await sleep(120);
          const cur = await cdp.eval(`document.getElementById('gl').style.cursor`);
          if (cur === 'pointer') hit = { x: Math.round(x), y: Math.round(y) };
        }
      }
      proof.pointerHit = hit;
      if (hit) { await sleep(400); }
    }
  }

  if (job.proof) proof.after = await cdp.eval(`({ gl: document.body.dataset.gl, info: (document.getElementById('info')||{}).innerText ? document.getElementById('info').innerText.slice(0, 120) : null, infoDev: (document.getElementById('info')||{dataset:{}}).dataset.dev || null, onCount: document.querySelectorAll('.idx-item.is-on').length, toast: (document.querySelector('.toast')||{}).textContent || null })`);

  const shot = await cdp.send('Page.captureScreenshot', { format: 'png', captureBeyondViewport: false });
  fs.writeFileSync(job.out, Buffer.from(shot.data, 'base64'));
  return { out: job.out, proof, logs: logs.slice(0, 12) };
}

const results = [];
try {
  const wsUrl = await getWs();
  const cdp = await CDP.connect(wsUrl);
  for (const job of jobs) {
    try { results.push(await runJob(cdp, job)); }
    catch (e) { results.push({ out: job.out, error: String(e).slice(0, 600) }); }
  }
  try { await cdp.send('Browser.close'); } catch (e) { /* noop */ }
} catch (e) {
  results.push({ fatal: String(e).slice(0, 800) });
}
console.log(JSON.stringify(results, null, 1));
try { chrome.kill('SIGKILL'); } catch (e) { /* noop */ }
process.exit(0);
