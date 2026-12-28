#!/usr/bin/env python3
"""CDP probe + screenshot untuk mockup r2-3+.
Chromium headless (swiftshader untuk WebGL), websockets asyncio, tanpa playwright.
Pakai: python3 tools/probe.py <mode>
  mode = "shots"   -> ambil semua screenshot + laporan ukur ke tools/report.json
"""
import asyncio, base64, json, os, subprocess, sys, time, pathlib, urllib.request, shutil

from websockets.asyncio.client import connect

CHROME = '/home/liinz/.hermes/tools/chromium-1208/chrome-linux64/chrome'
PORT = 9337
ROOT = pathlib.Path(__file__).resolve().parents[3]   # akar repo
SRCDIR = pathlib.Path(__file__).resolve().parent
BASE = 'http://127.0.0.1:8123'
URL = BASE + '/docs/mockup/r2-3-plus.html'
ERR = BASE + '/docs/mockup/r2-3-plus-error.html'
SHOTS = ROOT / 'docs' / 'mockup' / 'shots'
PROFILE = pathlib.Path('/tmp') / 'rupa-chrome-r23plus'

_id = 0
def nid():
    global _id; _id += 1; return _id

class CDP:
    def __init__(self, ws):
        self.ws = ws
        self.events = []
        self.console = []
    async def send(self, method, **params):
        i = nid()
        await self.ws.send(json.dumps({'id': i, 'method': method, 'params': params}))
        while True:
            msg = json.loads(await self.ws.recv())
            if msg.get('id') == i:
                if 'error' in msg:
                    raise RuntimeError(f"{method}: {msg['error']}")
                return msg.get('result', {})
            else:
                self.events.append(msg)
                if msg.get('method') in ('Runtime.exceptionThrown',):
                    self.console.append({'type': 'exception', 'text': json.dumps(msg['params'])[:800]})
                if msg.get('method') == 'Runtime.consoleAPICalled':
                    t = msg['params'].get('type')
                    if t in ('error', 'warning'):
                        self.console.append({'type': t, 'text': ' '.join(str(a.get('value', a.get('description',''))) for a in msg['params'].get('args', []))[:500]})
                if msg.get('method') == 'Log.entryAdded':
                    e = msg['params']['entry']
                    if e.get('level') in ('error', 'warning'):
                        self.console.append({'type': 'log-' + e['level'], 'text': (e.get('text','') + ' ' + e.get('url',''))[:400]})
    async def ev(self, js, timeout=30):
        r = await asyncio.wait_for(self.send('Runtime.evaluate', expression=js, returnByValue=True, awaitPromise=True), timeout)
        if 'exceptionDetails' in r:
            raise RuntimeError('JS error: ' + json.dumps(r['exceptionDetails'])[:600])
        return r.get('result', {}).get('value')
    async def shot(self, out, full=False):
        r = await self.send('Page.captureScreenshot', format='png', captureBeyondViewport=full)
        out.write_bytes(base64.b64decode(r['data']))
        return out
    async def viewport(self, w, h, mobile=False, scale=1):
        await self.send('Emulation.setDeviceMetricsOverride', width=w, height=h, deviceScaleFactor=scale, mobile=mobile)
        if mobile:
            await self.send('Emulation.setTouchEmulationEnabled', enabled=True, maxTouchPoints=5)
        else:
            await self.send('Emulation.setTouchEmulationEnabled', enabled=False, maxTouchPoints=1)
    async def goto(self, url, wait=1.6):
        await self.send('Page.navigate', url=url)
        await asyncio.sleep(wait)


