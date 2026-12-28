#!/usr/bin/env python3
"""Bangun docs/mockup/r2-3-plus.html dari docs/mockup/r2-3.html.
Semua perubahan terukur: tiap replace diawali assert jumlah kemunculan,
supaya markup tidak pernah berubah tanpa disadari.
Jalankan: python3 src/build_plus.py  (menulis docs/mockup/r2-3-plus.html)
"""
import pathlib, re, sys

SRC = pathlib.Path(__file__).resolve().parent      # docs/mockup/r23plus-src
MOCKUP = SRC.parent                                  # docs/mockup
REPO = MOCKUP.parent.parent                          # akar repo
base = (MOCKUP / 'r2-3.html').read_text(encoding='utf-8')
css = (SRC / 'plus.css').read_text(encoding='utf-8')
plusjs = (SRC / 'plus.js').read_text(encoding='utf-8')
vendor = {
    'gsap': (REPO / 'assets' / 'vendor' / 'gsap.min.js').read_text(encoding='utf-8'),
    'st': (REPO / 'assets' / 'vendor' / 'ScrollTrigger.min.js').read_text(encoding='utf-8'),
    'split': (REPO / 'assets' / 'vendor' / 'SplitText.min.js').read_text(encoding='utf-8'),
}
for k, v in vendor.items():
    assert '</script' not in v.lower(), k

log = []
def rep(s, old, new, n=1, tag=''):
    c = s.count(old)
    assert c == n, f'{tag or old[:50]!r}: harap {n} kemunculan, dapat {c}'
    log.append(f'{tag or old[:40]}: {n}')
    return s.replace(old, new)


def rep_first(s, old, new, tag=''):
    i = s.find(old)
    assert i >= 0, f'{tag}: tidak ditemukan'
    log.append(f'{tag}: 1 (first)')
    return s[:i] + new + s[i + len(old):]

out = base

# ---------- 1. title / meta ----------
out = rep(out, '<title>Muhammad Dasril Asdar · kandidat r2-3 TERANG CAIR (mockup)</title>',
          '<title>Muhammad Dasril Asdar · kandidat r2-3+ TERANG CAIR+ (mockup, 20 interaksi)</title>', 1, 'title')
out = rep(out, 'Mockup kandidat 2-3 TERANG CAIR: latar gading dengan satu kanvas penuh shader WebGL (teal dan amber) yang mengalir lambat; scroll mengubah satu uniform; tanpa library 3D.',
          'Mockup kandidat 2-3+ TERANG CAIR+: gading + satu kanvas WebGL medan cair (teal dan amber) dengan ripple klik; 20 interaksi nyata (command palette, dialog proyek, filter, kursor cincin) memakai GSAP core + ScrollTrigger + SplitText yang di-vendor.', 1, 'desc')

# ---------- 2. CSS ----------
out = rep(out, '</style>', '\n/* ===== r2-3+ ===== */\n' + css + '\n</style>', 1, 'css')

# ---------- 3. progress bar ----------
out = rep(out, '<body>\n<canvas id="fl" aria-hidden="true"></canvas>',
          '<body>\n<canvas id="fl" aria-hidden="true"></canvas>\n<div id="rp" aria-hidden="true"></div>', 1, 'rp')

# ---------- 4. tombol palette di header ----------
hdr_id = '<button type="button" class="cmdk-btn" data-open-palette aria-haspopup="dialog">Cari <kbd>Ctrl K</kbd></button>\n    '
hdr_en = '<button type="button" class="cmdk-btn" data-open-palette aria-haspopup="dialog">Cari <kbd>Ctrl K</kbd></button>\n    '
anchor = '<div class="lang" role="group" aria-label="Pilih bahasa">'
assert out.count(anchor) == 2
i1 = out.index(anchor)
out = out[:i1] + hdr_id + out[i1:]
i2 = out.index(anchor, i1 + len(hdr_id) + len(anchor))
out = out[:i2] + hdr_en + out[i2:]
log.append('header cmdk: 2')

