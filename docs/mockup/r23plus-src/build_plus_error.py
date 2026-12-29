#!/usr/bin/env python3
"""Bangun docs/mockup/r2-3-plus-error.html dari docs/mockup/r2-3-error.html.
Menambah: traceroute 5 hop (replay + label per hop), ripple klik, breathing.
Jalankan: python3 src/build_plus_error.py
"""
import pathlib

SRC = pathlib.Path(__file__).resolve().parent      # docs/mockup/r23plus-src
MOCKUP = SRC.parent                                  # docs/mockup
base = (MOCKUP / 'r2-3-error.html').read_text(encoding='utf-8')
css = (SRC / 'plus-error.css').read_text(encoding='utf-8')
js = (SRC / 'plus-error.js').read_text(encoding='utf-8')

log = []
def rep(s, old, new, n=1, tag=''):
    c = s.count(old)
    assert c == n, f'{tag or old[:50]!r}: harap {n}, dapat {c}'
    log.append(f'{tag or old[:30]}: {n}')
    return s.replace(old, new)

out = base
out = rep(out, '<title>404 · Not Found · Muhammad Dasril Asdar</title>',
          '<title>404 · Not Found · Muhammad Dasril Asdar · r2-3+</title>', 1, 'title')
out = rep(out, 'Halaman error kandidat r2-3 TERANG CAIR: satu templat untuk 403, 404, 410, 500, 502, 503.',
          'Halaman error kandidat r2-3+ TERANG CAIR+: satu templat untuk 403, 404, 410, 500, 502, 503; traceroute 5 hop yang bisa diputar ulang dan hop berlabel.', 1, 'desc')
out = rep(out, '<meta name="color-scheme" content="light">',
          '<meta name="color-scheme" content="light">\n<link rel="icon" href="../../assets/favicon.svg">', 1, 'favicon')
out = rep(out, '</style>', '\n/* ===== r2-3+ error ===== */\n' + css + '\n</style>', 1, 'css')

SHEETS = {
 'id': '''      <div class="err-sheet">
        <div class="tr-head"><h2>Rute paket di jaringan</h2><button type="button" class="tr-replay" data-replay>Putar ulang</button></div>
        <ol class="trace" data-trace aria-label="Traceroute lima hop: peramban, edge Cloudflare, tunnel cloudflared, nginx (VM app), berkas statis">
          <li><button type="button" class="hop" data-hop="1"><span class="dot">1</span><span class="hn">peramban</span></button></li>
          <li><button type="button" class="hop" data-hop="2"><span class="dot">2</span><span class="hn">edge Cloudflare</span></button></li>
          <li><button type="button" class="hop" data-hop="3"><span class="dot">3</span><span class="hn">tunnel cloudflared</span></button></li>
          <li><button type="button" class="hop" data-hop="4"><span class="dot">4</span><span class="hn">nginx (VM app)</span></button></li>
          <li><button type="button" class="hop" data-hop="5"><span class="dot">5</span><span class="hn">berkas statis</span></button></li>
        </ol>
        <p class="tr-tip mono" role="status" aria-live="polite">klik hop untuk label</p>
        <p class="end" data-f="end">berhenti di hop 4</p>
        <p class="tr-note">Hop yang dilewati menyala teal; hop tempat rute berhenti menyala amber. Medan cair di belakang tetap membeku di satu titik per kode; tombol Putar ulang mengulang perjalanan paket dari hop 1.</p>
      </div>''',
 'en': '''      <div class="err-sheet">
        <div class="tr-head"><h2>Packet route across the network</h2><button type="button" class="tr-replay" data-replay>Replay</button></div>
        <ol class="trace" data-trace aria-label="Five-hop traceroute: browser, Cloudflare edge, cloudflared tunnel, nginx (VM app), static file">
          <li><button type="button" class="hop" data-hop="1"><span class="dot">1</span><span class="hn">browser</span></button></li>
          <li><button type="button" class="hop" data-hop="2"><span class="dot">2</span><span class="hn">Cloudflare edge</span></button></li>
          <li><button type="button" class="hop" data-hop="3"><span class="dot">3</span><span class="hn">cloudflared tunnel</span></button></li>
          <li><button type="button" class="hop" data-hop="4"><span class="dot">4</span><span class="hn">nginx (VM app)</span></button></li>
          <li><button type="button" class="hop" data-hop="5"><span class="dot">5</span><span class="hn">static file</span></button></li>
        </ol>
        <p class="tr-tip mono" role="status" aria-live="polite">click a hop for its label</p>
        <p class="end" data-f="end">stops at hop 4</p>
        <p class="tr-note">Passed hops light up teal; the hop where the route stops lights up amber. The liquid field behind stays frozen at one point per code; Replay restarts the packet from hop 1.</p>
      </div>''',
}
OLD = {
 'id': '''      <div class="err-sheet">
        <h2>Medan yang membeku di satu titik</h2>
        <p>Medan cair yang sama mengalir di bawah halaman ini; tiap kode membekukannya di satu posisi dan satu warna.</p>
        <p class="end" data-f="end">berhenti di hop 4</p>
      </div>''',
 'en': '''      <div class="err-sheet">
        <h2>A field frozen at one point</h2>
        <p>The same liquid field flows under this page; each code freezes it at one position and one colour.</p>
        <p class="end" data-f="end">stops at hop 4</p>
      </div>''',
}
out = rep(out, OLD['id'], SHEETS['id'], 1, 'sheet id')
out = rep(out, OLD['en'], SHEETS['en'], 1, 'sheet en')

