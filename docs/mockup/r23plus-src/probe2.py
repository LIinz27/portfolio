#!/usr/bin/env python3
"""Uji animasi & interaksi nyata (bukan cuma state): count-up, rail scrub, ripple,
kursor, magnet, tilt, hover huruf, salin email dengan klik nyata.
Pakai: python3 tools/probe2.py
"""
import asyncio, base64, json, subprocess, time, pathlib, urllib.request, shutil
from websockets.asyncio.client import connect

CHROME = '/home/liinz/.hermes/tools/chromium-1208/chrome-linux64/chrome'
PORT = 9338
ROOT = pathlib.Path(__file__).resolve().parents[3]   # akar repo
SRCDIR = pathlib.Path(__file__).resolve().parent
URL = 'http://127.0.0.1:8123/docs/mockup/r2-3-plus.html'
PROFILE = pathlib.Path('/tmp/rupa-chrome-anim')

_id = 0
def nid():
    global _id; _id += 1; return _id

class CDP:
    def __init__(self, ws): self.ws = ws; self.console = []
    async def send(self, method, **p):
        i = nid(); await self.ws.send(json.dumps({'id': i, 'method': method, 'params': p}))
        while True:
            m = json.loads(await self.ws.recv())
            if m.get('id') == i:
                if 'error' in m: raise RuntimeError(f"{method}: {m['error']}")
                return m.get('result', {})
            if m.get('method') == 'Runtime.exceptionThrown':
                self.console.append(json.dumps(m['params'])[:400])
    async def ev(self, js, timeout=30):
        r = await asyncio.wait_for(self.send('Runtime.evaluate', expression=js, returnByValue=True, awaitPromise=True), timeout)
        if 'exceptionDetails' in r: raise RuntimeError('JS: ' + json.dumps(r['exceptionDetails'])[:500])
        return r.get('result', {}).get('value')
    async def click_xy(self, x, y):
        await self.send('Input.dispatchMouseEvent', type='mouseMoved', x=x, y=y)
        await self.send('Input.dispatchMouseEvent', type='mousePressed', x=x, y=y, button='left', clickCount=1)
        await self.send('Input.dispatchMouseEvent', type='mouseReleased', x=x, y=y, button='left', clickCount=1)