# ---------- 5. data-slug / data-tags proyek ----------
SLUGS = [('kedaiin', 'app'), ('pc-monitor', 'infra tool'), ('sceatt', 'app'),
         ('race-engineer', 'tool'), ('code-turnitin', 'web'), ('portfolio', 'web infra')]
seq = (SLUGS * 2)  # ID lalu EN (urutan sama di home & proyek)
assert out.count('<div class="prj">') == 12 and out.count('<article class="prj-full">') == 12
for i, (slug, tags) in enumerate(seq):
    out = out.replace('<div class="prj">', f'<div class="prj" data-slug="{slug}" data-tags="{tags}">', 1) if False else out
# replace berurutan: pakai split
parts = out.split('<div class="prj">')
assert len(parts) == 13
out = parts[0]
for i, (slug, tags) in enumerate(seq):
    out += f'<div class="prj" data-slug="{slug}" data-tags="{tags}">' + parts[i + 1]
assert out.count('<div class="prj">') == 0
parts = out.split('<article class="prj-full">')
assert len(parts) == 13
out = parts[0]
for i, (slug, tags) in enumerate(seq):
    out += f'<article class="prj-full" data-slug="{slug}" data-tags="{tags}">' + parts[i + 1]
assert out.count('<article class="prj-full">') == 0
log.append('slug home+proyek: 12+12')

# ---------- 6. chip filter ----------
def chips(lang):
    if lang == 'id':
        labels = [('all', 'Semua'), ('infra', 'Infra'), ('web', 'Web'), ('tool', 'Tool'), ('app', 'Aplikasi')]
        cnt = {'all': 6, 'infra': 2, 'web': 2, 'tool': 2, 'app': 2}
        rest = '6 dari 6'; lab = 'Saring proyek'
    else:
        labels = [('all', 'All'), ('infra', 'Infra'), ('web', 'Web'), ('tool', 'Tool'), ('app', 'App')]
        cnt = {'all': 6, 'infra': 2, 'web': 2, 'tool': 2, 'app': 2}
        rest = '6 of 6'; lab = 'Filter projects'
    b = ''.join(
        f'<button type="button" class="chip" data-f="{f}" aria-pressed="{"true" if f == "all" else "false"}">{t}<span>{cnt[f]}</span></button>'
        for f, t in labels)
    return f'<div class="chips" role="group" aria-label="{lab}">{b}<span class="mono chips-n" aria-live="polite">{rest}</span></div>\n  '

out = rep_first(out, '  <div class="prjs">', '  ' + chips('id') + '<div class="prjs">', 'chips-id')
# EN memakai kemunculan TERAKHIR: setelah sisipan pertama, index pertama masih menunjuk prjs ID
i = out.rindex('  <div class="prjs">')
out = out[:i] + '  ' + chips('en') + '<div class="prjs">' + out[i + len('  <div class="prjs">'):]
log.append('chips-en: 1 (last)')

# chip filter juga di halaman Proyek (sebelum article pertama tiap bahasa)
# EN dulu (indeks terakhir), baru ID (indeks pertama) supaya posisi tidak bergeser
for lang, use_last in (('en', True), ('id', False)):
    marker = '<article class="prj-full" data-slug="kedaiin"'
    i = out.rindex(marker) if use_last else out.index(marker)
    out = out[:i] + chips(lang) + out[i:]
    log.append('chips proyek ' + lang + ': 1')

# ---------- 7. catatan keahlian ----------
out = rep(out, '<span class="mono">4 grup</span></div>',
          '<span class="mono">4 grup</span><span class="mono skl-note" data-skl-note aria-live="polite"></span></div>', 2, 'skl-note id')
out = rep(out, '<span class="mono">4 groups</span></div>',
          '<span class="mono">4 groups</span><span class="mono skl-note" data-skl-note aria-live="polite"></span></div>', 2, 'skl-note en')

