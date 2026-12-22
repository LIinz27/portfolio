#!/usr/bin/env python3
"""Build docs/mockup/premium-5.html from premium-4.html (single structure) with
one semantic token set carrying two palettes: light = P1 Editorial Ivory,
dark = P4 Charcoal Ivory. Fonts (base64 WOFF2) are carried over untouched.
"""
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE / 'premium-4.html'
DST = HERE / 'premium-5.html'

s = SRC.read_text()

# ---------------------------------------------------------------- 1. rename
for a, b in [('--ink-2', '--fg-2'), ('--ink-3', '--muted'), ('--ink', '--fg'),
             ('--line-2', '--rule-2'), ('--line', '--rule')]:
    s = s.replace(a, b)

GRAIN = re.search(r'--grain:(url\("[^"]+"\));', s).group(1)

LIGHT = {
    'bg': '#F3EFE6', 'bg-2': '#ECE6D9', 'surface': '#E7E0D1',
    'fg': '#191612', 'fg-2': '#3F3A31', 'muted': '#5B5447',
    'rule': 'rgba(25,22,18,.16)', 'rule-2': 'rgba(25,22,18,.34)', 'stroke': '#6B6355',
    'accent': '#8E4F22', 'accent-strong': '#723C16', 'accent-ink': '#F8F3E9',
    'glow': 'rgba(190,124,64,.26)', 'glow-2': 'rgba(214,190,140,.38)',
    'grain-op': '.05',
}
DARK = {
    'bg': '#0C0B09', 'bg-2': '#12110E', 'surface': '#16140F',
    'fg': '#F3EDE1', 'fg-2': '#C5BCA9', 'muted': '#A79E8D',
    'rule': 'rgba(243,237,225,.10)', 'rule-2': 'rgba(243,237,225,.24)', 'stroke': '#8C8371',
    'accent': '#DCA96E', 'accent-strong': '#EBC38D', 'accent-ink': '#1B1206',
    'glow': 'rgba(220,169,110,.12)', 'glow-2': 'rgba(220,169,110,.05)',
    'grain-op': '.045',
}
ORDER = ['bg', 'bg-2', 'surface', 'fg', 'fg-2', 'muted', 'rule', 'rule-2', 'stroke',
         'accent', 'accent-strong', 'accent-ink', 'glow', 'glow-2', 'grain-op']


def decl(pal, ind):
    return ''.join(f'{ind}--{k}:{pal[k]};\n' for k in ORDER)


root_new = (
    ':root{\n'
    '  color-scheme: light;\n'
    + decl(LIGHT, '  ') +
    '  --grain:' + GRAIN + ';\n'
    '  --font-display:"Fraunces","Georgia",serif;\n'
    '  --font-sans:"Inter","DejaVu Sans",sans-serif;\n'
    '  --font-mono:"IBM Plex Mono","DejaVu Sans Mono",monospace;\n'
    '  --fs-1:.78rem;\n'
    '  --fs-2:.99rem;\n'
    '  --fs-3:1.14rem;\n'
    '  --fs-5:clamp(1.7rem,3vw,2.6rem);\n'
    '  --fs-6:clamp(2.8rem,7.6vw,7rem);\n'
    '  --lh-tight:.96;\n'
    '  --lh-normal:1.66;\n'
    '  --wrap:1200px;\n'
    '  --gap-col:clamp(28px,5vw,72px);\n'
    '  --ease:cubic-bezier(.16,1,.3,1);\n'
    '}\n'
    '/* Mode gelap = P4 Charcoal Ivory. Satu struktur, hanya nilai token berganti. */\n'
    '[data-theme="dark"]{\n'
    '  color-scheme: dark;\n'
    + decl(DARK, '  ') +
    '}\n'
    '/* Tanpa JS: ikut preferensi OS (terang bila tidak ada preferensi).\n'
    '   Dengan JS, data-theme dipasang di <head> sebelum paint, jadi blok ini\n'
    '   hanya berlaku saat skrip mati. Nilai gelap diulang karena CSS tidak bisa\n'
    '   memakai ulang deklarasi milik selector lain. */\n'
    '@media (prefers-color-scheme: dark){\n'
    '  :root:not([data-theme]){\n'
    '    color-scheme: dark;\n'
    + decl(DARK, '    ') +
    '  }\n'
    '}\n'
)

i = s.index(':root{')
j = s.index('}', i) + 1
s = s[:i] + root_new.rstrip('\n') + s[j:]

# ------------------------------------------------- 2. head: scheme + init
s = s.replace('<meta name="color-scheme" content="dark">',
              '<meta name="color-scheme" content="light dark">')
s = s.replace(
    "<script>document.documentElement.classList.add('js');</script>",
    "<script>document.documentElement.classList.add('js');"
    "/* pasang mode SEBELUM paint: localStorage > prefers-color-scheme > terang */"
    "(function(){try{var t=localStorage.getItem('premium-theme');"
    "if(t!=='light'&&t!=='dark'){t=window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}"
    "document.documentElement.setAttribute('data-theme',t);}catch(e){}})();</script>")

# ------------------------------------------------- 2b. informational graphics + control borders -> --stroke
s = s.replace('.topo rect,.topo circle{fill:var(--bg-2);stroke:var(--rule-2);stroke-width:1}',
              '.topo rect,.topo circle{fill:var(--surface);stroke:var(--stroke);stroke-width:1}')
s = s.replace('.lang{display:flex;align-items:center;border:1px solid var(--rule-2)}',
              '.lang{display:flex;align-items:center;border:1px solid var(--stroke)}')