# shader patches (sama seperti r2-3+ utama: ripple + breathing)
sh = [
    ("uniform vec2 uPtr;' +", "uniform vec2 uPtr;uniform vec3 uRip;' +", 1),
    ("'vec2 p=vec2(uv.x*ar,uv.y)*1.55+uPtr*0.10;float t=uTime*0.04;'",
     "'vec2 rd=vec2(uv.x*ar,uv.y)-vec2(uRip.x*ar,uRip.y);float dl=length(rd);float rg=uRip.z*0.55;float w=exp(-((dl-rg)*(dl-rg))*60.0)*exp(-uRip.z*1.4);' +\n    'vec2 p=vec2(uv.x*ar,uv.y)*1.55+uPtr*0.10+rd/(dl+0.0001)*w*0.55;float t=uTime*0.04;'", 1),
    ("'float strength=mix(0.52,0.96,uP);' +", "'float strength=mix(0.52,0.96,uP)+0.05*sin(uTime*0.33);' +", 1),
    ("'vec3 col=ivory;col=mix(col,teal,mt*strength*0.60);col=mix(col,amber,ma*strength*0.50);' +",
     "'vec3 col=ivory;col=mix(col,teal,mt*strength*0.60);col=mix(col,amber,ma*strength*0.50);col=mix(col,teal,w*0.16);col=mix(col,ivory,w*0.34);' +", 1),
    ("ptr: gl.getUniformLocation(prog,'uPtr')}", "ptr: gl.getUniformLocation(prog,'uPtr'), rip: gl.getUniformLocation(prog,'uRip')}", 1),
    ("var P = 0, Pt = 0, px = 0, py = 0, tx = 0, ty = 0;", "var P = 0, Pt = 0, px = 0, py = 0, tx = 0, ty = 0;\n  var RIP = {x: 0.5, y: 0.5, t0: -1e9};", 1),
    ("gl.uniform2f(U.ptr, px, py);", "gl.uniform2f(U.ptr, px, py);\n    gl.uniform3f(U.rip, RIP.x, RIP.y, Math.min(9, (now - RIP.t0) / 1000));", 1),
    ("window.__cair = {set:function(v){ Pt = v; P = v; }};",
     "window.__cair = {set:function(v){ Pt = v; P = v; }, ripple:function(x, y){ RIP.x = x; RIP.y = y; RIP.t0 = performance.now(); }, rip:RIP};", 1),
    ("  }, {passive: true});\n  resize(); scrollP(); P = Pt;",
     "  }, {passive: true});\n  window.addEventListener('pointerdown', function(e){\n    RIP.x = e.clientX / window.innerWidth; RIP.y = 1 - e.clientY / window.innerHeight; RIP.t0 = performance.now();\n  }, {passive: true});\n  resize(); scrollP(); P = Pt;", 1),
]
for old, new, n in sh:
    out = rep(out, old, new, n, 'shader: ' + old[:30])

# paint() lama hanya memperbarui .l-<lang> PERTAMA (header) karena ada dua pembungkus .l-id/.l-en
# (header dan section). Bungkus ulang supaya semua pembungkus bahasa ikut diperbarui.
OLD_WRAP = """      var wrap = document.querySelector('.l-' + lang);
      if (!e || !wrap) return;
      wrap.querySelectorAll('[data-f="code"]').forEach(function(n){ n.textContent = e.code; });
      wrap.querySelectorAll('[data-f="en"]').forEach(function(n){ n.textContent = e.en; });
      wrap.querySelectorAll('[data-f="codebig"]').forEach(function(n){ n.textContent = e.code; });
      wrap.querySelectorAll('[data-f="title"]').forEach(function(n){ n.textContent = e.title; });
      wrap.querySelectorAll('[data-f="p"]').forEach(function(n){ n.textContent = e.p; });
      wrap.querySelectorAll('[data-f="end"]').forEach(function(n){ n.textContent = e.end; });
      wrap.querySelectorAll('[data-code]').forEach(function(b){ b.setAttribute('aria-pressed', String(b.getAttribute('data-code') === S.code)); });"""
NEW_WRAP = """      var wraps = document.querySelectorAll('.l-' + lang);
      if (!e || !wraps.length) return;
      wraps.forEach(function(wrap){
        wrap.querySelectorAll('[data-f="code"]').forEach(function(n){ n.textContent = e.code; });
        wrap.querySelectorAll('[data-f="en"]').forEach(function(n){ n.textContent = e.en; });
        wrap.querySelectorAll('[data-f="codebig"]').forEach(function(n){ n.textContent = e.code; });
        wrap.querySelectorAll('[data-f="title"]').forEach(function(n){ n.textContent = e.title; });
        wrap.querySelectorAll('[data-f="p"]').forEach(function(n){ n.textContent = e.p; });
        wrap.querySelectorAll('[data-f="end"]').forEach(function(n){ n.textContent = e.end; });
        wrap.querySelectorAll('[data-code]').forEach(function(b){ b.setAttribute('aria-pressed', String(b.getAttribute('data-code') === S.code)); });
      });"""
out = rep(out, OLD_WRAP, NEW_WRAP, 1, 'wrap-all-lang')

# paint() mengumumkan perubahan kode ke skrip traceroute
out = rep(out, "    if (window.__cair) window.__cair.set((ORDER.indexOf(S.code) + 1) / 7);",
          "    if (window.__cair) window.__cair.set((ORDER.indexOf(S.code) + 1) / 7);\n    document.dispatchEvent(new CustomEvent('codechange', {detail: {code: S.code, lang: S.lang}}));", 1, 'codechange')

out = rep(out, '</body>', '<script>\n' + js + '\n</script>\n</body>', 1, 'plus-error.js')

dst = MOCKUP / 'r2-3-plus-error.html'
dst.write_text(out, encoding='utf-8')
print('OK', dst, len(out.encode('utf-8')), 'bytes')
for l in log:
    print('  ', l)