# ---------- 8. section konsol ----------
def terminal(lang):
    if lang == 'id':
        h = 'Konsol'; sub = '3 perintah'
        hint = 'Ketik <span class="ok">help</span> untuk daftar perintah, atau klik salah satu tombol di bawah.'
        ph = 'help'; lab = 'Perintah konsol'; outl = 'Keluaran konsol'
    else:
        h = 'Console'; sub = '3 commands'
        hint = 'Type <span class="ok">help</span> for the command list, or click one of the buttons below.'
        ph = 'help'; lab = 'Console command'; outl = 'Console output'
    cmds = [('whoami', 'whoami'), ('ls proyek', 'ls proyek'), ('cat sertifikat', 'cat sertifikat'), ('help', 'help')]
    btns = ''.join(f'<button type="button" class="tcmd" data-cmd="{c}">{c}</button>' for c, _ in cmds)
    return (
        f'<section class="sec wrap" data-sec="konsol">\n'
        f'  <div class="sec-h"><h2 class="h2">{h}</h2><span class="mono">{sub}</span></div>\n'
        f'  <div class="term" data-term>\n'
        f'    <div class="term-top" aria-hidden="true"><i></i><i></i><i></i><span>dasril@vm101 ~</span></div>\n'
        f'    <div class="term-out" role="log" aria-live="polite" aria-label="{outl}"><span class="ln dim">{hint}</span></div>\n'
        f'    <form class="term-in" autocomplete="off">\n'
        f'      <label for="tin-{lang}">$</label>\n'
        f'      <input id="tin-{lang}" type="text" name="cmd" spellcheck="false" autocapitalize="off" placeholder="{ph}" aria-label="{lab}">\n'
        f'    </form>\n'
        f'    <div class="tcmds">{btns}</div>\n'
        f'  </div>\n'
        f'</section>')

kontak_anchor = '</div></section><section class="sec wrap" data-sec="kontak">'
assert out.count(kontak_anchor) == 2
out = rep_first(out, kontak_anchor, '</div></section>' + terminal('id') + '<section class="sec wrap" data-sec="kontak">', 'terminal-id')
out = rep_first(out, kontak_anchor, '</div></section>' + terminal('en') + '<section class="sec wrap" data-sec="kontak">', 'terminal-en')

# ---------- 9. tombol salin email ----------
cvbtn_id = '<div class="cbox-acts">\n      <a class="btn" href="https://dasril.my.id/assets/cv/cv-dasril-2026-12.pdf">Unduh CV (PDF)</a>'
cvbtn_en = '<div class="cbox-acts">\n      <a class="btn" href="https://dasril.my.id/assets/cv/cv-dasril-2026-12.pdf">Download CV (PDF)</a>'
out = rep(out, cvbtn_id, '<div class="cbox-acts">\n      <button type="button" class="btn btn-ghost copy" data-copy="dasril.hasdar27@gmail.com" data-msg="Email disalin: dasril.hasdar27@gmail.com">Salin email</button>\n      <a class="btn" href="https://dasril.my.id/assets/cv/cv-dasril-2026-12.pdf">Unduh CV (PDF)</a>', 2, 'copy-btn id')
out = rep(out, cvbtn_en, '<div class="cbox-acts">\n      <button type="button" class="btn btn-ghost copy" data-copy="dasril.hasdar27@gmail.com" data-msg="Email copied: dasril.hasdar27@gmail.com">Copy email</button>\n      <a class="btn" href="https://dasril.my.id/assets/cv/cv-dasril-2026-12.pdf">Download CV (PDF)</a>', 2, 'copy-btn en')

# ---------- 10. PDF sertifikat -> relatif repo (pratinjau same-origin saat mockup disajikan dari root repo) ----------
n = out.count('https://dasril.my.id/assets/sertifikat/')
assert n == 24, n
out = out.replace('https://dasril.my.id/assets/sertifikat/', '../../assets/sertifikat/')
log.append(f'pdf relatif: {n}')

