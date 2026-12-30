/* ==========================================================================
   r5-3 · KALIBER — app (tanpa library; rAF + SVG + CSS)
   Jam berdetak sinkron waktu nyata · gear train saat gulir · mahkota = gulir
   ========================================================================== */
(function () {
  'use strict';
  var d = document, root = d.documentElement;
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };
  var raf = window.requestAnimationFrame.bind(window);
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)');
  var FINE = window.matchMedia('(pointer: fine)');
  var NONE = window.matchMedia('(pointer: none)');
  function fine() { return FINE.matches || NONE.matches; }
  function calm() { return RM.matches; }
  function clamp(v, a, b) { return v < a ? a : v > b ? b : v; }
  function hist(u, push) {
    try {
      if (push && history.pushState) history.pushState(null, '', u);
      else if (history.replaceState) history.replaceState(null, '', u);
    } catch (e) {}
  }
  function pad2(n) { return (n < 10 ? '0' : '') + n; }
  var DATA = JSON.parse(($('#jdata') || { textContent: '{}' }).textContent);
  var META = JSON.parse(($('#mdata') || { textContent: '{}' }).textContent);
  var URLS = META.pair || {
    home: { id: '/', en: '/en/' },
    proyek: { id: '/proyek/', en: '/en/projects/' },
    cv: { id: '/cv/', en: '/en/cv/' }
  };
  var S = { view: root.getAttribute('data-view') || 'home', lang: root.lang || 'id', filter: 'all', skill: null };

  /* ------------------------------------------------------------ split text */
  function splitOne(el) {
    /* kumpulkan kata + kelas (em dipertahankan sebagai .em) */
    var toks = [];
    (function walk(node, cls) {
      var n;
      for (n = node.firstChild; n; n = n.nextSibling) {
        if (n.nodeType === 3) {
          var t = n.textContent.replace(/\s+/g, ' ').trim();
          if (t) t.split(' ').forEach(function (w) { if (w) toks.push({ w: w, c: cls }); });
        } else if (n.nodeType === 1) {
          walk(n, n.tagName === 'EM' ? 'em' : cls);
        }
      }
    })(el, '');
    el.textContent = '';
    toks.forEach(function (tk, i) {
      var wrap = d.createElement('span'); wrap.className = 'w';
      var inner = d.createElement('span'); inner.className = 'wi' + (tk.c ? ' ' + tk.c : '');
      inner.style.setProperty('--d', (i * 42) + 'ms');
      inner.textContent = tk.w; wrap.appendChild(inner); el.appendChild(wrap);
      el.appendChild(d.createTextNode(' '));
    });
  }
  function split(el) {
    if (el.dataset.spl) return;
    el.dataset.spl = '1';
    var parts = $$('[data-l]', el);
    if (parts.length) parts.forEach(splitOne); else splitOne(el);
  }

  /* ------------------------------------------------------------ reveal + count */
  var PEND = [];
  function collect(scope) {
    $$('.rv,.rule,.split', scope || d).forEach(function (el) {
      if (el.dataset.pend) return;
      el.dataset.pend = '1';
      if (el.classList.contains('split')) split(el);
      PEND.push(el);
    });
  }
  function revIn() {
    var vh = window.innerHeight || 800;
    for (var i = PEND.length - 1; i >= 0; i--) {
      var el = PEND[i];
      if (!el.isConnected || el.closest('[hidden]')) continue;
      var r = el.getBoundingClientRect();
      if (r.top < vh * 0.92 || r.bottom < 0) {
        el.classList.add('in');
        PEND.splice(i, 1);
      }
    }
    $$('.cnt').forEach(function (el) {
      if (el.dataset.done) return;
      var r = el.getBoundingClientRect();
      if (r.top < vh * 0.95 && r.bottom > 0) cntRun(el);
    });
  }
  function cntRun(el) {
    if (el.dataset.done) return;
    var to = parseFloat(el.dataset.cnt), dec = parseInt(el.dataset.dec || '0', 10),
      suf = el.dataset.suf || '', pre = el.dataset.pre || '';
    el.dataset.done = '1';
    if (calm()) { el.textContent = pre + to.toFixed(dec) + suf; return; }
    var t0 = 0, dur = 980;
    function step(t) {
      if (!t0) t0 = t;
      var k = clamp((t - t0) / dur, 0, 1), e = 1 - Math.pow(1 - k, 3);
      el.textContent = pre + (to * e).toFixed(dec) + suf;
      if (k < 1) raf(step);
    }
    raf(step);
  }

  /* ------------------------------------------------------------ veil + view */
  function veil(mid) {
    var v = $('#veil');
    if (!v || calm()) { mid(); return; }
    v.style.display = 'flex';
    v.style.transition = 'none';
    v.style.transform = 'translateY(-101%)';
    void v.offsetWidth;
    v.style.transition = 'transform 160ms cubic-bezier(.6,.04,.85,.44)';
    v.style.transform = 'translateY(0%)';
    setTimeout(function () {
      mid();
      v.style.transition = 'transform 180ms cubic-bezier(.22,1,.36,1)';
      v.style.transform = 'translateY(101%)';
      setTimeout(function () { v.style.display = 'none'; }, 190);
    }, 162);
  }
  function markNav() {
    $$('.nav a').forEach(function (a) {
      if (a.dataset.view === S.view) a.setAttribute('aria-current', 'true');
      else a.removeAttribute('aria-current');
    });
  }
  function langAttrs() {
    var en = S.lang === 'en';
    $$('[data-ai]').forEach(function (el) { el.setAttribute('aria-label', en ? (el.dataset.ae || el.dataset.ai) : el.dataset.ai); });
    $$('[data-pi]').forEach(function (el) { el.setAttribute('placeholder', en ? (el.dataset.pe || el.dataset.pi) : el.dataset.pi); });
  }
  function urlNow() { return (URLS[S.view] || {})[S.lang] || '/'; }
  function langBtnState() {
    $$('.langbtn').forEach(function (b) {
      var on = b.dataset.lang === S.lang;
      if (b.hasAttribute('aria-pressed')) b.setAttribute('aria-pressed', on ? 'true' : 'false');
      if (b.tagName === 'A') {
        if (on) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
        b.setAttribute('href', (URLS[S.view] || {})[b.dataset.lang] || '/');
      }
    });
  }
  function syncHead() {
    var m = META.v && META.v[S.view] && META.v[S.view][S.lang];
    if (!m) return;
    var pair = URLS[S.view] || {}, origin = META.origin || '';
    d.title = m.t;
    var md = $('meta[name="description"]'); if (md) md.setAttribute('content', m.d);
    var c = $('link[rel="canonical"]'); if (c) c.setAttribute('href', origin + m.p);
    $$('link[rel="alternate"]').forEach(function (l) {
      var hl = l.getAttribute('hreflang'), to = hl === 'x-default' ? pair.id : pair[hl];
      if (to) l.setAttribute('href', origin + to);
    });
    var q = function (sel, attr, val) { var el = $(sel); if (el) el.setAttribute(attr, val); };
    q('meta[property="og:url"]', 'content', origin + m.p);
    q('meta[property="og:title"]', 'content', m.t);
    q('meta[property="og:description"]', 'content', m.d);
    q('meta[property="og:locale"]', 'content', S.lang === 'en' ? 'en_US' : 'id_ID');
    q('meta[property="og:locale:alternate"]', 'content', S.lang === 'en' ? 'id_ID' : 'en_US');
    $$('.nav a').forEach(function (a) { a.setAttribute('href', (URLS[a.dataset.view] || {})[S.lang] || '/'); });
    var br = $('#brand'); if (br) br.setAttribute('href', URLS.home[S.lang]);
    var gcv = $('[data-goto="cv"]'); if (gcv) gcv.setAttribute('href', URLS.cv[S.lang]);
    langBtnState();
  }
  function showView() {
    $$('.view').forEach(function (el) { el.hidden = el.dataset.view !== S.view; });
    markNav();
    syncHead();
    raf(function () { revIn(); });
    setTimeout(revIn, 90); setTimeout(revIn, 320); setTimeout(revIn, 640);
  }
  function goView(v, noScroll) {
    if (!URLS[v]) return;
    if (v === S.view) { if (!noScroll) window.scrollTo(0, 0); return; }
    S.view = v;
    veil(function () {
      showView();
      if (!noScroll) window.scrollTo(0, 0);
      hist(urlNow(), true);
      if (!noScroll) requestAnimationFrame(function () { scrollFx(); });
    });
  }
  function setLang(l) {
    if (l === S.lang) return;
    S.lang = l;
    veil(function () {
      root.lang = l;
      syncHead();
      langAttrs();
      applyFilter(S.filter, true);
      skillStatus(S.skill);
      hist(urlNow(), true);
      revIn();
    });
  }
  function stateFromPath() {
    var p = location.pathname;
    for (var v in URLS) {
      if (!Object.prototype.hasOwnProperty.call(URLS, v)) continue;
      if (URLS[v].id === p) return { view: v, lang: 'id' };
      if (URLS[v].en === p) return { view: v, lang: 'en' };
    }
    return null;
  }
  function popRoute() {
    var st = stateFromPath(); if (!st) return;
    S.view = st.view; S.lang = st.lang; root.lang = st.lang;
    showView(); langAttrs(); applyFilter(S.filter, true); skillStatus(S.skill);
    window.scrollTo(0, 0); scrollFx();
  }

  /* ------------------------------------------------------------ toast + copy */
  var toastT = 0;
  function toast(msg) {
    var tt = $('#toast');
    if (!tt) return;
    tt.textContent = msg;
    tt.classList.add('on');
    clearTimeout(toastT);
    toastT = setTimeout(function () { tt.classList.remove('on'); }, 4200);
  }
  function copyText(txt, msg, btn) {
    function done() {
      toast(msg);
      if (btn && btn.classList.contains('copybtn')) {
        btn.classList.add('is-on');
        setTimeout(function () { btn.classList.remove('is-on'); }, 1800);
      }
    }
    function fallback() {
      try {
        var ta = d.createElement('textarea'); ta.value = txt; ta.setAttribute('readonly', '');
        ta.style.cssText = 'position:fixed;left:-9999px;top:0'; d.body.appendChild(ta); ta.select();
        d.execCommand('copy'); d.body.removeChild(ta); done();
      } catch (e) { toast(txt); }
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(txt).then(done, fallback);
    } else fallback();
  }

  /* ------------------------------------------------------------ dial clock */
  var CK = { hr: null, mn: null, sc: null, esc: null, fk: null, clk: null, dapt: null, sec: -1, tz: null, tzd: null, day: '', tm: { h: 0, m: 0, s: 0 } };
  function readTZ() {
    try {
      if (!CK.tz) CK.tz = new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Makassar', hour: '2-digit', minute: '2-digit', second: '2-digit', hourCycle: 'h23' });
      if (!CK.tzd) CK.tzd = new Intl.DateTimeFormat('en-GB', { timeZone: 'Asia/Makassar', day: '2-digit' });
      var p = {};
      CK.tz.formatToParts(new Date()).forEach(function (x) { p[x.type] = x.value; });
      CK.tm.h = parseInt(p.hour, 10) % 24; CK.tm.m = parseInt(p.minute, 10); CK.tm.s = parseInt(p.second, 10);
      var q = {};
      CK.tzd.formatToParts(new Date()).forEach(function (x) { q[x.type] = x.value; });
      CK.day = q.day;
    } catch (e) {
      var n = new Date(); CK.tm = { h: n.getHours(), m: n.getMinutes(), s: n.getSeconds() }; CK.day = pad2(n.getDate());
    }
  }
  function paintClock() {
    if (!CK.sc) return;
    var t = CK.tm, secA = t.s * 6, minA = (t.m + t.s / 60) * 6, hrA = ((t.h % 12) + t.m / 60 + t.s / 3600) * 30;
    var beats = Math.floor(Date.now() / 125); /* 8 beat/detik = 28 800 A/h */
    CK.sc.setAttribute('transform', 'rotate(' + secA.toFixed(1) + ' 236 230)');
    CK.mn.setAttribute('transform', 'rotate(' + minA.toFixed(2) + ' 236 230)');
    CK.hr.setAttribute('transform', 'rotate(' + hrA.toFixed(2) + ' 236 230)');
    if (CK.esc) CK.esc.setAttribute('transform', 'rotate(' + ((beats % 30) * 12) + ' 236 382)');
    if (CK.fk) CK.fk.setAttribute('transform', 'rotate(' + ((beats % 2) ? 7 : -7) + ' 236 356)');
  }
  function clockStep() {
    var nowSec = Math.floor(Date.now() / 1000);
    if (nowSec !== CK.sec) {
      CK.sec = nowSec;
      readTZ();
      if (CK.clk) CK.clk.textContent = pad2(CK.tm.h) + ':' + pad2(CK.tm.m) + ':' + pad2(CK.tm.s);
      if (CK.dapt) CK.dapt.textContent = CK.day;
    }
    paintClock();
    raf(clockStep);
  }
  function clockInit() {
    CK.hr = $('#hHour'); CK.mn = $('#hMin'); CK.sc = $('#hSec'); CK.esc = $('#escW'); CK.fk = $('#fork');
    CK.clk = $('#clk'); CK.dapt = $('#dateApt');
    if (!CK.sc) return;
    readTZ();
    if (CK.clk) CK.clk.textContent = pad2(CK.tm.h) + ':' + pad2(CK.tm.m) + ':' + pad2(CK.tm.s);
    if (CK.dapt) CK.dapt.textContent = CK.day;
    paintClock();
    if (!calm()) clockStep();
    if (d.addEventListener) d.addEventListener('visibilitychange', function () { if (!d.hidden) { readTZ(); paintClock(); } });
  }

  /* ------------------------------------------------------------ scroll: progress, crown, gear rail, reserve, movement */
  var RG = [], PR = null, RS = null, RB = null, RMINI = null, RAPT = null, CRB = null, crownStop = null;
  var queued = false;
  function scrollFx() {
    queued = false;
    var vh = window.innerHeight || 800, y = window.scrollY || 0;
    var max = Math.max(1, d.documentElement.scrollHeight - vh);
    var pr = clamp(y / max, 0, 1);
    if (PR) PR.style.transform = 'scaleX(' + pr.toFixed(4) + ')';
    if (CRB) CRB.style.setProperty('--cr', (pr * 1080).toFixed(1) + 'deg');
    if (RG[0]) {
      RG[0].setAttribute('transform', 'rotate(' + (pr * 360).toFixed(1) + ' 24 46)');
      RG[1].setAttribute('transform', 'rotate(' + (-pr * 540).toFixed(1) + ' 24 112)');
      RG[2].setAttribute('transform', 'rotate(' + (pr * 720).toFixed(1) + ' 24 170)');
    }
    var pct = Math.round(pr * 100);
    if (RMINI) RMINI.textContent = 'R\u00c9S ' + pct + '%';
    if (RS !== null) { if (RS.textContent !== String(pct)) RS.textContent = pct; }
    if (RB) RB.style.setProperty('--p', pct);
    if (RAPT) RAPT.textContent = pct + '%';
    revIn();
    mvFx();
  }
  function onScroll() { if (!queued) { queued = true; raf(scrollFx); } }

  /* ------------------------------------------------------------ exploded movement */
  var MV = { on: false, sec: null, a: null, b: null, gears: [], xps: [] };
  function sm(k) { k = clamp(k, 0, 1); return k * k * (3 - 2 * k); }
  function mvApply(p) {
    var la = sm(p / 0.42), lb = sm((p - 0.50) / 0.42);
    if (MV.a) MV.a.setAttribute('transform', 'translate(' + (-18 * la).toFixed(1) + ' ' + (-58 * la).toFixed(1) + ') rotate(' + (-2.4 * la).toFixed(2) + ' 198 113)');
    if (MV.b) MV.b.setAttribute('transform', 'translate(' + (20 * lb).toFixed(1) + ' ' + (-52 * lb).toFixed(1) + ') rotate(' + (2.2 * lb).toFixed(2) + ' 343 387)');
    MV.gears.forEach(function (g, i) {
      var a = p * 300 * (i % 2 ? -1 : 1) * (0.6 + i * 0.18);
      g.setAttribute('transform', 'rotate(' + a.toFixed(1) + ' ' + g.dataset.cx + ' ' + g.dataset.cy + ')');
    });
    var act = p >= 0.50 ? 1 : 0;
    MV.xps.forEach(function (x, i) {
      x.classList.toggle('is-on', p > 0.05 && i === act);
      x.classList.toggle('is-dim', p > 0.05 && i !== act);
    });
  }
  function mvStatic() {
    if (MV.a) MV.a.setAttribute('transform', 'translate(-18 -58) rotate(-2.4 198 113)');
    if (MV.b) MV.b.setAttribute('transform', 'translate(20 -52) rotate(2.2 343 387)');
    MV.xps.forEach(function (x) { x.classList.add('is-on'); x.classList.remove('is-dim'); });
  }
  function mvFx() {
    if (!MV.on || !MV.sec) return;
    var vh = window.innerHeight || 800, r = MV.sec.getBoundingClientRect();
    var p = clamp((vh * 0.6 - r.top) / Math.max(1, r.height - vh * 0.4), 0, 1);
    mvApply(p);
  }
  function mvSetup() {
    MV.sec = $('#mvSec'); if (!MV.sec) return;
    MV.a = $('#mvA'); MV.b = $('#mvB');
    MV.gears = $$('.mv-g', MV.sec);
    MV.xps = $$('.xp', MV.sec);
    MV.on = window.innerWidth > 980 && !calm();
    if (!MV.on) mvStatic();
  }

  /* ------------------------------------------------------------ crown wind */
  function initCrown() {
    var cb = $('#crownBtn'); if (!cb) return;
    var drag = false, lastY = 0, vel = 0, iraf = 0;
    function by(px) { window.scrollBy({ top: px, left: 0, behavior: 'instant' }); }
    cb.addEventListener('pointerdown', function (e) {
      if (e.button && e.button !== 0) return;
      drag = true; lastY = e.clientY; vel = 0;
      if (iraf) { cancelAnimationFrame(iraf); iraf = 0; }
      try { cb.setPointerCapture(e.pointerId); } catch (_) {}
      e.preventDefault();
    });
    cb.addEventListener('pointermove', function (e) {
      if (!drag) return;
      var dy = e.clientY - lastY; lastY = e.clientY;
      var px = clamp(dy * 1.35, -160, 160);
      if (!px) return;
      by(px);
      vel = px;
    });
    function rel(e) {
      if (!drag) return;
      drag = false;
      try { cb.releasePointerCapture(e.pointerId); } catch (_) {}
      if (calm()) return;
      var v = clamp(vel, -90, 90);
      function step() {
        v *= 0.92;
        if (Math.abs(v) < 0.5) { iraf = 0; return; }
        by(v);
        iraf = raf(step);
      }
      if (Math.abs(v) > 1) iraf = raf(step);
    }
    cb.addEventListener('pointerup', rel);
    cb.addEventListener('pointercancel', rel);
    crownStop = function () { if (iraf) { cancelAnimationFrame(iraf); iraf = 0; } };
    cb.addEventListener('keydown', function (e) {
      var k = e.key, doc = d.documentElement, max = Math.max(1, doc.scrollHeight - innerHeight);
      var beh = calm() ? 'auto' : 'smooth';
      if (crownStop) crownStop();
      if (k === 'ArrowDown') { e.preventDefault(); window.scrollTo({ top: clamp(window.scrollY + doc.scrollHeight * 0.1, 0, max), behavior: beh }); }
      else if (k === 'ArrowUp') { e.preventDefault(); window.scrollTo({ top: clamp(window.scrollY - doc.scrollHeight * 0.1, 0, max), behavior: beh }); }
      else if (k === 'Home') { e.preventDefault(); window.scrollTo({ top: 0, behavior: beh }); }
      else if (k === 'End') { e.preventDefault(); window.scrollTo({ top: max, behavior: beh }); }
    });
  }

  /* ------------------------------------------------------------ loupe (cursor-follow preview) */
  var LP = { el: null, x: 0, y: 0, tx: 0, ty: 0, on: false, raf: 0, hideT: 0 };
  function lpHTML(i) {
    var p = DATA.projects[i], L = S.lang;
    return '<div class="lp-in"><p class="lp-k">N\u00b0 ' + p.no + ' \u00b7 ' + p.year + '</p>' +
      '<p class="lp-c">' + p.comp[L] + '</p>' +
      '<p class="lp-t">' + p.t[L] + '</p>' +
      '<p class="lp-h">' + (L === 'id' ? 'Klik untuk membuka lembar' : 'Click to open the sheet') + ' \u2192</p></div>';
  }
  function lpShow(i, ev) {
    if (!LP.el || !fine() || window.innerWidth <= 980 || calm()) return;
    LP.el.innerHTML = lpHTML(i);
    LP.el.classList.add('on');
    LP.on = true;
    clearTimeout(LP.hideT);
    LP.tx = ev.clientX + 28; LP.ty = ev.clientY + 22;
    if (!LP.raf) {
      LP.x = LP.tx; LP.y = LP.ty;
      LP.raf = raf(function loop() {
        LP.x += (LP.tx - LP.x) * 0.2; LP.y += (LP.ty - LP.y) * 0.2;
        var x = clamp(LP.x, 8, window.innerWidth - 244), y = clamp(LP.y, 82, window.innerHeight - 244);
        LP.el.style.transform = 'translate3d(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px,0)';
        if (LP.on) LP.raf = raf(loop); else LP.raf = 0;
      });
    }
  }
  function lpMove(ev) { if (!LP.on) return; LP.tx = ev.clientX + 28; LP.ty = ev.clientY + 22; }
  function lpHide() {
    if (!LP.el) return;
    LP.on = false;
    clearTimeout(LP.hideT);
    LP.hideT = setTimeout(function () { LP.el.classList.remove('on'); }, 60);
  }

  /* ------------------------------------------------------------ hover physics */
  function pop(el) {
    var st = { y: 0, s: 1, ty: 0, ts: 1, vy: 0, vs: 0, raf: 0, k: 0.16, dp: 0.74 };
    function step() {
      st.vy += (st.ty - st.y) * st.k; st.vy *= st.dp; st.y += st.vy;
      st.vs += (st.ts - st.s) * st.k; st.vs *= st.dp; st.s += st.vs;
      var busy = Math.abs(st.ty - st.y) > 0.02 || Math.abs(st.vy) > 0.02 || Math.abs(st.ts - st.s) > 0.003 || Math.abs(st.vs) > 0.003;
      el.style.transform = 'translateY(' + st.y.toFixed(2) + 'px) scale(' + st.s.toFixed(4) + ')';
      if (busy) st.raf = raf(step); else { st.raf = 0; if (st.ts === 1) el.style.transform = ''; }
    }
    el.addEventListener('pointerenter', function () {
      if (!fine() || calm()) return;
      st.k = 0.2; st.dp = 0.66; st.ty = -3; st.ts = 1.012;
      if (!st.raf) st.raf = raf(step);
    });
    el.addEventListener('pointerleave', function () {
      if (!fine() || calm()) return;
      st.k = 0.09; st.dp = 0.84; st.ty = 0; st.ts = 1;
      if (!st.raf) st.raf = raf(step);
    });
  }

  /* ------------------------------------------------------------ filter + skill */
  function applyFilter(cat, silent) {
    S.filter = cat;
    $$('.fchip').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.cat === cat ? 'true' : 'false'); });
    var n = 0;
    $$('[data-cats]').forEach(function (el) {
      var show = cat === 'all' || el.dataset.cats.split(',').indexOf(cat) >= 0;
      el.hidden = !show;
      if (show && el.classList.contains('pcard')) n++;
    });
    var label = DATA.filters[cat] ? DATA.filters[cat][S.lang] : cat;
    $$('.flt-status').forEach(function (el) {
      el.textContent = S.lang === 'id' ? (n + ' komplikasi ditampilkan \u00b7 filter ' + label) : (n + ' complications shown \u00b7 filter ' + label);
    });
    if (!silent) clearSkill();
  }
  function clearSkill() {
    S.skill = null;
    $$('.chip').forEach(function (c) { c.setAttribute('aria-pressed', 'false'); });
    $$('.pcard,.prow,.xp').forEach(function (el) { el.classList.remove('is-rel', 'is-dim'); });
    $$('.jwl,.jwl-r').forEach(function (j) { j.classList.remove('is-on'); });
    skillStatus(null);
  }
  function skillStatus(key) {
    var st = $('#skillStat'); if (!st) return;
    if (!key) {
      st.innerHTML = '<i class="dot" aria-hidden="true"></i><span>' +
        (S.lang === 'id' ? 'Pilih satu rubis untuk menyorot komplikasi &amp; jembatan yang memakainya'
          : 'Pick a ruby to highlight the complications &amp; bridges that use it') + '</span>';
      return;
    }
    var m = DATA.skillmap[key] || { p: [], j: [] };
    st.innerHTML = '<i class="dot" aria-hidden="true"></i><span><b>' + m.p.length + '</b> ' +
      (S.lang === 'id' ? 'komplikasi' : 'complications') + ' \u00b7 <b>' + m.j.length + '</b> ' +
      (S.lang === 'id' ? 'jembatan disorot' : 'bridges highlighted') + '</span>';
  }
  function setSkill(key) {
    if (S.skill === key) { clearSkill(); return; }
    if (S.filter !== 'all') applyFilter('all', true);
    S.skill = key;
    $$('.chip').forEach(function (c) { c.setAttribute('aria-pressed', c.dataset.skill === key ? 'true' : 'false'); });
    var m = DATA.skillmap[key] || { p: [], j: [] };
    $$('.pcard,.prow').forEach(function (el) {
      var hit = m.p.indexOf(el.dataset.slug) >= 0;
      el.classList.toggle('is-rel', hit); el.classList.toggle('is-dim', !hit);
    });
    $$('.xp').forEach(function (el) {
      var hit = m.j.indexOf(parseInt(el.dataset.job, 10)) >= 0;
      el.classList.toggle('is-rel', hit); if (!hit) el.classList.remove('is-dim');
    });
    $$('.jwl,.jwl-r').forEach(function (j) { j.classList.toggle('is-on', j.dataset.skill === key); });
    skillStatus(key);
  }

  /* ------------------------------------------------------------ dialogs */
  var MODAL = { open: false, kind: null, last: null };
  function focusables(box) {
    return $$('a[href],button:not([disabled]),input,iframe,[tabindex]:not([tabindex="-1"])', box)
      .filter(function (el) { return el.offsetParent !== null || el.tagName === 'IFRAME'; });
  }
  function modalOpen(box) {
    var ovl = $('#ovl');
    ovl.hidden = false;
    d.body.classList.add('no-scroll');
    var page = $('#page'); if (page) page.inert = true;
    MODAL.open = true;
    setTimeout(function () { var f = focusables(box)[0] || box; f.focus(); }, 10);
  }
  function modalClose() {
    if (!MODAL.open) return;
    MODAL.open = false;
    $('#ovl').hidden = true;
    d.body.classList.remove('no-scroll');
    var page = $('#page'); if (page) page.inert = false;
    hist(location.pathname + location.search);
    if (MODAL.last && MODAL.last.focus) { try { MODAL.last.focus(); } catch (e) {} }
  }
  function openProj(slug, trigger) {
    var idx = -1;
    DATA.projects.forEach(function (p, i) { if (p.slug === slug) idx = i; });
    if (idx < 0) return;
    var p = DATA.projects[idx], L = S.lang;
    $('#dlg-body').innerHTML =
      '<p class="d-k">N\u00b0 ' + p.no + ' \u00b7 ' + p.comp[L] + ' \u00b7 ' + p.year + ' \u00b7 ' + p.stack + '</p>' +
      '<h2 class="d-t" id="dlg-t">' + p.t[L] + '</h2>' +
      '<p class="d-r">' + p.r[L] + '</p>' +
      '<p class="d-p">' + p.l[L] + '</p>' +
      '<div class="d-cta">' +
      '<a class="btn btn-pri" href="' + p.repo + '" target="_blank" rel="noopener">' + (L === 'id' ? 'Buka repo' : 'Open repo') + ' <span class="arr up" aria-hidden="true">\u2197</span></a>' +
      '<button class="btn" type="button" data-copy="' + location.href.split('#')[0] + '#proyek-' + p.slug + '" data-copymsg="' + (L === 'id' ? 'Tautan lembar disalin' : 'Sheet link copied') + '">' + (L === 'id' ? 'Salin tautan' : 'Copy link') + '</button>' +
      '</div>' +
      '<p class="d-f"><span class="mono">' + p.repo.replace('https://', '') + '</span></p>';
    var dlg = $('#ovl').querySelector('.dlg');
    dlg.classList.remove('wide');
    dlg.setAttribute('aria-label', p.t[L]);
    dlg.removeAttribute('aria-labelledby');
    MODAL.kind = 'proj'; MODAL.last = trigger || d.activeElement;
    modalOpen(dlg);
    hist('#proyek-' + p.slug);
  }
  var CERT = { cur: 0, links: [] };
  function openCert(ci, li, trigger) {
    var c = DATA.certs[ci]; if (!c) return;
    CERT.links = c.links; CERT.cur = li || 0;
    var L = S.lang, tabs = '';
    if (c.links.length > 1) {
      tabs = '<div class="d-tabs" role="tablist" aria-label="' + (L === 'id' ? 'Berkas PDF' : 'PDF files') + '">' + c.links.map(function (lk, k) {
        return '<button type="button" role="tab" id="ctab-' + k + '" aria-selected="' + (k === CERT.cur) + '" aria-controls="certPanel" data-tab="' + k + '">' + lk.t + '</button>';
      }).join('') + '</div>';
    }
    $('#dlg-body').innerHTML =
      '<p class="d-k">' + c.k + ' \u00b7 ' + (L === 'id' ? 'sertifikat terdaftar' : 'registered certificate') + '</p>' +
      '<h2 class="d-t" id="dlg-t">' + c.t + '</h2>' +
      '<p class="d-p">' + c.p[L] + '</p>' + tabs +
      '<div class="d-pdf" id="certPanel" role="tabpanel"><iframe id="certFrame" title="' + c.t + '" src="' + c.links[CERT.cur].href + '"></iframe></div>' +
      '<p class="d-f"><a class="btn" id="certDl" href="' + c.links[CERT.cur].href + '" download>' + (L === 'id' ? 'Unduh PDF' : 'Download PDF') + '</a> <span class="mono" id="certFile">' + c.links[CERT.cur].href.split('/').pop() + '</span></p>';
    var dlg = $('#ovl').querySelector('.dlg');
    dlg.classList.add('wide');
    dlg.setAttribute('aria-labelledby', 'dlg-t');
    MODAL.kind = 'cert'; MODAL.last = trigger || d.activeElement;
    modalOpen(dlg);
    setCertTab(CERT.cur);
  }
  function setCertTab(k) {
    CERT.cur = k;
    var lk = CERT.links[k]; if (!lk) return;
    var fr = $('#certFrame'); if (fr) { fr.src = lk.href; fr.title = lk.t; }
    var dl = $('#certDl'); if (dl) dl.href = lk.href;
    var fn = $('#certFile'); if (fn) fn.textContent = lk.href.split('/').pop();
    var pn = $('#certPanel'); if (pn) pn.setAttribute('aria-labelledby', 'ctab-' + k);
    $$('.d-tabs button').forEach(function (b) { b.setAttribute('aria-selected', parseInt(b.dataset.tab, 10) === k ? 'true' : 'false'); });
  }

  /* ------------------------------------------------------------ command palette */
  var PAL = { open: false, items: [], shown: [], sel: 0, last: null };
  function palNorm(s) { return (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function mark(txt, q) {
    var esc = function (s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;'); };
    if (!q) return esc(txt);
    var i = palNorm(txt).indexOf(q);
    if (i < 0) return esc(txt);
    var raw = txt, out = '', ql = q.length, low;
    while (i >= 0) {
      out += esc(raw.slice(0, i)) + '<mark>' + esc(raw.slice(i, i + ql)) + '</mark>';
      raw = raw.slice(i + ql); low = palNorm(raw); i = low.indexOf(q);
    }
    return out + esc(raw);
  }
  function palPaint(q) {
    var list = $('#palList'), pc = $('#palCount');
    if (pc) pc.textContent = PAL.shown.length + (S.lang === 'id' ? ' entri' : ' entries');
    if (!PAL.shown.length) {
      list.innerHTML = '<p class="pal-empty">' + (S.lang === 'id' ? 'Tidak ada hasil untuk \u201c' + q + '\u201d.' : 'No results for \u201c' + q + '\u201d.') + '</p>';
      $('#palIn').removeAttribute('aria-activedescendant');
      return;
    }
    list.innerHTML = PAL.shown.map(function (it, i) {
      return '<div class="pal-o" role="option" id="pal-o-' + i + '" aria-selected="' + (i === PAL.sel) + '" data-i="' + i + '">' +
        '<span class="pal-ic" aria-hidden="true">' + it.ic + '</span><span class="pal-tx">' + mark(it.t[S.lang] || it.t.id, q) + '</span>' +
        '<span class="pal-sb">' + (it.sb ? (it.sb[S.lang] || it.sb.id) : '') + '</span></div>';
    }).join('');
    $('#palIn').setAttribute('aria-activedescendant', 'pal-o-' + PAL.sel);
  }
  function palFilter(q) {
    q = palNorm(q.trim());
    PAL.shown = PAL.items.filter(function (it) { return !q || palNorm(it.q).indexOf(q) >= 0; });
    if (PAL.shown.length > 48) PAL.shown = PAL.shown.slice(0, 48);
    PAL.sel = 0;
    palPaint(q);
  }
  function palSel(i) {
    if (!PAL.shown.length) return;
    PAL.sel = (i + PAL.shown.length) % PAL.shown.length;
    $$('.pal-o').forEach(function (el, k) { el.setAttribute('aria-selected', k === PAL.sel ? 'true' : 'false'); });
    var cur = $('#pal-o-' + PAL.sel);
    if (cur) { cur.scrollIntoView({ block: 'nearest' }); $('#palIn').setAttribute('aria-activedescendant', cur.id); }
  }
  function palOpen() {
    if (PAL.open) return;
    PAL.open = true; PAL.last = d.activeElement;
    $('#pal').hidden = false;
    var page = $('#page'); if (page) page.inert = true;
    d.body.classList.add('no-scroll');
    var inp = $('#palIn');
    inp.value = '';
    palFilter('');
    setTimeout(function () { inp.focus(); }, 10);
  }
  function palClose() {
    if (!PAL.open) return;
    PAL.open = false;
    $('#pal').hidden = true;
    var page = $('#page'); if (page) page.inert = false;
    if (!MODAL.open) d.body.classList.remove('no-scroll');
    if (PAL.last && PAL.last.focus) { try { PAL.last.focus(); } catch (e) {} }
  }
  function palGo(it) {
    if (!it) return;
    var kind = it.k;
    if (kind === 'view') { palClose(); goView(it.id); return; }
    palClose();
    var goHome = function (fn) {
      if (S.view !== 'home') { goView('home'); setTimeout(fn, 420); } else fn();
    };
    if (kind === 'sec') {
      goHome(function () {
        var el = d.getElementById(it.id);
        if (el) window.scrollTo({ top: el.getBoundingClientRect().top + window.scrollY - 78, behavior: calm() ? 'auto' : 'smooth' });
      });
    } else if (kind === 'proj') {
      goHome(function () { openProj(it.id, null); });
    } else if (kind === 'skill') {
      goHome(function () {
        var b = $('.chip[data-skill="' + it.id + '"]');
        if (b) { b.scrollIntoView({ block: 'center' }); b.focus(); setSkill(it.id); }
      });
    } else if (kind === 'cert') {
      goHome(function () { openCert(it.i, 0, null); });
    } else if (kind === 'link') {
      var a = d.createElement('a');
      a.href = it.href; a.target = '_blank'; a.rel = 'noopener';
      d.body.appendChild(a); a.click(); d.body.removeChild(a);
    }
  }

  /* ------------------------------------------------------------ bindings */
  function bind() {
    d.addEventListener('click', function (e) {
      var gv = e.target.closest('[data-goto]');
      if (gv) { e.preventDefault(); goView(gv.dataset.goto); return; }
      var fc = e.target.closest('.fchip');
      if (fc) { applyFilter(fc.dataset.cat); return; }
      var ch = e.target.closest('.chip');
      if (ch) { setSkill(ch.dataset.skill); return; }
      var bt = e.target.closest('[data-pal-open]');
      if (bt) { palOpen(); return; }
      var lb = e.target.closest('.langbtn');
      if (lb) { e.preventDefault(); setLang(lb.dataset.lang); return; }
      var po = e.target.closest('.pal-o');
      if (po) { palGo(PAL.shown[parseInt(po.dataset.i, 10)]); return; }
      var dt = e.target.closest('.d-tabs button[data-tab]');
      if (dt) { setCertTab(parseInt(dt.dataset.tab, 10)); return; }
      var cp = e.target.closest('[data-copy]');
      if (cp) { copyText(cp.dataset.copy, cp.dataset.copymsg || 'Disalin', cp); return; }
      var cpc = e.target.closest('.copybtn[data-mail]');
      if (cpc) { copyText(DATA.mail, S.lang === 'id' ? 'Email disalin: ' + DATA.mail : 'Email copied: ' + DATA.mail, cpc); return; }
      var cl = e.target.closest('[data-close]');
      if (cl) { modalClose(); return; }
      var op = e.target.closest('[data-open]');
      if (op) { e.preventDefault(); openProj(op.dataset.open, op); return; }
      var crt = e.target.closest('[data-cert]');
      if (crt) { e.preventDefault(); openCert(parseInt(crt.dataset.cert, 10), parseInt(crt.dataset.pdf || '0', 10), crt); return; }
    });
    $$('.nav a').forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); goView(a.dataset.view); });
    });
    var br = $('#brand');
    if (br) br.addEventListener('click', function (e) { e.preventDefault(); goView('home'); });
    var pin = $('#palIn');
    if (pin) {
      pin.addEventListener('input', function () { palFilter(pin.value); });
      pin.addEventListener('keydown', function (e) {
        if (e.key === 'ArrowDown') { e.preventDefault(); palSel(PAL.sel + 1); }
        else if (e.key === 'ArrowUp') { e.preventDefault(); palSel(PAL.sel - 1); }
        else if (e.key === 'Home') { e.preventDefault(); palSel(0); }
        else if (e.key === 'End') { e.preventDefault(); palSel(PAL.shown.length - 1); }
        else if (e.key === 'Enter') { e.preventDefault(); palGo(PAL.shown[PAL.sel]); }
        else if (e.key === 'Escape') { e.preventDefault(); palClose(); }
      });
    }
    var palBox = $('#pal');
    if (palBox) palBox.querySelector('.ovl-bd').addEventListener('click', palClose);
    d.addEventListener('keydown', function (e) {
      if ((e.ctrlKey || e.metaKey) && (e.key === 'k' || e.key === 'K')) {
        e.preventDefault();
        if (PAL.open) palClose(); else { if (MODAL.open) modalClose(); palOpen(); }
        return;
      }
      if (e.key === '/' && !PAL.open && !MODAL.open) {
        var t = e.target, tag = (t.tagName || '').toLowerCase();
        if (tag === 'input' || tag === 'textarea' || t.isContentEditable) return;
        e.preventDefault(); palOpen(); return;
      }
      if (e.key === 'Escape') {
        if (PAL.open) { palClose(); return; }
        if (MODAL.open) { modalClose(); return; }
      }
      if (e.key === 'Tab' && (MODAL.open || PAL.open)) {
        var box = MODAL.open ? $('#ovl').querySelector('.dlg') : $('#pal').querySelector('.pal-box');
        var fl = focusables(box); if (!fl.length) return;
        var first = fl[0], last = fl[fl.length - 1];
        if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
        else if (!box.contains(d.activeElement)) { e.preventDefault(); first.focus(); }
      }
    });
    window.addEventListener('scroll', onScroll, { passive: true });
    var rzT = 0;
    window.addEventListener('resize', function () {
      clearTimeout(rzT);
      rzT = setTimeout(function () { mvSetup(); onScroll(); }, 180);
    }, { passive: true });
    window.addEventListener('hashchange', hashRoute);
    window.addEventListener('popstate', popRoute);
    /* wind buttons (fallback RM / sentuh) */
    var w10 = $('#wind10'), wEnd = $('#windEnd'), wTop = $('#windTop');
    var beh = function () { return calm() ? 'auto' : 'smooth'; };
    if (w10) w10.addEventListener('click', function () { if (crownStop) crownStop(); window.scrollTo({ top: window.scrollY + d.documentElement.scrollHeight * 0.1, behavior: beh() }); });
    if (wEnd) wEnd.addEventListener('click', function () { if (crownStop) crownStop(); window.scrollTo({ top: d.documentElement.scrollHeight, behavior: beh() }); });
    if (wTop) wTop.addEventListener('click', function () { if (crownStop) crownStop(); window.scrollTo({ top: 0, behavior: beh() }); });
  }
  function hashRoute() {
    var h = location.hash || '';
    if (h.indexOf('#proyek-') === 0) openProj(h.slice(8), null);
  }

  /* ------------------------------------------------------------ init */
  function init() {
    var h = location.hash || '';
    collect();
    PAL.items = JSON.parse(($('#pdata') || { textContent: '[]' }).textContent);
    PR = $('#prog'); CRB = $('#crownBtn'); RMINI = $('#resMini');
    RG = [$('#rg0'), $('#rg1'), $('#rg2')]; RS = $('#resBig'); RB = $('#resBar'); RAPT = $('#resApt');
    LP.el = $('#loupe');
    bind();
    initCrown();
    mvSetup();
    clockInit();
    $$('.rv-g').forEach(function (g) {
      $$('.rv', g).forEach(function (el, i) { el.style.setProperty('--d', Math.min(i, 6) * 55 + 'ms'); });
    });
    $$('.sub,.pcard,.cert,.plate').forEach(function (el) { pop(el); });
    $$('.pcard').forEach(function (card) {
      var i = parseInt(card.dataset.i, 10);
      card.addEventListener('pointerenter', function (e) { lpShow(i, e); });
      card.addEventListener('pointermove', lpMove);
      card.addEventListener('pointerleave', lpHide);
    });
    $$('.grp-g').forEach(function (g) {
      var gi = g.dataset.grp;
      g.addEventListener('pointerenter', function () { var el = $('.grp[data-grp="' + gi + '"]'); if (el) el.classList.add('is-rel'); });
      g.addEventListener('pointerleave', function () { var el = $('.grp[data-grp="' + gi + '"]'); if (el) el.classList.remove('is-rel'); });
    });
    showView();
    langAttrs();
    skillStatus(S.skill);
    revIn();
    scrollFx();
    if (h.indexOf('#proyek-') === 0) setTimeout(function () { openProj(h.slice(8), null); }, 60);
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', init); else init();
})();