s = s.replace('.contact-mail{display:inline-flex;align-items:center;min-height:44px;',
              '.contact-mail{display:inline-flex;align-items:center;min-height:44px;')
s = s.replace('letter-spacing:-.02em;border-bottom:1px solid var(--rule-2);transition:border-color .5s var(--ease),color .5s var(--ease)}',
              'letter-spacing:-.02em;border-bottom:1px solid var(--stroke);transition:border-color .5s var(--ease),color .5s var(--ease)}')

# ------------------------------------------------- 3. surface + grain
s = s.replace('.plate{border:1px solid var(--rule-2);background:var(--bg-2);',
              '.plate{border:1px solid var(--rule-2);background:var(--surface);')
s = s.replace('pointer-events:none;background-image:var(--grain);opacity:.045}',
              'pointer-events:none;background-image:var(--grain);opacity:var(--grain-op)}')

# ------------------------------------------------- 4. toggle CSS
toggle_css = '''
.theme-t{display:none;align-items:center;justify-content:center;min-width:44px;min-height:44px;border:1px solid var(--stroke);color:var(--muted);cursor:pointer;transition:color .4s var(--ease),border-color .4s var(--ease)}
html.js .theme-t{display:inline-flex}
.theme-t:hover{color:var(--fg);border-color:var(--fg)}
.theme-t .ti{display:block}
.theme-t .ti-sun{display:none}
[data-theme="dark"] .theme-t .ti-moon{display:none}
[data-theme="dark"] .theme-t .ti-sun{display:block}
/* ganti mode: transisi warna singkat (<=200ms), dimatikan reduced-motion di blok bawah */
html.theming,html.theming *,html.theming *::before,html.theming *::after{transition:background-color .18s var(--ease),color .18s var(--ease),border-color .18s var(--ease),fill .18s var(--ease),stroke .18s var(--ease),box-shadow .18s var(--ease)!important}
'''
anchor = '/* masthead */' if '/* masthead */' in s else '.hero{position:relative'
s = s.replace(anchor, toggle_css.strip('\n') + '\n\n' + anchor, 1)

# ------------------------------------------------- 5. reduced motion
s = s.replace('  .spot{display:none}\n}',
              '  .spot{display:none}\n  html.theming,html.theming *{transition:none!important}\n}')

# ------------------------------------------------- 6. toggle markup
markup = '''    <button class="theme-t" type="button" data-theme-btn aria-pressed="false" aria-label="Mode gelap" data-en-aria="Dark mode" title="Mode terang / gelap">
      <svg class="ti ti-sun" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.6v2.2M12 19.2v2.2M2.6 12h2.2M19.2 12h2.2M5.4 5.4l1.6 1.6M17 17l1.6 1.6M18.6 5.4 17 7M7 17l-1.6 1.6"/></svg>
      <svg class="ti ti-moon" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8 8 0 0 1 9.5 4a8.2 8.2 0 1 0 10.5 10.5Z"/></svg>
    </button>
  </div>
</header>'''
s = s.replace('  </div>\n</header>', markup, 1)

# ------------------------------------------------- 7. toggle JS
js = '''
  /* theme toggle: terang = P1 Editorial Ivory, gelap = P4 Charcoal Ivory */
  var tBtn=d.querySelector('[data-theme-btn]');
  function themeNow(){
    var t=html.getAttribute('data-theme');
    return t || (window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');
  }
  function syncTheme(){
    if(tBtn) tBtn.setAttribute('aria-pressed', String(themeNow()==='dark'));
  }
  if(tBtn){
    tBtn.addEventListener('click', function(){
      var next=themeNow()==='dark'?'light':'dark';
      html.classList.add('theming');
      html.setAttribute('data-theme', next);
      try{ localStorage.setItem('premium-theme', next); }catch(e){}
      syncTheme();
      window.setTimeout(function(){ html.classList.remove('theming'); }, 240);
    });
    syncTheme();
  }
'''
s = s.replace('})();\n</script>\n</body>', js + '})();\n</script>\n</body>', 1)

# ------------------------------------------------- 8. stamp
s = re.sub(r'/\* Hallmark · variant: premium-4[^*]*\*/',
           '/* Hallmark · variant: premium-5 dual mode (light = P1 Editorial Ivory, dark = P4 Charcoal Ivory) · genre: editorial · job: hire · nav: sticky bar, five anchors, language switch, theme toggle, reading progress · footer: colophon row · hero: serif name, framed topology figure beside · signature: one design, two rooms - ivory paper by day, charcoal by night, ember accent in both · material: CV dasril 2026-11, no photos, no stock · theme: semantic tokens, Fraunces + Inter + IBM Plex Mono · known: sloplint 41 --accent-ink ~ --bg is a name-based false pair (real button pair --accent/--accent-ink 5.77:1 light, 9.32:1 dark); sloplint 58 word count is CV copy, identical in P1 and P4 */',
           s, count=1)
s = re.sub(r'/\* Hallmark · pre-emit critique: [^*]*\*/',
           '/* Hallmark · pre-emit critique: P5 H5 E4 S5 R5 V4 · weakest: E, both palettes must clear 4.5:1 on the same components */',
           s, count=1)

# guard: every semantic token must be declared in root, [data-theme=dark] and the no-JS media block;
# a declaration missing its ';' silently swallows the ones after it (caught once: --grain ate the font tokens)
for k in ORDER:
    n = s.count('--' + k + ':')
    assert n >= 3, (k, n)
s = s.replace("sales team's operations", "sales team\u2019s operations").replace("project's public repos", "project\u2019s public repos")
DST.write_text(s)
print('wrote', DST, len(s.encode()), 'bytes')