# ---------- 11. overlay: palette, dialog, toast, kursor ----------
overlay = '''<div class="ov" id="pal" hidden>
  <div class="ov-panel pal" role="dialog" aria-modal="true" aria-label="Command palette">
    <div class="pal-in">
      <span class="mono" aria-hidden="true">⌘K</span>
      <input id="pal-q" type="text" role="combobox" aria-expanded="true" aria-controls="pal-list" aria-autocomplete="list" aria-activedescendant="" autocomplete="off" spellcheck="false" placeholder="Cari bagian, proyek, sertifikat…">
      <kbd class="mono" aria-hidden="true">Esc</kbd>
    </div>
    <ul class="pal-list" id="pal-list" role="listbox" aria-label="Hasil pencarian"></ul>
    <p class="pal-empty" id="pal-empty" hidden></p>
    <div class="pal-foot" aria-hidden="true"><span>↑↓ pilih</span><span>Enter buka</span><span>Esc tutup</span></div>
  </div>
</div>
<div class="ov" id="dlg" hidden>
  <div class="ov-panel dlg" role="dialog" aria-modal="true" aria-labelledby="dlg-t" aria-describedby="dlg-meta">
    <div class="dlg-h">
      <div><h2 id="dlg-t"></h2><span class="mono" id="dlg-meta"></span></div>
      <button type="button" class="dlg-x" data-close aria-label="Tutup">✕</button>
    </div>
    <div class="dlg-b" id="dlg-b"></div>
  </div>
</div>
<div class="toast" id="toast" role="status" aria-live="polite" aria-atomic="true"></div>
<div id="cur" aria-hidden="true"></div>
<span class="sr" id="skl-note-live" aria-live="polite"></span>
'''
out = rep(out, '<div class="mockbar" role="group" aria-label="Lembar mockup">', overlay + '<div class="mockbar" role="group" aria-label="Lembar mockup">', 1, 'overlay')
out = rep(out, '<span class="mockbar-tag">mockup r2-3 / TERANG CAIR</span>', '<span class="mockbar-tag">mockup r2-3+ / TERANG CAIR+</span>', 1, 'mockbar tag')

