import asyncio, json, subprocess, urllib.request, shutil, pathlib
from websockets.asyncio.client import connect
CHROME = '/home/liinz/.hermes/tools/chromium-1208/chrome-linux64/chrome'
URL = 'http://127.0.0.1:8123/docs/mockup/r2-3-plus.html'

async def main():
    p = pathlib.Path('/tmp/rupa-chrome-nojs'); shutil.rmtree(p, ignore_errors=True)
    ch = subprocess.Popen([CHROME, '--headless=new', '--no-sandbox', '--remote-debugging-port=9343', f'--user-data-dir={p}',
                           '--window-size=1280,800', 'about:blank'], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        for _ in range(80):
            try: urllib.request.urlopen('http://127.0.0.1:9343/json/list', timeout=1).read(); break
            except Exception: await asyncio.sleep(.25)
        t = [x for x in json.loads(urllib.request.urlopen('http://127.0.0.1:9343/json/list').read()) if x['type'] == 'page'][0]
        async with connect(t['webSocketDebuggerUrl'], max_size=10**7) as ws:
            idx = [0]
            async def send(m, **pp):
                idx[0] += 1
                await ws.send(json.dumps({'id': idx[0], 'method': m, 'params': pp}))
                while True:
                    r = json.loads(await ws.recv())
                    if r.get('id') == idx[0]: return r
            await send('Page.enable'); await send('Runtime.enable')
            await send('Emulation.setEmulatedMedia', features=[])
            await send('Emulation.setScriptExecutionDisabled', value=True)
            await send('Page.navigate', url=URL)
            await asyncio.sleep(2.2)
            r = await send('Runtime.evaluate', expression="""JSON.stringify({
              view: document.documentElement.dataset.view, lang: document.documentElement.dataset.lang,
              h1: (document.querySelector('h1') || {}).textContent,
              stats: [...document.querySelectorAll('.page[data-v=home][data-l=id] .stat b')].map(b => b.textContent),
              inner: document.querySelector('.page[data-v=home][data-l=id]').innerText.length,
              chips: document.querySelectorAll('.chips').length,
              prjOpen: document.querySelectorAll('.prj-open').length,
              prj: document.querySelectorAll('.page[data-v=home][data-l=id] .prj').length,
              term: document.querySelector('.page[data-v=home][data-l=id] .term-out').innerText.slice(0,60),
              pal: document.querySelector('#pal').hidden, dlg: document.querySelector('#dlg').hidden,
              certLinks: document.querySelectorAll('.page[data-v=home][data-l=id] .cert-links a').length,
              rv: document.querySelectorAll('.rv').length,
              overflow: [document.documentElement.scrollWidth, innerWidth]
            })""", returnByValue=True)
            print(r['result']['result'].get('value'))
    finally:
        ch.terminate()

asyncio.run(main())
