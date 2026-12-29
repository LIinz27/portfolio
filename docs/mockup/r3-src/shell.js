// shell.js — ganti view (Home/Proyek/CV), ganti bahasa ID/EN, hash, boot 3D + fallback.
// Keadaan 3D ditulis ke body[data-gl]: boot (awal/no-JS) · on · off · lost.
// off = prefers-reduced-motion, layar <= 760px, atau WebGL gagal; lost = webglcontextlost.
// r3+: ganti view/bahasa memakai View Transitions bila tersedia; hash #proyek-<slug> = dialog detail.
(function initShell() {
  const root = document.documentElement;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => Array.from(el.querySelectorAll(s));
  const VIEWS = ['home', 'proyek', 'cv'];
  const MSG = {
    reduced: {
      id: 'Mode diam: prefers-reduced-motion aktif — objek 3D diganti gambar statis.',
      en: 'Quiet mode: prefers-reduced-motion is on — the 3D object is replaced by a static drawing.',
    },
    small: {
      id: 'Layar kecil — objek 3D diganti gambar statis.',
      en: 'Small screen — the 3D object is replaced by a static drawing.',
    },
    nogl: {
      id: 'WebGL tidak tersedia — objek diganti gambar statis.',
      en: 'WebGL unavailable — object replaced by a static drawing.',
    },
    lost: {
      id: 'Konteks WebGL hilang — objek diganti gambar statis.',
      en: 'WebGL context lost — object replaced by a static drawing.',
    },
  };
  const BTN = {
    try: { id: 'Coba 3D', en: 'Try 3D' },
    reload: { id: 'Muat ulang', en: 'Reload' },
  };
  const body = document.body;
  const flag = $('.stage-flag');
  const flagMsg = flag ? $('.flag-msg', flag) : null;
  const flagBtn = flag ? $('button', flag) : null;
  const mqReduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const mqSmall = window.matchMedia('(max-width: 760px)');
  let gl = false;

  function canTrans() {
    return typeof document.startViewTransition === 'function' && !mqReduced.matches;
  }
  function trans(fn, kind) {
    if (!canTrans()) { fn(); return; }
    try {
      const t = document.startViewTransition(fn);
      if (t && t.finished && t.finished.catch) t.finished.catch(() => {});
    } catch (e) { fn(); }
  }

  function setGl(state, key, act) {
    body.dataset.gl = state;
    if (!flag) return;
    if (state === 'off' || state === 'lost') {
      flag.hidden = false;
      flag.dataset.act = act || 'try';
      const m = MSG[key] || MSG.nogl;
      flagMsg.innerHTML = '<span data-l="id">' + m.id + '</span><span data-l="en">' + m.en + '</span>';
      const b = BTN[act || 'try'];
      flagBtn.innerHTML = '<span data-l="id">' + b.id + '</span><span data-l="en">' + b.en + '</span>';
    } else {
      flag.hidden = true;
    }
  }

  async function boot3d(force) {
    if (root.dataset.view !== 'home' || gl) return;
    if (!force) {
      if (mqReduced.matches) { setGl('off', 'reduced'); return; }
      if (mqSmall.matches) { setGl('off', 'small'); return; }
    }
    let ok = false;
    try {
      // Three.js baru diunduh di sini; fallback tidak pernah memanggil loadThree().
      await loadThree();
      if (root.dataset.view !== 'home' || gl) return;
      ok = typeof bootScene === 'function' ? bootScene() : false;
    } catch (err) {
      ok = false;
    }
    if (ok) { gl = true; setGl('on'); }
    else { setGl('off', 'nogl'); }
  }

  function stop3d() {
    if (gl) { try { disposeScene(); } catch (err) { /* noop */ } gl = false; }
    if (body.dataset.gl === 'on') body.dataset.gl = 'boot';
  }

  function parseHash() {
    const raw = (location.hash || '').replace(/^#/, '');
    if (raw.indexOf('proyek-') === 0) return { view: 'proyek', proj: raw.slice(7) };
    if (VIEWS.includes(raw)) return { view: raw, proj: null };
    return { view: null, proj: null, anchor: raw };
  }

  function paintView(v) {
    root.dataset.view = v;
    $$('.nav-a').forEach((a) => {
      if (a.dataset.v === v) a.setAttribute('aria-current', 'true');
      else a.removeAttribute('aria-current');
    });
    if (v === 'home') { boot3d(); }
    else { stop3d(); }
  }

  function setView(v, opts) {
    opts = opts || {};
    if (!VIEWS.includes(v)) v = 'home';
    const proj = opts.proj || null;
    if (opts.transition) trans(() => paintView(v), 'view'); else paintView(v);
    if (opts.scroll !== false) window.scrollTo(0, 0);
    document.dispatchEvent(new CustomEvent('r3:view', { detail: { view: v, proj: proj } }));
  }

  function setLang(l, opts) {
    opts = opts || {};
    l = l === 'en' ? 'en' : 'id';
    const apply = () => {
      root.dataset.lang = l;
      root.lang = l;
      $$('.lang button').forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.lang === l)));
    };
    if (opts.transition) trans(apply, 'lang'); else apply();
    if (opts.transition) document.dispatchEvent(new CustomEvent('r3:lang', { detail: { lang: l } }));
  }

  function toast(msg) {
    const t = $('.toast');
    if (!t) return;
    t.textContent = msg;
    t.classList.add('is-on');
    clearTimeout(toast._t);
    toast._t = setTimeout(() => t.classList.remove('is-on'), 1900);
  }

  document.addEventListener('click', (e) => {
    const langBtn = e.target.closest('.lang button');
    if (langBtn) { if (langBtn.dataset.lang !== root.dataset.lang) setLang(langBtn.dataset.lang, { transition: true }); return; }
    const nav = e.target.closest('a[data-v]');
    if (nav) {
      e.preventDefault();
      const v = nav.dataset.v;
      if (location.hash !== '#' + v) history.replaceState(null, '', '#' + v);
      setView(v, { transition: true });
      return;
    }
    const copy = e.target.closest('.copy[data-copy]');
    if (copy) {
      const txt = copy.dataset.copy;
      const done = () => toast(copy.dataset.msg || txt);
      if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(done, done);
      else done();
    }
  });

  window.addEventListener('hashchange', () => {
    const st = parseHash();
    if (st.view) { if (root.dataset.view !== st.view || st.proj) setView(st.view, { proj: st.proj, transition: true, scroll: st.proj ? false : undefined }); }
    else if (st.anchor) document.dispatchEvent(new CustomEvent('r3:hash', { detail: { anchor: st.anchor } }));
  });

  const canvas = $('#gl');
  if (canvas) {
    canvas.addEventListener('webglcontextlost', (e) => {
      e.preventDefault();
      if (gl) { try { disposeScene(); } catch (err) { /* noop */ } gl = false; }
      setGl('lost', 'lost', 'reload');
      toast('Konteks WebGL hilang / WebGL context lost');
    }, false);
    canvas.addEventListener('webglcontextrestored', () => {
      if (root.dataset.view === 'home') boot3d(true);
    });
  }

  if (flagBtn) {
    flagBtn.addEventListener('click', () => {
      if (flag.dataset.act === 'reload') { location.reload(); return; }
      setGl('boot');
      boot3d(true);
    });
  }

  const onMq = () => {
    if (root.dataset.view !== 'home') return;
    if (mqReduced.matches || mqSmall.matches) {
      const key = mqReduced.matches ? 'reduced' : 'small';
      if (gl) { try { disposeScene(); } catch (err) { /* noop */ } gl = false; }
      setGl('off', key);
    } else {
      boot3d();
    }
  };
  if (mqReduced.addEventListener) { mqReduced.addEventListener('change', onMq); mqSmall.addEventListener('change', onMq); }

  window.__r3Shell = {
    go: (v) => { if (location.hash !== '#' + v) history.replaceState(null, '', '#' + v); setView(v, { transition: true }); },
    setLang: (l) => setLang(l, { transition: true }),
    toast,
  };

  setLang(root.dataset.lang);
  const st0 = parseHash();
  setView(st0.view || 'home', { scroll: false, proj: st0.proj });
})();