# ---------- 12. router baru (menggantikan IIFE router r2-3) ----------
new_router = r'''(function(){
  var root = document.documentElement;
  var S = {view: root.getAttribute('data-view') || 'home', lang: root.getAttribute('data-lang') || 'id'};
  try {
    var q = new URLSearchParams(location.search);
    if (q.get('view') && ['home','proyek','cv'].indexOf(q.get('view')) >= 0) S.view = q.get('view');
    if (q.get('lang') === 'en') S.lang = 'en';
  } catch (e) {}
  var rm = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function url(){ return '?view=' + S.view + '&lang=' + S.lang + (location.hash || ''); }
  function paint(){
    root.setAttribute('data-view', S.view);
    root.setAttribute('data-lang', S.lang);
    root.lang = S.lang;
    document.querySelectorAll('.mockbar [data-v]').forEach(function(b){
      b.setAttribute('aria-pressed', String(b.getAttribute('data-v') === S.view));
    });
    document.querySelectorAll('.lang [data-lang]').forEach(function(b){
      b.setAttribute('aria-pressed', String(b.getAttribute('data-lang') === S.lang));
    });
    document.querySelectorAll('.nav [data-v]').forEach(function(a){
      var on = a.getAttribute('data-v') === S.view && !a.getAttribute('data-anchor');
      if (on) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current');
    });
    try { history.replaceState(null, '', url()); } catch (e) {}
    document.dispatchEvent(new CustomEvent('viewchange', {detail: {view: S.view, lang: S.lang}}));
  }
  function swap(fn){ if (document.startViewTransition && !rm) { document.startViewTransition(fn); } else fn(); }
  function clearHash(){ if (location.hash) { try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {} } }
  document.addEventListener('click', function(ev){
    var lang = ev.target.closest('.lang [data-lang]');
    if (lang) { S.lang = lang.getAttribute('data-lang'); clearHash(); swap(paint); return; }
    var btn = ev.target.closest('a[data-v],button[data-v]');
    if (!btn) return;
    if (btn.tagName === 'A') {
      var href = btn.getAttribute('href') || '';
      if (href.indexOf('http') === 0 || href.indexOf('mailto:') === 0) return;
      ev.preventDefault();
    }
    S.view = btn.getAttribute('data-v');
    clearHash();
    swap(paint);
    var anchor = btn.getAttribute('data-anchor');
    if (anchor) {
      var name = anchor.replace('#', '');
      requestAnimationFrame(function(){
        var el = document.querySelector('.page[data-v="' + S.view + '"][data-l="' + S.lang + '"] [data-sec="' + name + '"]');
        if (el) el.scrollIntoView({block: 'start'});
      });
    } else if (btn.closest('.nav') || btn.closest('.mockbar') || btn.closest('.brand')) {
      window.scrollTo(0, 0);
    }
  });
  window.__view = {
    get: function(){ return {view: S.view, lang: S.lang}; },
    go: function(view, lang, anchor, opts){
      opts = opts || {};
      var changed = false;
      if (view && view !== S.view) { S.view = view; changed = true; }
      if (lang && lang !== S.lang) { S.lang = lang; changed = true; }
      if (changed) { if (opts.push === false) paint(); else { clearHash(); swap(paint); } }
      if (anchor) {
        requestAnimationFrame(function(){ requestAnimationFrame(function(){
          var el = document.querySelector('.page[data-v="' + S.view + '"][data-l="' + S.lang + '"] [data-sec="' + anchor + '"]');
          if (el) el.scrollIntoView({block: 'start'});
        }); });
      } else if (!opts.keepScroll && (changed || opts.top)) {
        window.scrollTo(0, 0);
      }
    }
  };
  window.__mock = S;
  paint();
})();'''
pat = re.compile(r"\(function\(\)\{\n  var root = document\.documentElement;\n  var S = \{view: root\.getAttribute\('data-view'\) \|\| 'home'[\s\S]*?window\.__mock = S;\n\}\)\(\);")
m = pat.search(out)
assert m, 'router lama tidak ditemukan'
assert len(pat.findall(out)) == 1
out = out[:m.start()] + new_router + out[m.end():]
log.append('router replaced: 1')

# ---------- 15. favicon ----------
out = rep(out, '<meta name="color-scheme" content="light">',
          '<meta name="color-scheme" content="light">\n<link rel="icon" href="../../assets/favicon.svg">', 1, 'favicon')

# ---------- 16. shader: ripple klik + breathing ----------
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
    out = rep(out, old, new, n, 'shader: ' + old[:34])

# ---------- 14. vendor GSAP inline + plus.js sebelum </body> ----------
inject = (
    '\n<!-- GSAP 3.15.1 core + ScrollTrigger + SplitText, di-vendor dari assets/vendor/ (lisensi: https://gsap.com/standard-license). '
    'Diinline supaya mockup tetap satu berkas mandiri; saat implementasi cukup <script src="assets/vendor/...">. -->\n'
    '<script>\n' + vendor['gsap'] + '\n</script>\n<script>\n' + vendor['st'] + '\n</script>\n<script>\n' + vendor['split'] + '\n</script>\n'
    '<script>\n' + plusjs + '\n</script>\n'
)
out = rep(out, '</body>', inject + '</body>', 1, 'vendor+plus')

dst = MOCKUP / 'r2-3-plus.html'
dst.parent.mkdir(parents=True, exist_ok=True)
dst.write_text(out, encoding='utf-8')
print('OK', dst, len(out.encode('utf-8')), 'bytes')
for l in log:
    print('  ', l)