async def main():
    SHOTS.mkdir(parents=True, exist_ok=True)
    if PROFILE.exists():
        shutil.rmtree(PROFILE, ignore_errors=True)
    chrome = subprocess.Popen([
        CHROME, '--headless=new', '--no-sandbox', f'--remote-debugging-port={PORT}', f'--user-data-dir={PROFILE}',
        '--no-first-run', '--no-default-browser-check', '--disable-extensions', '--disable-background-networking',
        '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist',
        '--window-size=1280,800', '--force-device-scale-factor=1', '--hide-scrollbars=false',
        'about:blank'
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(60):
            try:
                urllib.request.urlopen(f'http://127.0.0.1:{PORT}/json/list', timeout=1).read()
                break
            except Exception:
                await asyncio.sleep(.25)
        tabs = json.loads(urllib.request.urlopen(f'http://127.0.0.1:{PORT}/json/list').read())
        tab = [t for t in tabs if t['type'] == 'page'][0]
        async with connect(tab['webSocketDebuggerUrl'], max_size=64 * 1024 * 1024) as ws:
            c = CDP(ws)
            await c.send('Page.enable'); await c.send('Runtime.enable'); await c.send('Log.enable')
            await c.send('DOM.enable')
            r = {'checks': {}, 'console': [], 'sizes': {}}

            # ---------- desktop 1280x800 ----------
            await c.viewport(1280, 800)
            await c.goto(URL, 2.4)
            await c.ev("window.__plus ? 1 : 0")
            await c.shot(SHOTS / 'r2-3-plus-desktop.png')
            r['checks']['desktop'] = await c.ev(r'''(() => {
              const g = s => document.querySelector(s);
              const vis = el => el && el.getClientRects().length > 0;
              const pg = document.querySelector('.page[data-v="home"][data-l="id"]');
              return {
                plus: !!window.__plus, gsap: !!window.gsap, st: !!window.ScrollTrigger, split: !!window.SplitText,
                noGl: document.documentElement.classList.contains('no-gl'),
                canvas: (() => { const c = g('#fl'); return [c.width, c.height, getComputedStyle(c).display]; })(),
                cair: !!window.__cair,
                overflow: [document.documentElement.scrollWidth, innerWidth, document.documentElement.scrollHeight],
                h1chars: document.querySelectorAll('.page[data-v="home"][data-l="id"] .hero .h1 .ch, .page[data-v="home"][data-l="id"] .hero .h1 char').length,
                h1html: (g('.page[data-v="home"][data-l="id"] .hero .h1') || {}).innerHTML ? g('.page[data-v="home"][data-l="id"] .hero .h1').innerHTML.slice(0, 160) : null,
                chips: document.querySelectorAll('.page[data-v="home"][data-l="id"] .chip').length,
                prjOpen: document.querySelectorAll('.prj-open').length,
                skl: document.querySelectorAll('.skl').length,
                rails: document.querySelectorAll('.jobs > .tl').length,
                rv: document.querySelectorAll('.rv').length,
                rvIn: document.querySelectorAll('.rv.in').length,
                terms: document.querySelectorAll('[data-term]').length,
                rp: g('#rp') ? g('#rp').style.transform : null,
                stats: [...pg.querySelectorAll('.stat b')].map(b => b.textContent),
                cmdk: !!g('.cmdk-btn'),
              };
            })()''')

            # scroll ke bawah supaya rp/scrollspy/reveal/count-up/timeline teruji
            await c.ev("window.scrollTo(0, document.querySelector('.page[data-v=home][data-l=id] [data-sec=pengalaman]').offsetTop + 200)")
            await asyncio.sleep(1.3)
            r['checks']['scrolled'] = await c.ev(r'''(() => {
              const q = s => document.querySelector(s);
              return {
                rp: q('#rp').style.transform,
                navCurrent: [...document.querySelectorAll('.nav a[aria-current="location"]')].map(a => a.textContent),
                stats: [...document.querySelectorAll('.page[data-v="home"][data-l="id"] .stat b')].map(b => b.textContent),
                rv: [document.querySelectorAll('.rv').length, document.querySelectorAll('.rv.in').length],
                rail: [...document.querySelectorAll('.jobs > .tl > i')].map(i => i.style.transform || getComputedStyle(i).transform).slice(0,2),
              };
            })()''')

            # skill hover -> highlight proyek
            r['checks']['skill'] = await c.ev(r'''(() => {
              const pg = document.querySelector('.page[data-v="home"][data-l="id"]');
              const b = [...pg.querySelectorAll('.skl')].find(x => x.textContent.trim() === 'Rust');
              if (!b) return {found:false};
              b.dispatchEvent(new PointerEvent('pointerenter', {bubbles:false}));
              b.dispatchEvent(new FocusEvent('focus'));
              const hit = [...pg.querySelectorAll('.prj.hit')].map(x => x.dataset.slug);
              const dim = pg.querySelectorAll('.prj.dim').length;
              const note = pg.querySelector('[data-skl-note]').textContent;
              b.dispatchEvent(new PointerEvent('pointerleave', {bubbles:false}));
              b.dispatchEvent(new FocusEvent('blur'));
              return {found:true, hit, dim, note, after: pg.querySelectorAll('.prj.hit').length};
            })()''')

            # filter chip
            r['checks']['filter'] = await c.ev(r'''(() => {
              const pg = document.querySelector('.page[data-v="home"][data-l="id"]');
              const chip = [...pg.querySelectorAll('.chip')].find(x => x.dataset.f === 'infra');
              chip.click();
              const shown = [...pg.querySelectorAll('.prj')].filter(r => !r.hidden).map(r => r.dataset.slug);
              const n = pg.querySelector('.chips-n').textContent;
              const all = [...pg.querySelectorAll('.chip')].find(x => x.dataset.f === 'all'); all.click();
              return {shown, n, pressed: chip.getAttribute('aria-pressed'), afterAll: [...pg.querySelectorAll('.prj')].filter(r => !r.hidden).length};
            })()''')

            # terminal
            r['checks']['term'] = await c.ev(r'''(() => {
              const t = document.querySelector('.page[data-v="home"][data-l="id"] [data-term]');
              const b = [...t.querySelectorAll('.tcmd')].find(x => x.dataset.cmd === 'whoami'); b.click();
              const out1 = t.querySelector('.term-out').innerText.split('\n').slice(-3).join(' | ');
              const inp = t.querySelector('input'); inp.value = 'ls proyek';
              t.querySelector('form').dispatchEvent(new Event('submit', {cancelable:true, bubbles:true}));
              const out2 = t.querySelector('.term-out').innerText.split('\n').slice(-6).join(' | ');
              return {out1, out2};
            })()''')

            # copy email -> toast
            r['checks']['copy'] = await c.ev(r'''(async () => {
              const pg = document.querySelector('.page[data-v="home"][data-l="id"]');
              const b = pg.querySelector('[data-copy]');
              b.click();
              await new Promise(r => setTimeout(r, 400));
              const toast = document.querySelector('#toast');
              return {msg: toast.textContent, cls: toast.className, live: toast.getAttribute('aria-live')};
            })()''')

            # palette open via Ctrl+K
            await c.ev("window.scrollTo(0,0); document.querySelector('#toast').classList.remove('on')")
            await c.ev("document.dispatchEvent(new KeyboardEvent('keydown', {key:'k', ctrlKey:true, bubbles:true, cancelable:true}))")
            await asyncio.sleep(.4)
            r['checks']['palette'] = await c.ev(r'''(() => {
              const p = document.querySelector('#pal');
              const items = [...p.querySelectorAll('#pal-list li')].map(li => li.innerText.replace(/\n/g, ' · '));
              const q = p.querySelector('#pal-q');
              q.value = 'sceatt'; q.dispatchEvent(new Event('input', {bubbles:true}));
              const after = [...p.querySelectorAll('#pal-list li')].map(li => li.innerText.replace(/\n/g, ' · '));
              q.value = 'zzz'; q.dispatchEvent(new Event('input', {bubbles:true}));
              const empty = document.querySelector('#pal-empty').hidden === false;
              q.value = 'sertif'; q.dispatchEvent(new Event('input', {bubbles:true}));
              const certs = [...p.querySelectorAll('#pal-list li')].map(li => li.innerText.replace(/\n/g, ' · '));
              q.value = ''; q.dispatchEvent(new Event('input', {bubbles:true}));
              return {open: !p.hidden, n: items.length, sample: items.slice(0,4), after, empty, certs, fav: document.querySelector('#pal-list li').innerText,
                      role: p.querySelector('.ov-panel').getAttribute('role'), modal: p.querySelector('.ov-panel').getAttribute('aria-modal'),
                      active: document.activeElement.id, lock: document.documentElement.classList.contains('lock')};
            })()''')
            # screenshot palette open (isi sudah penuh, aktif)
            await c.shot(SHOTS / 'r2-3-plus-palette.png')
            await c.ev("document.dispatchEvent(new KeyboardEvent('keydown', {key:'Escape', bubbles:true, cancelable:true}))")
            await asyncio.sleep(.25)
            r['checks']['paletteClosed'] = await c.ev("({hidden: document.querySelector('#pal').hidden, lock: document.documentElement.classList.contains('lock'), focus: document.activeElement.tagName + '.' + document.activeElement.className})")

            # dialog proyek via klik tombol Detail
            r['checks']['dialog'] = await c.ev(r'''(() => {
              const pg = document.querySelector('.page[data-v="home"][data-l="id"]');
              const btn = [...pg.querySelectorAll('.prj-open')].find(b => b.dataset.open === 'sceatt');
              btn.click();
              const d = document.querySelector('#dlg');
              return {open: !d.hidden, title: document.querySelector('#dlg-t').textContent, meta: document.querySelector('#dlg-meta').textContent,
                      hash: location.hash, url: location.search + location.hash,
                      bodyLen: document.querySelector('#dlg-b').innerText.length,
                      acts: [...document.querySelectorAll('#dlg-b a, #dlg-b button')].map(x => x.textContent.trim()),
                      focusInside: d.contains(document.activeElement), lock: document.documentElement.classList.contains('lock'),
                      role: d.querySelector('.ov-panel').getAttribute('role')};
            })()''')
            await asyncio.sleep(.45)
            await c.shot(SHOTS / 'r2-3-plus-dialog.png')
            # trap Tab (5x) tetap di dialog
            r['checks']['trap'] = await c.ev(r'''(() => {
              const d = document.querySelector('#dlg');
              const out = [];
              for (let i = 0; i < 6; i++) {
                const f = d.querySelectorAll('a[href],button:not([disabled]),input,[tabindex]:not([tabindex="-1"])');
                const last = [...f].pop(); last.focus();
                const ev = new KeyboardEvent('keydown', {key:'Tab', bubbles:true, cancelable:true});
                document.dispatchEvent(ev);
                out.push(d.contains(document.activeElement));
              }
              return out;
            })()''')
            # Esc menutup + fokus kembali
            await c.ev("document.dispatchEvent(new KeyboardEvent('keydown', {key:'Escape', bubbles:true, cancelable:true}))")
            await asyncio.sleep(.3)
            r['checks']['dialogClosed'] = await c.ev("({hidden: document.querySelector('#dlg').hidden, hash: location.hash, focus: document.activeElement.className || document.activeElement.tagName})")

            # deep link: hash langsung membuka dialog
            await c.goto(URL + '?view=home&lang=id#proyek-race-engineer', 2.2)
            r['checks']['deeplink'] = await c.ev("({open: !document.querySelector('#dlg').hidden, title: document.querySelector('#dlg-t').textContent, hash: location.hash})")

            # sertifikat dialog
            r['checks']['cert'] = await c.ev(r'''(() => {
              document.querySelector('#dlg .dlg-x').click();
              const a = document.querySelector('.page[data-v="home"][data-l="id"] a[href*="/assets/sertifikat/"]');
              a.click();
              const d = document.querySelector('#dlg');
              const fr = d.querySelector('iframe');
              return {open: !d.hidden, title: document.querySelector('#dlg-t').textContent, src: fr ? fr.getAttribute('src') : null,
                      acts: [...document.querySelectorAll('#dlg-b a')].map(x => x.textContent.trim()), wide: d.querySelector('.ov-panel').classList.contains('wide')};
            })()''')
            await asyncio.sleep(.8)
            await c.shot(SHOTS / 'r2-3-plus-cert.png')
            await c.ev("document.querySelector('#dlg .dlg-x').click()")

            # view transition ke proyek + CV + EN
            r['checks']['views'] = await c.ev(r'''(async () => {
              document.querySelector('.mockbar [data-v="proyek"]').click();
              await new Promise(r => setTimeout(r, 500));
              const proyek = {view: document.documentElement.dataset.view, projFull: document.querySelectorAll('.page[data-v="proyek"][data-l="id"] .prj-full .prj-open').length,
                              hidden: [...document.querySelectorAll('.page')].filter(p => getComputedStyle(p).display !== 'none').map(p => p.dataset.v + '-' + p.dataset.l)};
              document.querySelector('.lang [data-lang="en"]').click();
              await new Promise(r => setTimeout(r, 500));
              const en = {view: document.documentElement.dataset.view, lang: document.documentElement.dataset.lang, h: document.querySelector('h1') ? document.querySelector('h1').textContent.slice(0,30) : null,
                          visible: [...document.querySelectorAll('.page')].filter(p => getComputedStyle(p).display !== 'none').map(p => p.dataset.v + '-' + p.dataset.l),
                          chips: document.querySelectorAll('.page[data-v="proyek"][data-l="en"] .chip').length};
              document.querySelector('.mockbar [data-v="cv"]').click();
              await new Promise(r => setTimeout(r, 500));
              const cv = {view: document.documentElement.dataset.view, vis: [...document.querySelectorAll('.page')].filter(p => getComputedStyle(p).display !== 'none').map(p => p.dataset.v + '-' + p.dataset.l),
                          sklNote: (document.querySelector('.page[data-v="cv"][data-l="en"] [data-skl-note]') || {}).textContent,
                          term: document.querySelectorAll('.page[data-v="cv"][data-l="en"] [data-term]').length};
              return {proyek, en, cv};
            })()''')
            r['checks']['views_after'] = await c.ev(r'''(() => {
              const pg = document.querySelector('.page[data-v="proyek"][data-l="en"]');
              const chip = [...pg.querySelectorAll('.chip')].find(x => x.dataset.f === 'app');
              chip.click();
              const shown = [...pg.querySelectorAll('.prj-full')].filter(r => !r.hidden).map(r => r.dataset.slug);
              const all = [...pg.querySelectorAll('.chip')].find(x => x.dataset.f === 'all'); all.click();
              const rowBtn = pg.querySelector('.prj-open');
              rowBtn.click();
              const d = document.querySelector('#dlg');
              const st = window.__cair ? window.__cair.rip : null;
              return {shown, dlg: !d.hidden, title: document.querySelector('#dlg-t').textContent, meta: document.querySelector('#dlg-meta').textContent,
                      rip: st ? [st.x, st.y, st.t0] : null};
            })()''')
            await c.ev("document.querySelector('#dlg .dlg-x') && document.querySelector('#dlg .dlg-x').click()")
            await asyncio.sleep(.3)

            # volume scroll width di semua view
            r['checks']['overflow_views'] = await c.ev(r'''(async () => {
              const out = {};
              const sl = ms => new Promise(r => setTimeout(r, ms));
              for (const [v, l] of [['home','id'],['home','en'],['proyek','id'],['proyek','en'],['cv','id'],['cv','en']]) {
                window.__view.go(v, l, null, {keepScroll:true});
                await sl(450);
                out[v + '-' + l] = [document.documentElement.scrollWidth, document.documentElement.clientWidth, document.documentElement.scrollHeight];
              }
              return out;
            })()''')

            # keterbacaan tanpa JS? (dicek terpisah nanti dengan --disable-javascript) -> skip di sini

            # bentuk grid media RM
            await c.send('Emulation.setEmulatedMedia', features=[{'name': 'prefers-reduced-motion', 'value': 'reduce'}])
            await c.goto(URL, 2.0)
            r['checks']['rm'] = await c.ev(r'''(() => {
              const q = s => document.querySelector(s);
              return {plus: window.__plus ? {rm: __plus.rm, fine: __plus.fine} : null,
                noGl: document.documentElement.classList.contains('no-gl'),
                canvasDisplay: getComputedStyle(q('#fl')).display,
                cur: getComputedStyle(q('#cur')).display,
                rv: document.querySelectorAll('.rv').length,
                rvOpacity: q('.lead') ? getComputedStyle(q('.lead')).opacity : null,
                trans: getComputedStyle(q('.btn')).transitionDuration,
                stats: [...document.querySelectorAll('.page[data-v="home"][data-l="id"] .stat b')].map(b => b.textContent),
                gsapPresent: !!window.gsap};
            })()''')
            await c.send('Emulation.setEmulatedMedia', features=[])

            # ---------- mobile 390x844 ----------
            await c.viewport(390, 844, mobile=True, scale=2)
            await c.goto(URL, 2.4)
            r['checks']['mobile'] = await c.ev(r'''(() => {
              const q = s => document.querySelector(s);
              return {noGl: document.documentElement.classList.contains('no-gl'), canvas: getComputedStyle(q('#fl')).display,
                cur: getComputedStyle(q('#cur')).display, fine: window.__plus.fine,
                overflowX: [document.documentElement.scrollWidth, document.documentElement.clientWidth],
                header: [...document.querySelectorAll('.top .wrap > *')].filter(e => getComputedStyle(e.closest('.l-id')||e).display !== 'none').map(e => { const r = e.getBoundingClientRect(); return [e.className, Math.round(r.left), Math.round(r.right), Math.round(r.height)]; }),
                rp: q('#rp').getBoundingClientRect().height,
                btns: [...document.querySelectorAll('.page[data-v="home"][data-l="id"] .chip, .page[data-v="home"][data-l="id"] .btn, .cmdk-btn')].filter(e => e.getClientRects().length).map(e => Math.round(e.getBoundingClientRect().height)).filter(h => h < 40).length,
                term: (() => { const t = q('.page[data-v="home"][data-l="id"] [data-term]'); const r = t.getBoundingClientRect(); return [Math.round(r.width), getComputedStyle(t).fontSize]; })(),
              };
            })()''')
            await c.shot(SHOTS / 'r2-3-plus-mobile.png')
            # palette di mobile
            await c.ev("document.querySelector('.cmdk-btn').click()")
            await asyncio.sleep(.5)
            await c.shot(SHOTS / 'r2-3-plus-mobile-palette.png')
            await c.ev("document.querySelector('#pal').click()")

            if '--no-err' in sys.argv:
                r['console'] = c.console
                (SRCDIR / 'report.json').write_text(json.dumps(r, indent=1, ensure_ascii=False))
                print(json.dumps(r, indent=1, ensure_ascii=False)[:12000])
                return

            # ---------- 404 desktop ----------
            await c.viewport(1280, 800)
            await c.goto(ERR + '?code=404', 2.4)
            r['checks']['err404'] = await c.ev(r'''(() => {
              const q = s => document.querySelector(s);
              return {plus: !!window.__plusErr, code: q('[data-f="code"]') ? q('[data-f="code"]').textContent : null,
                hops: document.querySelectorAll('.l-id .trace li').length, on: document.querySelectorAll('.l-id .trace li.on').length,
                fail: document.querySelectorAll('.l-id .trace li.fail').length,
                tip: (q('.l-id .tr-tip') || {}).textContent, replay: !!q('.l-id [data-replay]'),
                noGl: document.documentElement.classList.contains('no-gl')};
            })()''')
            await asyncio.sleep(1.2)
            await c.shot(SHOTS / 'r2-3-plus-404.png')
            r['checks']['err_hops'] = await c.ev(r'''(() => {
              const l = document.querySelector('.l-id .trace');
              const h = [...l.querySelectorAll('li')];
              const before = h.map(x => x.className);
              h[2].dispatchEvent(new PointerEvent('pointerenter', {bubbles:false}));
              const tip2 = document.querySelector('.l-id .tr-tip').textContent;
              h[2].dispatchEvent(new PointerEvent('pointerleave', {bubbles:false}));
              document.querySelector('.l-id [data-replay]').click();
              const mid = h.map(x => x.className);
              return {classes: before, tip2, mid};
            })()''')
            await asyncio.sleep(1.5)
            r['checks']['err_after'] = await c.ev("({hops: [...document.querySelectorAll('.l-id .trace li')].map(x => x.className), tip: document.querySelector('.l-id .tr-tip').textContent})")
            # 502 untuk variasi
            await c.goto(ERR + '?code=503', 2.0)
            r['checks']['err503'] = await c.ev("({hops: [...document.querySelectorAll('.l-id .trace li')].map(x => x.className), end: document.querySelector('.l-id .end').textContent})")
            # mobile 404
            await c.viewport(390, 844, mobile=True, scale=2)
            await c.goto(ERR + '?code=404', 2.0)
            await asyncio.sleep(.6)
            await c.shot(SHOTS / 'r2-3-plus-404-mobile.png')
            r['checks']['err_mobile'] = await c.ev("(() => { const t = document.querySelector('.l-id .trace'); const r = t.getBoundingClientRect(); const hs = [...document.querySelectorAll('.l-id .trace li')].map(h => { const q = h.getBoundingClientRect(); return [Math.round(q.left), Math.round(q.top), Math.round(q.width)]; }); return {trace:[Math.round(r.width),Math.round(r.height)], hops:hs, overflow:[document.documentElement.scrollWidth, innerWidth]}; })()")

            r['console'] = c.console
            (SRCDIR / 'report.json').write_text(json.dumps(r, indent=1, ensure_ascii=False))
            print(json.dumps(r, indent=1, ensure_ascii=False)[:12000])
    finally:
        chrome.terminate()
        try:
            chrome.wait(timeout=5)
        except Exception:
            chrome.kill()

if __name__ == '__main__':
    asyncio.run(main())