async def main():
    if PROFILE.exists(): shutil.rmtree(PROFILE, ignore_errors=True)
    ch = subprocess.Popen([CHROME, '--headless=new', '--no-sandbox', f'--remote-debugging-port={PORT}',
        f'--user-data-dir={PROFILE}', '--no-first-run', '--no-default-browser-check',
        '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist',
        '--window-size=1280,800', '--force-device-scale-factor=1', 'about:blank'],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(80):
            try: urllib.request.urlopen(f'http://127.0.0.1:{PORT}/json/list', timeout=1).read(); break
            except Exception: await asyncio.sleep(.25)
        tab = [t for t in json.loads(urllib.request.urlopen(f'http://127.0.0.1:{PORT}/json/list').read()) if t['type'] == 'page'][0]
        async with connect(tab['webSocketDebuggerUrl'], max_size=64*1024*1024) as ws:
            c = CDP(ws)
            await c.send('Page.enable'); await c.send('Runtime.enable'); await c.send('Log.enable')
            # Chromium headless tanpa pointing device melaporkan pointer:fine=false / hover:none,
            # jadi harness ini men-stub matchMedia hanya untuk query pointer/hover supaya jalur
            # kursor/magnet/tilt/hover-huruf bisa diuji. Di desktop nyata query itu true sendiri.
            await c.send('Page.addScriptToEvaluateOnNewDocument', source="(() => { const mm = window.matchMedia.bind(window); window.matchMedia = (q) => (/pointer:\\s*fine/.test(q) ? {matches: true, media: q, addEventListener(){}, removeEventListener(){}, addListener(){}, removeListener(){}} : mm(q)); })();")
            await c.send('Browser.grantPermissions', origin='http://127.0.0.1:8123',
                         permissions=['clipboardReadWrite', 'clipboardSanitizedWrite'])
            out = {}

            # ---- count-up: muat ulang lalu sampel nilai statistik cepat ----
            await c.send('Page.navigate', url=URL + '?view=home&lang=id')
            seen = []
            t0 = time.time()
            while time.time() - t0 < 2.4:
                try:
                    v = await c.ev("(() => { const b = document.querySelector('.page[data-v=\"home\"][data-l=\"id\"] .stat b'); return b ? b.textContent : null; })()")
                except Exception:
                    v = None
                if v and (not seen or seen[-1] != v): seen.append(v)
                await asyncio.sleep(.05)
            out['countup'] = seen
            await asyncio.sleep(.4)

            # ---- hover huruf hero ----
            out['charHover'] = await c.ev(r'''(async () => {
              const sleep = ms => new Promise(r => setTimeout(r, ms));
              const ch = document.querySelector('.page[data-v="home"][data-l="id"] .hero .h1 .ch:not(:empty)');
              const before = ch.style.transform || '';
              ch.dispatchEvent(new PointerEvent('pointerenter', {bubbles: false}));
              await sleep(450);
              const after = ch.style.transform || '';
              ch.dispatchEvent(new PointerEvent('pointerleave', {bubbles: false}));
              await sleep(400);
              return {before, after, back: ch.style.transform || '', n: document.querySelectorAll('.page[data-v="home"][data-l="id"] .hero .h1 .ch').length};
            })()''')

            # ---- ripple ----
            out['ripple'] = await c.ev(r'''(async () => {
              const sleep = ms => new Promise(r => setTimeout(r, ms));
              const a = {...window.__cair.rip};
              window.dispatchEvent(new PointerEvent('pointerdown', {clientX: 640, clientY: 400, bubbles: true}));
              const b = {...window.__cair.rip};
              await sleep(250);
              return {before: a.t0, after: b.t0, x: +b.x.toFixed(3), y: +b.y.toFixed(3), ageAtFrame: window.__cair.rip.t0 > 0};
            })()''')

            # ---- kursor cincin + magnet + tilt ----
            out['pointer'] = await c.ev(r'''(async () => {
              const sleep = ms => new Promise(r => setTimeout(r, ms));
              const pg = document.querySelector('.page[data-v="home"][data-l="id"]');
              const btn = pg.querySelector('.acts .btn');
              const r = btn.getBoundingClientRect();
              btn.dispatchEvent(new PointerEvent('pointermove', {clientX: r.left + r.width/2 + 18, clientY: r.top + r.height/2 + 6, bubbles: true, pointerType: 'mouse'}));
              await sleep(420);
              const btnT = getComputedStyle(btn).transform;
              const cur = document.querySelector('#cur');
              const card = pg.querySelector('.prj');
              card.scrollIntoView({block: 'center', behavior: 'instant'});
              await sleep(200);
              const cr = card.getBoundingClientRect();
              card.dispatchEvent(new PointerEvent('pointermove', {clientX: cr.left + cr.width*0.8, clientY: cr.top + 10, bubbles: true, pointerType: 'mouse'}));
              await sleep(450);
              const cardT = getComputedStyle(card).transform;
              return {magnet: btnT, cursorOn: cur.classList.contains('on'), cursorHot: cur.classList.contains('hot'),
                      cursorTransform: cur.style.transform, tilt: cardT.slice(0, 60)};
            })()''')

            # ---- rail scrub ----
            await c.ev("window.scrollTo(0, document.querySelector('.page[data-v=home][data-l=id] .jobs').getBoundingClientRect().top + scrollY - 700)")
            await asyncio.sleep(.15)
            a = await c.ev("getComputedStyle(document.querySelector('.page[data-v=home][data-l=id] .jobs > .tl > i')).transform")
            await c.ev("window.scrollTo(0, document.querySelector('.page[data-v=home][data-l=id] .jobs').getBoundingClientRect().top + scrollY + 380)")
            await asyncio.sleep(1.2)
            b = await c.ev("(() => { const i = document.querySelector('.page[data-v=home][data-l=id] .jobs > .tl > i'); return [getComputedStyle(i).transform, i.style.transform]; })()")
            out['rail'] = {'early': a, 'later': b}

            # ---- salin email dengan klik nyata (user gesture) ----
            await c.ev("document.querySelector('.page[data-v=home][data-l=id] .mail').scrollIntoView({block:'center', behavior:'instant'})")
            await asyncio.sleep(.4)
            rect = await c.ev("(() => { const b = document.querySelector('.page[data-v=home][data-l=id] .copy'); const r = b.getBoundingClientRect(); return [r.left + r.width/2, r.top + r.height/2]; })()")
            await c.click_xy(rect[0], rect[1])
            await asyncio.sleep(.5)
            out['copyReal'] = await c.ev(r'''(async () => {
              const t = document.querySelector('#toast');
              let clip = null;
              try { clip = await navigator.clipboard.readText(); } catch (e) { clip = 'ERR ' + e.name; }
              return {msg: t.textContent, on: t.classList.contains('on'), clip};
            })()''')

            # ---- dialog dibuka lewat klik nyata: fokus kembali ke pemicu ----
            await c.ev("document.querySelector('.page[data-v=home][data-l=id] .prj-open[data-open=portfolio]').scrollIntoView({block:'center', behavior:'instant'})")
            await asyncio.sleep(.4)
            rect = await c.ev("(() => { const b = document.querySelector('.page[data-v=home][data-l=id] .prj-open[data-open=portfolio]'); const r = b.getBoundingClientRect(); return [r.left + r.width/2, r.top + r.height/2]; })()")
            await c.click_xy(rect[0], rect[1])
            await asyncio.sleep(.4)
            out['dialogReal'] = await c.ev("({open: !document.querySelector('#dlg').hidden, focus: document.activeElement.className, title: document.querySelector('#dlg-t').textContent})")
            await c.send('Input.dispatchKeyEvent', type='keyDown', key='Escape', code='Escape', windowsVirtualKeyCode=27)
            await c.send('Input.dispatchKeyEvent', type='keyUp', key='Escape', code='Escape', windowsVirtualKeyCode=27)
            await asyncio.sleep(.3)
            out['dialogClose'] = await c.ev("({open: !document.querySelector('#dlg').hidden, focus: document.activeElement.className, hash: location.hash})")

            # ---- palette: Ctrl+K nyata, panah, Enter ----
            await c.send('Input.dispatchKeyEvent', type='keyDown', key='k', code='KeyK', windowsVirtualKeyCode=75, modifiers=2)
            await c.send('Input.dispatchKeyEvent', type='keyUp', key='k', code='KeyK', windowsVirtualKeyCode=75, modifiers=2)
            await asyncio.sleep(.4)
            out['palOpen'] = await c.ev("({open: !document.querySelector('#pal').hidden, active: document.activeElement.id})")
            await c.send('Input.insertText', text='mtcna')
            await asyncio.sleep(.3)
            out['palFilter'] = await c.ev("[...document.querySelectorAll('#pal-list li')].map(li => li.innerText.replace(/\\n/g,' · '))")
            await c.send('Input.dispatchKeyEvent', type='keyDown', key='Enter', code='Enter', windowsVirtualKeyCode=13)
            await c.send('Input.dispatchKeyEvent', type='keyUp', key='Enter', code='Enter', windowsVirtualKeyCode=13)
            await asyncio.sleep(.5)
            out['palEnter'] = await c.ev("({pal: !document.querySelector('#pal').hidden, dlg: !document.querySelector('#dlg').hidden, title: document.querySelector('#dlg-t').textContent, iframe: !!document.querySelector('#dlg iframe')})")
            await c.send('Input.dispatchKeyEvent', type='keyDown', key='Escape', code='Escape', windowsVirtualKeyCode=27)
            await c.send('Input.dispatchKeyEvent', type='keyUp', key='Escape', code='Escape', windowsVirtualKeyCode=27)
            await asyncio.sleep(.3)

            # ---- keyboard: Tab nyata sampai tombol Cari, cek :focus-visible ----
            await c.ev("window.scrollTo(0,0); if (document.activeElement) document.activeElement.blur();")
            focuslog = []
            for _ in range(8):
                await c.send('Input.dispatchKeyEvent', type='keyDown', key='Tab', code='Tab', windowsVirtualKeyCode=9)
                await c.send('Input.dispatchKeyEvent', type='keyUp', key='Tab', code='Tab', windowsVirtualKeyCode=9)
                fv = await c.ev("(() => { const a = document.activeElement; const cs = getComputedStyle(a); return [a.tagName + '.' + (a.className||''), a.matches(':focus-visible'), cs.outlineWidth, cs.outlineStyle, cs.outlineColor]; })()")
                focuslog.append(fv)
            out['tab'] = focuslog

            out['console'] = c.console
            (SRCDIR / 'report2.json').write_text(json.dumps(out, indent=1, ensure_ascii=False))
            print(json.dumps(out, indent=1, ensure_ascii=False))
    finally:
        ch.terminate()
        try: ch.wait(timeout=5)
        except Exception: ch.kill()

if __name__ == '__main__':
    asyncio.run(main())
