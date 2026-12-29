/* ==========================================================================
   r5-2 · PETA PELAYARAN — app (tanpa library; rAF + CSS)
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
  function pad3(n) { n = Math.round(n) % 360; if (n < 0) n += 360; return ('00' + n).slice(-3); }

  var S = { view: 'home', lang: root.lang || 'id', pal: 'day', filter: 'all', skill: null };
  var DATA = JSON.parse(($('#jdata') || { textContent: '{}' }).textContent);

  /* ------------------------------------------------------------ split text */
  function splitOne(el) {
    var txt = el.textContent.replace(/\s+/g, ' ').trim();
    el.textContent = '';
    txt.split(' ').forEach(function (w, i) {
      var wrap = d.createElement('span'); wrap.className = 'w';
      var inner = d.createElement('span'); inner.className = 'wi';
      inner.style.setProperty('--d', (i * 45) + 'ms');
      inner.textContent = w; wrap.appendChild(inner); el.appendChild(wrap);
      el.appendChild(d.createTextNode(' '));
    });
  }
  function split(el) {
    if (el.dataset.spl) return;
    el.dataset.spl = '1';
    var parts = $$('[data-l]', el);
    if (parts.length) parts.forEach(splitOne); else splitOne(el);
  }

  /* ------------------------------------------------------------ reveals */
  var PEND = [];
  function collect(scope) {
    $$('.rv, .rule, .split', scope || d).forEach(function (el) {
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
      if (r.top < vh * 0.93 || r.bottom < 0) {
        el.classList.add('in');
        PEND.splice(i, 1);
        if (el.hasAttribute('data-cnt')) cntRun(el);
      }
    }
    $$('.cnt').forEach(function (el) { if (el.dataset.done) return; var r = el.getBoundingClientRect(); if (r.top < vh * 0.95 && r.bottom > 0) cntRun(el); });
  }
  function cntRun(el) {
    if (el.dataset.done) return;
    el.dataset.done = '1';
    var to = parseFloat(el.dataset.cnt), dec = parseInt(el.dataset.dec || '0', 10), suf = el.dataset.suf || '', pre = el.dataset.pre || '';
    if (calm() || !dec && !to) { el.textContent = pre + to.toFixed(dec) + suf; return; }
    var t0 = 0, dur = 950;
    function step(t) {
      if (!t0) t0 = t;
      var k = clamp((t - t0) / dur, 0, 1);
      var e = 1 - Math.pow(1 - k, 3);
      el.textContent = pre + (to * e).toFixed(dec) + suf;
      if (k < 1) raf(step);
    }
    raf(step);
  }

  /* ------------------------------------------------------------ veil + view */
  var veilBusy = false;
  function veil(mid) {
    var v = $('#veil');
    if (!v || calm()) { mid(); return; }
    veilBusy = true;
    v.style.display = 'block';
    v.style.transition = 'none';
    v.style.transform = 'translateY(-101%)';
    void v.offsetWidth;
    v.style.transition = 'transform 170ms cubic-bezier(.6,.04,.85,.44)';
    v.style.transform = 'translateY(0%)';
    setTimeout(function () {
      mid();
      v.style.transition = 'transform 175ms cubic-bezier(.22,1,.36,1)';
      v.style.transform = 'translateY(101%)';
      setTimeout(function () { v.style.display = 'none'; veilBusy = false; }, 185);
    }, 172);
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
  function titleNow() {
    var t = { home: { id: 'Muhammad Dasril Asdar — Peta Pelayaran', en: 'Muhammad Dasril Asdar — Nautical chart' },
              proyek: { id: 'Proyek — Peta Pelayaran · Muhammad Dasril Asdar', en: 'Projects — Nautical chart · Muhammad Dasril Asdar' },
              cv: { id: 'CV — Lembar Rute · Muhammad Dasril Asdar', en: 'CV — Sailing directions · Muhammad Dasril Asdar' } };
    d.title = (t[S.view] || t.home)[S.lang];
  }
  function showView() {
    $$('.view').forEach(function (el) { el.hidden = el.dataset.view !== S.view; });
    markNav();
    titleNow();
    requestAnimationFrame(function () { revIn(); });
    setTimeout(revIn, 90); setTimeout(revIn, 300); setTimeout(revIn, 620);
  }
  function goView(v, noScroll) {
    if (v === S.view) { if (!noScroll) window.scrollTo(0, 0); return; }
    S.view = v;
    veil(function () {
      showView();
      if (!noScroll) window.scrollTo(0, 0);
      if (history.replaceState) history.replaceState(null, '', '#' + (v === 'home' ? 'home' : v));
    });
  }

  /* ------------------------------------------------------------ lang */
  function setLang(l) {
    if (l === S.lang) return;
    S.lang = l;
    veil(function () {
      root.lang = l;
      $$('.langbtn').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.lang === l ? 'true' : 'false'); });
      titleNow();
      langAttrs();
      applyFilter(S.filter, true);
      skillStatus(S.skill);
      revIn();
    });
  }

  /* ------------------------------------------------------------ palette (day/dusk/night) */
  function setPal(p) {
    S.pal = p;
    if (p === 'day') root.removeAttribute('data-pal'); else root.setAttribute('data-pal', p);
    $$('.palctl button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.pal === p ? 'true' : 'false'); });
  }

  /* ------------------------------------------------------------ toast */
  var toastT = 0;
  function toast(msg) {
    var tt = $('#toast');
    if (!tt) return;
    tt.textContent = msg;
    tt.classList.add('on');
    clearTimeout(toastT);
    toastT = setTimeout(function () { tt.classList.remove('on'); }, 4200);
  }

  /* ------------------------------------------------------------ chart: pan / zoom / route */
  var mapSvg = $('#mapSvg'), chart = $('#chart'), world = $('#world');
  var MV = { x: 0, y: 0, z: 1, vx: 0, vy: 0, drag: false, moved: 0, raf: 0 };
  var MAP = { cx: 600, cy: 260, w: 1200, h: 520 };
  function applyMap() {
    if (!world) return;
    world.setAttribute('transform', 'translate(' + (MAP.cx + MV.x) + ' ' + (MAP.cy + MV.y) + ') scale(' + MV.z.toFixed(4) + ') translate(' + (-MAP.cx) + ' ' + (-MAP.cy) + ')');
  }
  function clampPan() {
    var mx = (MV.z - 1) * 330, my = (MV.z - 1) * 150;
    MV.x = clamp(MV.x, -mx, mx); MV.y = clamp(MV.y, -my, my);
  }
  function zoomLabel() { var l = $('#zpct'); if (l) l.textContent = Math.round(MV.z * 100) + '%'; }
  function setZoom(z, hard) {
    var nz = clamp(z, 1, 2.4);
    if (Math.abs(nz - MV.z) < 0.001) { zoomLabel(); return; }
    MV.z = nz; clampPan(); applyMap();
    if (chart) chart.classList.toggle('lod', MV.z >= 1.35);
    zoomLabel();
  }
  function inertia() {
    MV.raf = 0;
    if (!fine() || calm()) { MV.vx = MV.vy = 0; return; }
    MV.vx *= 0.93; MV.vy *= 0.93;
    MV.x += MV.vx; MV.y += MV.vy;
    var bx = MV.x, by = MV.y; clampPan();
    if (MV.x !== bx) MV.vx = 0; if (MV.y !== by) MV.vy = 0;
    applyMap();
    if (Math.abs(MV.vx) > 0.06 || Math.abs(MV.vy) > 0.06) MV.raf = raf(inertia);
  }
  var WPTS = [];
  function readPts() {
    $$('.wp').forEach(function (g, i) {
      var g2 = g.querySelector('.wp-c');
      WPTS[i] = { x: parseFloat(g.dataset.x), y: parseFloat(g.dataset.y), el: g };
    });
  }
  function bearing(a, b) {
    var deg = Math.atan2(b.x - a.x, -(b.y - a.y)) * 180 / Math.PI;
    return (deg + 360) % 360;
  }
  var BRG = { cur: 0, tgt: 0, raf: 0, txt: '', on: false };
  function setBearing(deg, txt) {
    BRG.tgt = deg; BRG.txt = txt || '';
    var el = $('#brgv'); if (el) el.textContent = pad3(deg) + '°';
    var el2 = $('#brgl'); if (el2) el2.textContent = BRG.txt;
    if (calm()) { BRG.cur = deg; paintBrg(); return; }
    if (!BRG.on) { BRG.on = true; raf(brgStep); }
  }
  function paintBrg() {
    var n = $('#needle'); if (n) n.setAttribute('transform', 'rotate(' + BRG.cur.toFixed(2) + ')');
  }
  function brgStep() {
    var diff = ((BRG.tgt - BRG.cur + 540) % 360) - 180;
    BRG.cur += diff * 0.16;
    if (Math.abs(diff) < 0.2) { BRG.cur = BRG.tgt; paintBrg(); BRG.on = false; return; }
    paintBrg(); raf(brgStep);
  }
  /* route: draw on load, waypoints light when reached */
  var ROUTE = { len: 0, p: 0, raf: 0, done: false };
  function routeInit() {
    var path = $('#route'); if (!path) return;
    ROUTE.len = path.getTotalLength();
    path.style.strokeDasharray = ROUTE.len + ' ' + ROUTE.len;
    path.style.strokeDashoffset = ROUTE.len;
    var orig = { x: parseFloat($('#orig') ? $('#orig').dataset.x : 110), y: parseFloat($('#orig') ? $('#orig').dataset.y : 420) };
    var pts = [orig].concat(WPTS.map(function (w) { return { x: w.x, y: w.y }; }));
    var acc = 0, tot = 0, segs = [];
    for (var i = 1; i < pts.length; i++) { var l = Math.hypot(pts[i].x - pts[i - 1].x, pts[i].y - pts[i - 1].y); segs.push(l); tot += l; }
    var frac = []; acc = 0; segs.forEach(function (l) { acc += l; frac.push(acc / tot); });
    ROUTE.frac = frac; ROUTE.pts = pts;
    if (calm()) { routeSet(1); return; }
    var t0 = 0, dur = 1750;
    function step(t) {
      if (!t0) t0 = t;
      var k = clamp((t - t0) / dur, 0, 1);
      var e = k < 0.5 ? 2 * k * k : 1 - Math.pow(-2 * k + 2, 2) / 2;
      routeSet(e);
      if (k < 1) ROUTE.raf = raf(step); else ROUTE.done = true;
    }
    ROUTE.raf = raf(step);
  }
  function routeSet(p) {
    var path = $('#route'); if (!path) return;
    ROUTE.p = p;
    path.style.strokeDashoffset = ROUTE.len * (1 - p);
    var active = 0;
    WPTS.forEach(function (w, i) {
      var f = ROUTE.frac[i];
      if (p >= f - 0.001) w.el.classList.add('is-on'); else w.el.classList.remove('is-on');
      if (p >= f - 0.02) active = i;
    });
    var cur = active + 1;
    if (HOV.port === null) {
      var a = ROUTE.pts[active], b = ROUTE.pts[active + 1];
      setBearing(bearing(a, b), 'leg ' + ('0' + (active + 1)).slice(-2));
    }
  }

  /* hover state for peek + compass */
  var HOV = { port: null };
  function portHover(i) {
    HOV.port = (i == null) ? null : i;
    WPTS.forEach(function (w, k) { w.el.classList.toggle('is-hov', k === i); });
    $$('.port').forEach(function (b, k) { b.classList.toggle('is-hov', k === i); });
    if (i == null) {
      var act = 0; WPTS.forEach(function (w, k) { if (w.el.classList.contains('is-on')) act = k; });
      var a = ROUTE.pts[act], b = ROUTE.pts[act + 1];
      setBearing(bearing(a, b), 'leg ' + ('0' + (act + 1)).slice(-2));
    } else {
      var a2 = ROUTE.pts[i], b2 = ROUTE.pts[i + 1];
      setBearing(bearing(a2, b2), 'T-' + ('0' + (i + 1)).slice(-2));
    }
  }

  /* ------------------------------------------------------------ peek (cursor-follow) */
  var PK = { el: null, x: 0, y: 0, tx: 0, ty: 0, on: false, raf: 0, hideT: 0 };
  function peekInit() { PK.el = $('#peek'); }
  function peekHTML(i) {
    var p = DATA.projects[i];
    return '<p class="pk-k"><b>T-' + ('0' + (i + 1)).slice(-2) + '</b> · ' + p.year + ' · ' + p.cats.join(' · ') + '</p>' +
      '<p class="pk-t">' + p.t[S.lang] + '</p><p class="pk-s">' + p.s[S.lang] + '</p>' +
      '<p class="pk-f"><span>Klik untuk membuka rute</span><span aria-hidden="true">→</span></p>';
  }
  function peekShow(i, ev) {
    if (!PK.el || !fine() || window.innerWidth <= 980 || calm()) return;
    PK.el.innerHTML = peekHTML(i);
    PK.el.classList.add('on');
    PK.el.setAttribute('aria-hidden', 'false');
    PK.on = true;
    clearTimeout(PK.hideT);
    var r = PK.el.getBoundingClientRect();
    if (ev) { PK.tx = ev.clientX + 18; PK.ty = ev.clientY + 16; }
    if (!PK.raf) {
      var sx = PK.tx, sy = PK.ty;
      PK.x = sx; PK.y = sy;
      PK.raf = raf(function loop() {
        PK.x += (PK.tx - PK.x) * 0.22; PK.y += (PK.ty - PK.y) * 0.22;
        var w = PK.el.offsetWidth || 300, h = PK.el.offsetHeight || 140;
        var x = clamp(PK.x, 8, window.innerWidth - w - 8), y = clamp(PK.y, 70, window.innerHeight - h - 8);
        PK.el.style.transform = 'translate3d(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px,0)';
        if (PK.on) PK.raf = raf(loop); else PK.raf = 0;
      });
    }
  }
  function peekMove(ev) {
    if (!PK.on) return;
    PK.tx = ev.clientX + 18; PK.ty = ev.clientY + 16;
  }
  function peekHide() {
    if (!PK.el) return;
    PK.on = false;
    clearTimeout(PK.hideT);
    PK.hideT = setTimeout(function () { PK.el.classList.remove('on'); }, 40);
  }

  /* ------------------------------------------------------------ hover physics */
  function pop(el, opt) {
    opt = opt || {};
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
      st.k = 0.2; st.dp = 0.66; st.ty = -3; st.ts = 1.015;
      if (!st.raf) st.raf = raf(step);
    });
    el.addEventListener('pointerleave', function () {
      if (!fine() || calm()) return;
      st.k = 0.09; st.dp = 0.84; st.ty = 0; st.ts = 1;
      if (!st.raf) st.raf = raf(step);
    });
  }

  /* ------------------------------------------------------------ filter + skills */
  function applyFilter(cat, silent) {
    S.filter = cat;
    $$('.fchip').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.cat === cat ? 'true' : 'false'); });
    var n = 0;
    $$('[data-cats]').forEach(function (el) {
      var cats = el.dataset.cats.split(',');
      var show = cat === 'all' || cats.indexOf(cat) >= 0;
      el.hidden = !show;
      if (show && el.classList.contains('pcard')) n++;
    });
    $$('.stripnode').forEach(function (n2) {
      var cats = n2.dataset.cats.split(',');
      n2.classList.toggle('is-off', !(cat === 'all' || cats.indexOf(cat) >= 0));
    });
    var label = DATA.filters[cat] ? DATA.filters[cat][S.lang] : cat;
    $$('.flt-status').forEach(function (el) {
      el.textContent = S.lang === 'id' ? (n + ' proyek ditampilkan · filter ' + label) : (n + ' projects shown · filter ' + label);
    });
    if (!silent) clearSkill(true);
  }
  function clearSkill(keepFilter) {
    S.skill = null;
    $$('.chip').forEach(function (c) { c.setAttribute('aria-pressed', 'false'); });
    $$('.pcard,.prow').forEach(function (el) { el.classList.remove('is-rel', 'is-dim'); });
    $$('.leg').forEach(function (el) { el.classList.remove('is-rel', 'is-dim'); });
    skillStatus(null);
  }
  function skillStatus(key) {
    var st = $('#layStatus'); if (!st) return;
    if (!key) {
      st.innerHTML = '<i class="dot" aria-hidden="true"></i><span>' + (S.lang === 'id' ? 'Pilih keahlian untuk menyorot proyek &amp; pekerjaan yang memakainya' : 'Pick a skill to highlight the projects &amp; work that use it') + '</span>';
      return;
    }
    var m = DATA.skillmap[key] || { p: [], j: [] };
    st.innerHTML = '<i class="dot" aria-hidden="true"></i><span><b>' + m.p.length + '</b> ' + (S.lang === 'id' ? 'proyek' : 'projects') + ' · <b>' + m.j.length + '</b> ' + (S.lang === 'id' ? 'pekerjaan disorot' : 'work highlighted') + '</span>';
  }
  function setSkill(key, btn) {
    if (S.skill === key) { clearSkill(); return; }
    if (S.filter !== 'all') applyFilter('all', true);
    S.skill = key;
    $$('.chip').forEach(function (c) { c.setAttribute('aria-pressed', c.dataset.skill === key ? 'true' : 'false'); });
    var m = DATA.skillmap[key] || { p: [], j: [] };
    $$('.pcard,.prow').forEach(function (el) {
      var hit = m.p.indexOf(el.dataset.slug) >= 0;
      el.classList.toggle('is-rel', hit); el.classList.toggle('is-dim', !hit);
    });
    $$('.leg').forEach(function (el) {
      var hit = m.j.indexOf(parseInt(el.dataset.job, 10)) >= 0;
      el.classList.toggle('is-rel', hit); el.classList.toggle('is-dim', !hit);
    });
    skillStatus(key);
  }

  /* ------------------------------------------------------------ dialogs */
  var MODAL = { open: false, kind: null, last: null };
  function focusables(box) {
    return $$('a[href],button:not([disabled]),input,iframe,[tabindex]:not([tabindex="-1"])', box).filter(function (el) { return el.offsetParent !== null; });
  }
  function modalOpen(box) {
    var ovl = $('#ovl');
    ovl.hidden = false;
    d.body.classList.add('no-scroll');
    var page = $('.page'); if (page) page.inert = true;
    MODAL.open = true;
    setTimeout(function () { var f = focusables(box)[0] || box; f.focus(); }, 10);
  }
  function modalClose() {
    if (!MODAL.open) return;
    MODAL.open = false;
    $('#ovl').hidden = true;
    d.body.classList.remove('no-scroll');
    var page = $('.page'); if (page) page.inert = false;
    if (history.replaceState) history.replaceState(null, '', location.pathname + location.search);
    if (MODAL.last && MODAL.last.focus) { try { MODAL.last.focus(); } catch (e) { } }
  }
  function openProj(slug, trigger) {
    var idx = -1;
    DATA.projects.forEach(function (p, i) { if (p.slug === slug) idx = i; });
    if (idx < 0) return;
    var p = DATA.projects[idx], L = S.lang;
    var body = $('#dlg-body');
    body.innerHTML =
      '<p class="d-k">T-' + ('0' + (idx + 1)).slice(-2) + ' · ' + p.year + ' · ' + p.stack + '</p>' +
      '<h2 class="d-t" id="dlg-t">' + p.t[L] + '</h2>' +
      '<p class="d-r">' + p.r[L] + '</p>' +
      '<p class="d-p">' + p.l[L] + '</p>' +
      '<div class="d-cta">' +
      '<a class="btn btn-pri" href="' + p.repo + '" target="_blank" rel="noopener">' + (L === 'id' ? 'Buka repo' : 'Open repo') + ' <span class="arr" aria-hidden="true">↗</span></a>' +
      '<button class="btn" type="button" data-copy="' + location.href.split('#')[0] + '#proyek-' + p.slug + '" data-copymsg="' + (L === 'id' ? 'Tautan proyek disalin' : 'Project link copied') + '">' + (L === 'id' ? 'Salin tautan' : 'Copy link') + '</button>' +
      '</div>' +
      '<p class="d-f"><span class="mono">' + p.repo.replace('https://', '') + '</span></p>';
    $('#ovl').querySelector('.dlg').classList.remove('wide');
    MODAL.kind = 'proj'; MODAL.last = trigger || d.activeElement;
    modalOpen($('#ovl').querySelector('.dlg'));
    if (history.replaceState) history.replaceState(null, '', '#proyek-' + p.slug);
  }
  var CERT = { cur: 0, links: [] };
  function openCert(ci, li, trigger) {
    var c = DATA.certs[ci]; if (!c) return;
    CERT.links = c.links; CERT.cur = li || 0;
    var L = S.lang;
    var tabs = '';
    if (c.links.length > 1) {
      tabs = '<div class="d-tabs" role="group" aria-label="Berkas">' + c.links.map(function (lk, k) {
        return '<button type="button" role="tab" aria-selected="' + (k === CERT.cur) + '" data-tab="' + k + '">' + lk.t + '</button>';
      }).join('') + '</div>';
    }
    $('#dlg-body').innerHTML =
      '<p class="d-k">' + c.k + ' · ' + (L === 'id' ? 'piagam terdaftar' : 'registered charter') + '</p>' +
      '<h2 class="d-t" id="dlg-t">' + c.t + '</h2>' +
      '<p class="d-p">' + c.p[L] + '</p>' + tabs +
      '<div class="d-pdf"><iframe id="certFrame" title="' + c.t + '" src="' + c.links[CERT.cur].href + '"></iframe></div>' +
      '<p class="d-f"><a class="btn" id="certDl" href="' + c.links[CERT.cur].href + '" download>' + (L === 'id' ? 'Unduh PDF' : 'Download PDF') + '</a> <span class="mono" id="certFile">' + c.links[CERT.cur].href.split('/').pop() + '</span></p>';
    $('#ovl').querySelector('.dlg').classList.add('wide');
    MODAL.kind = 'cert'; MODAL.last = trigger || d.activeElement;
    modalOpen($('#ovl').querySelector('.dlg'));
    setCertTab(CERT.cur);
  }
  function setCertTab(k) {
    CERT.cur = k;
    var lk = CERT.links[k]; if (!lk) return;
    var fr = $('#certFrame'); if (fr) { fr.src = lk.href; fr.title = lk.t; }
    var dl = $('#certDl'); if (dl) dl.href = lk.href;
    var fn = $('#certFile'); if (fn) fn.textContent = lk.href.split('/').pop();
    $$('.d-tabs button').forEach(function (b) { b.setAttribute('aria-selected', parseInt(b.dataset.tab, 10) === k ? 'true' : 'false'); });
  }

  /* ------------------------------------------------------------ command palette */
  var PAL = { open: false, items: [], shown: [], sel: 0, last: null };
  function palNorm(s) { return (s || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); }
  function palFilter(q) {
    q = palNorm(q.trim());
    PAL.shown = PAL.items.filter(function (it) { return !q || palNorm(it.q).indexOf(q) >= 0; });
    if (PAL.shown.length > 48) PAL.shown = PAL.shown.slice(0, 48);
    PAL.sel = 0;
    palPaint(q);
  }
  function mark(txt, q) {
    if (!q) return txt.replace(/&/g, '&amp;').replace(/</g, '&lt;');
    var i = palNorm(txt).indexOf(q);
    if (i < 0) return txt.replace(/&/g, '&amp;').replace(/</g, '&lt;');
    var raw = txt, out = '', k = 0, ql = q.length, low = palNorm(txt);
    while (i >= 0) {
      out += (raw.slice(0, i) || '').replace(/&/g, '&amp;').replace(/</g, '&lt;') + '<mark>' + raw.slice(i, i + ql).replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</mark>';
      raw = raw.slice(i + ql); low = palNorm(raw); i = low.indexOf(q);
    }
    return out + raw.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  }
  function palPaint(q) {
    var list = $('#palList');
    var pc = $('#palCount');
    if (pc) pc.textContent = PAL.shown.length + (S.lang === 'id' ? ' entri' : ' entries');
    if (!PAL.shown.length) {
      list.innerHTML = '<p class="pal-empty">' + (S.lang === 'id' ? 'Tidak ada hasil untuk “' + q + '”.' : 'No results for “' + q + '”.') + '</p>';
      $('#palIn').removeAttribute('aria-activedescendant');
      return;
    }
    list.innerHTML = PAL.shown.map(function (it, i) {
      return '<div class="pal-o" role="option" id="pal-o-' + i + '" aria-selected="' + (i === PAL.sel) + '" data-i="' + i + '">' +
        '<span class="pal-ic" aria-hidden="true">' + it.ic + '</span><span class="pal-tx">' + mark(it.t[S.lang] || it.t.id, q) + '</span><span class="pal-sb">' + (it.sb ? (it.sb[S.lang] || it.sb.id) : '') + '</span></div>';
    }).join('');
    $('#palIn').setAttribute('aria-activedescendant', 'pal-o-' + PAL.sel);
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
    var page = $('.page'); if (page) page.inert = true;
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
    var page = $('.page'); if (page) page.inert = false;
    if (!MODAL.open) d.body.classList.remove('no-scroll');
    if (PAL.last && PAL.last.focus) { try { PAL.last.focus(); } catch (e) { } }
  }
  function palGo(it) {
    if (!it) return;
    var kind = it.k;
    if (kind === 'view') { if (it.id === 'home') { goView('home'); } else goView(it.id); palClose(); return; }
    palClose();
    if (kind === 'sec') {
      var tgt = function () { var el = d.getElementById(it.id); if (el) { var y = el.getBoundingClientRect().top + window.scrollY - 78; window.scrollTo({ top: y, behavior: calm() ? 'auto' : 'smooth' }); } };
      if (S.view !== 'home') { goView('home'); setTimeout(tgt, 420); } else tgt();
      return;
    }
    if (kind === 'proj') {
      var openP = function () { openProj(it.id, null); };
      if (S.view !== 'home') { goView('home'); setTimeout(openP, 420); } else openP();
      return;
    }
    if (kind === 'skill') {
      var actS = function () {
        var b = $('.chip[data-skill="' + it.id + '"]');
        if (b) { b.scrollIntoView({ block: 'center' }); b.focus(); setSkill(it.id, b); }
      };
      if (S.view !== 'home') { goView('home'); setTimeout(actS, 420); } else actS();
      return;
    }
    if (kind === 'cert') {
      var actC = function () { openCert(it.i, 0, null); };
      if (S.view !== 'home') { goView('home'); setTimeout(actC, 420); } else actC();
    }
  }

  /* ------------------------------------------------------------ copy */
  function copyText(txt, msg, btn) {
    function done() {
      toast(msg);
      if (btn && btn.classList.contains('copybtn')) {
        btn.classList.add('is-on');
        var lab = btn.querySelector('span'); var old = lab ? lab.textContent : '';
        if (lab) lab.textContent = S.lang === 'id' ? 'Tersalin ✓' : 'Copied ✓';
        setTimeout(function () { btn.classList.remove('is-on'); if (lab) lab.textContent = old; }, 1800);
      }
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(txt).then(done, function () { fallback(); });
    } else fallback();
    function fallback() {
      try {
        var ta = d.createElement('textarea'); ta.value = txt; ta.setAttribute('readonly', '');
        ta.style.cssText = 'position:fixed;left:-9999px;top:0'; d.body.appendChild(ta); ta.select();
        d.execCommand('copy'); d.body.removeChild(ta); done();
      } catch (e) { toast(txt); }
    }
  }

  /* ------------------------------------------------------------ scroll effects */
  var logPath = null, logLen = 0, logNodes = [], logFrac = [], scrollQueued = false;
  function logBuild() {
    var svg = $('#logSvg'), list = $('.log-list');
    if (!svg || !list) return;
    var legs = $$('.leg', list);
    if (!legs.length) return;
    var y = legs.map(function (el) { return el.offsetTop + 15; });
    var H = Math.max(list.offsetHeight, 100);
    svg.setAttribute('height', H);
    svg.setAttribute('width', 150);
    var d = 'M28 ' + y[0];
    for (var i = 1; i < y.length; i++) {
      var dy = y[i] - y[i - 1];
      d += ' C 40 ' + (y[i - 1] + dy * 0.32).toFixed(1) + ', 16 ' + (y[i - 1] + dy * 0.68).toFixed(1) + ', 28 ' + y[i];
    }
    var rail = $('#logRail'); if (rail) rail.setAttribute('d', d);
    logPath = $('#logPath'); if (!logPath) return;
    logPath.setAttribute('d', d);
    logLen = logPath.getTotalLength();
    logPath.style.strokeDasharray = logLen + ' ' + logLen;
    logPath.style.strokeDashoffset = logLen;
    logNodes = $$('.lg-node,.lg-num', svg);
    var n = y.length, span = Math.max(1, y[n - 1] - y[0]);
    logFrac = y.map(function (v, k) { return clamp((v - y[0]) / span, 0, 1); });
    for (var k = 0; k < n; k++) {
      var c = logNodes[k], t = logNodes[k + n];
      if (c) c.setAttribute('cy', y[k]);
      if (t) t.setAttribute('y', y[k] + 4);
      if (calm()) { if (c) { c.classList.add('is-on'); c.classList.remove('is-cur'); } if (t) t.classList.add('is-on'); }
    }
    if (calm()) logPath.style.strokeDashoffset = 0;
  }
  function logSvgInit() {
    logBuild();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { logBuild(); scrollFx(); });
  }
  function scrollFx() {
    scrollQueued = false;
    var vh = window.innerHeight || 800, p = window.scrollY || 0;
    var pr = $('#prog'); if (pr) {
      var max = Math.max(1, d.documentElement.scrollHeight - vh);
      pr.style.transform = 'scaleX(' + clamp(p / max, 0, 1).toFixed(4) + ')';
    }
    revIn();
    if (logPath && S.view === 'home' && !calm()) {
      var sec = $('#s-log'); if (sec) {
        var r = sec.getBoundingClientRect();
        var k = clamp((vh * 0.85 - r.top) / (r.height + vh * 0.55), 0, 1);
        logPath.style.strokeDashoffset = logLen * (1 - k);
        var n = logFrac.length || 1;
        for (var i = 0; i < n; i++) {
          var f = logFrac[i] || 0;
          var on = k >= f * 0.92;
          var nf = i === n - 1 ? 2 : logFrac[i + 1];
          var c = logNodes[i], t = logNodes[i + n];
          if (c) c.classList.toggle('is-on', on);
          if (t) t.classList.toggle('is-on', on);
          if (c) c.classList.toggle('is-cur', on && (i === n - 1 || k < nf * 0.92));
        }
      }
    }
  }
  function onScroll() { if (!scrollQueued) { scrollQueued = true; raf(scrollFx); } }

  /* ------------------------------------------------------------ chart bindings */
  function initChart() {
    if (!mapSvg) return;
    readPts();
    if (window.innerWidth < 760) {
      mapSvg.setAttribute('viewBox', '40 56 880 300');
      mapSvg.classList.add('mob');
      var cp = $('#compass'); if (cp) cp.setAttribute('transform', 'translate(790 282) scale(.66)');
    }
    applyMap();
    routeInit();
    var st = null;
    chart.addEventListener('pointerdown', function (e) {
      if (e.button && e.button !== 0) return;
      st = { x: e.clientX, y: e.clientY, mx: MV.x, my: MV.y, t: performance.now(), lx: e.clientX, ly: e.clientY };
      MV.moved = 0; MV.vx = MV.vy = 0;
      if (MV.raf) { cancelAnimationFrame(MV.raf); MV.raf = 0; }
      if (fine()) chart.classList.add('is-drag');
    });
    window.addEventListener('pointermove', function (e) {
      if (!st) return;
      var dx = e.clientX - st.x, dy = e.clientY - st.y;
      if (!MV.moved && Math.hypot(dx, dy) > 5) MV.moved = 1;
      if (MV.moved) {
        MV.x = st.mx + dx; MV.y = st.my + dy; clampPan(); applyMap();
        var now = performance.now(), dt = Math.max(8, now - st.t);
        MV.vx = (e.clientX - st.lx) / dt * 16 * 0.9; MV.vy = (e.clientY - st.ly) / dt * 16 * 0.9;
        st.t = now; st.lx = e.clientX; st.ly = e.clientY;
      }
    });
    window.addEventListener('pointerup', function () {
      if (!st) return;
      var wasMoved = MV.moved; st = null;
      chart.classList.remove('is-drag');
      if (wasMoved && MV.z > 1 && fine() && !calm() && (Math.abs(MV.vx) > 0.4 || Math.abs(MV.vy) > 0.4)) {
        MV.raf = raf(inertia);
      }
      setTimeout(function () { MV.moved = 0; }, 30);
    });
    chart.addEventListener('keydown', function (e) {
      var k = e.key;
      if (k === '+' || k === '=') { e.preventDefault(); setZoom(MV.z + 0.2, true); }
      else if (k === '-' || k === '_') { e.preventDefault(); setZoom(MV.z - 0.2, true); }
      else if (k === '0') { e.preventDefault(); MV.z = 1; MV.x = MV.y = 0; applyMap(); if (chart) chart.classList.remove('lod'); zoomLabel(); }
      else if (k === 'ArrowRight' && MV.z > 1) { e.preventDefault(); MV.x -= 40; clampPan(); applyMap(); }
      else if (k === 'ArrowLeft' && MV.z > 1) { e.preventDefault(); MV.x += 40; clampPan(); applyMap(); }
      else if (k === 'ArrowDown' && MV.z > 1) { e.preventDefault(); MV.y -= 30; clampPan(); applyMap(); }
      else if (k === 'ArrowUp' && MV.z > 1) { e.preventDefault(); MV.y += 30; clampPan(); applyMap(); }
    });
    var zo = $('#zout'), zi = $('#zin'), zr = $('#zres');
    if (zo) zo.addEventListener('click', function () { setZoom(MV.z - 0.25, true); });
    if (zi) zi.addEventListener('click', function () { setZoom(MV.z + 0.25, true); });
    if (zr) zr.addEventListener('click', function () { MV.z = 1; MV.x = MV.y = 0; clampPan(); applyMap(); chart.classList.remove('lod'); zoomLabel(); });
    /* waypoints */
    $$('.wp').forEach(function (g, i) {
      var hit = g.querySelector('.wp-hit');
      if (hit) {
        hit.addEventListener('click', function (e) { if (MV.moved) return; e.stopPropagation(); openProj(DATA.projects[i].slug, $('#port-' + i)); });
        hit.addEventListener('pointerenter', function (e) { portHover(i); peekShow(i, e); });
        hit.addEventListener('pointermove', peekMove);
        hit.addEventListener('pointerleave', function () { portHover(null); peekHide(); });
      }
    });
    /* ports strip */
    $$('.port').forEach(function (b, i) {
      b.addEventListener('pointerenter', function (e) { portHover(i); peekShow(i, e); });
      b.addEventListener('pointermove', peekMove);
      b.addEventListener('pointerleave', function () { portHover(null); peekHide(); });
      b.addEventListener('focus', function () { portHover(i); });
      b.addEventListener('blur', function () { portHover(null); });
      b.addEventListener('click', function () { openProj(DATA.projects[i].slug, b); });
    });
  }

  /* ------------------------------------------------------------ bindings */
  function bind() {
    /* nav + view buttons */
    d.addEventListener('click', function (e) {
      var gv = e.target.closest('[data-goto]');
      if (gv) { e.preventDefault(); goView(gv.dataset.goto); return; }
      var to = e.target.closest('[data-top]');
      if (to) { e.preventDefault(); window.scrollTo({ top: 0, behavior: calm() ? 'auto' : 'smooth' }); return; }
      var pl = e.target.closest('.palctl button[data-pal]');
      if (pl) { setPal(pl.dataset.pal); return; }
      var fc = e.target.closest('.fchip');
      if (fc) { applyFilter(fc.dataset.cat); return; }
      var ch = e.target.closest('.chip');
      if (ch) { setSkill(ch.dataset.skill); return; }
      var lh = e.target.closest('.layer-h');
      if (lh) {
        var layer = lh.closest('.layer');
        var on = lh.getAttribute('aria-pressed') === 'true';
        lh.setAttribute('aria-pressed', on ? 'false' : 'true');
        layer.dataset.layerOff = on ? '1' : '0';
        return;
      }
      var bt = e.target.closest('[data-pal-open]');
      if (bt) { palOpen(); return; }
      var lb = e.target.closest('.langbtn');
      if (lb) { setLang(lb.dataset.lang); return; }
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
      var pt = e.target.closest('.pcard-t,.popen');
      if (pt) { e.preventDefault(); var card = pt.closest('[data-slug]'); if (card) openProj(card.dataset.slug, pt); return; }
      var sn = e.target.closest('.stripnode');
      if (sn) { openProj(sn.dataset.slug, sn); return; }
      var cert = e.target.closest('[data-cert]');
      if (cert) { e.preventDefault(); openCert(parseInt(cert.dataset.cert, 10), parseInt(cert.dataset.pdf || '0', 10), cert); return; }
      var sh = e.target.closest('.pcard-repo,.plink,a');
      /* normal anchors: let through */
    });
    /* nav clicks */
    $$('.nav a').forEach(function (a) {
      a.addEventListener('click', function (e) { e.preventDefault(); goView(a.dataset.view); });
    });
    var bRand = $('#brand'); if (bRand) bRand.addEventListener('click', function (e) { e.preventDefault(); goView('home'); window.scrollTo({ top: 0, behavior: calm() ? 'auto' : 'smooth' }); });
    /* palette input */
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
    $('#pal') && $('#pal').querySelector('.ovl-bd').addEventListener('click', palClose);
    /* global keys */
    d.addEventListener('keydown', function (e) {
      if ((e.ctrlKey || e.metaKey) && (e.key === 'k' || e.key === 'K')) { e.preventDefault(); if (PAL.open) palClose(); else { if (MODAL.open) modalClose(); palOpen(); } return; }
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
        var f = focusables(box); if (!f.length) return;
        var first = f[0], last = f[f.length - 1];
        if (e.shiftKey && d.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && d.activeElement === last) { e.preventDefault(); first.focus(); }
        else if (!box.contains(d.activeElement)) { e.preventDefault(); first.focus(); }
      }
    });
    window.addEventListener('scroll', onScroll, { passive: true });
    var rzT = 0; window.addEventListener('resize', function () { clearTimeout(rzT); rzT = setTimeout(function () { logBuild(); onScroll(); }, 180); }, { passive: true });
    window.addEventListener('hashchange', hashRoute);
    /* online status */
    function net() {
      var el = $('#netTxt'), dot = $('#netDot');
      if (!el) return;
      var up = navigator.onLine !== false;
      el.textContent = up ? (S.lang === 'id' ? 'TAUTAN UP' : 'LINK UP') : (S.lang === 'id' ? 'TAUTAN PUTUS' : 'LINK DOWN');
      if (dot) dot.classList.toggle('off', !up);
    }
    window.addEventListener('online', net); window.addEventListener('offline', net);
    S.net = net;
  }

  function hashRoute() {
    var h = location.hash || '';
    if (h.indexOf('#proyek-') === 0) { openProj(h.slice(8), null); return; }
    if (h === '#cv' && S.view !== 'cv') { S.view = 'cv'; showView(); window.scrollTo(0, 0); return; }
    if (h === '#proyek' && S.view !== 'proyek') { S.view = 'proyek'; showView(); window.scrollTo(0, 0); return; }
    if ((h === '#home' || h === '' || h === '#') && S.view !== 'home') { S.view = 'home'; showView(); window.scrollTo(0, 0); }
  }

  /* ------------------------------------------------------------ init */
  function init() {
    collect();
    PAL.items = JSON.parse(($('#pdata') || { textContent: '[]' }).textContent);
    bind();
    peekInit();
    logSvgInit();
    initChart();
    $$('.rv-g').forEach(function (g) {
      $$('.rv', g).forEach(function (el, i) { el.style.setProperty('--d', Math.min(i, 6) * 55 + 'ms'); });
    });
    /* pop physics */
    $$('.snd,.pcard,.cert').forEach(function (el) { pop(el); });
    var pbtn = $('#palBtn');
    /* initials */
    showView();
    langAttrs();
    revIn();
    if (S.net) S.net();
    var h = location.hash || '';
    if (h.indexOf('#proyek-') === 0) { setTimeout(function () { openProj(h.slice(8), null); }, 60); }
    else if (h === '#cv') { S.view = 'cv'; showView(); }
    else if (h === '#proyek') { S.view = 'proyek'; showView(); }
    setTimeout(function () { if (window.scrollY > 0) scrollFx(); }, 120);
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', init); else init();
})();
