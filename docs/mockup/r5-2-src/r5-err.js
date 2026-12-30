/* ==========================================================================
   r5-2-error · TERRA INCOGNITA / RUTE PUTUS — 403, 404, 410, 500, 502, 503
   ========================================================================== */
(function () {
  'use strict';
  var d = document, root = d.documentElement;
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };
  var raf = window.requestAnimationFrame.bind(window);
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)');
  var DATA = JSON.parse(($('#erdata') || { textContent: '[]' }).textContent);
  var NODES = [[70, 268], [196, 232], [318, 262], [438, 196]];
  var S = { lang: root.lang || 'id', pal: 'day', code: '404' };
  var TOT = 0, CUM = [], line = null, anim = 0;

  function len() {
    CUM = [0];
    for (var i = 1; i < NODES.length; i++) {
      CUM.push(CUM[i - 1] + Math.hypot(NODES[i][0] - NODES[i - 1][0], NODES[i][1] - NODES[i - 1][1]));
    }
    TOT = CUM[CUM.length - 1];
    line = $('#erLine');
    if (line) { line.style.strokeDasharray = TOT + ' ' + TOT; line.style.strokeDashoffset = TOT; }
  }

  function paint(frac) {
    if (!line) return;
    line.style.strokeDasharray = (frac * TOT).toFixed(1) + ' ' + TOT;
  }

  function draw(code, animate) {
    var e = DATA.filter(function (x) { return x.code === code; })[0] || DATA[0];
    var stop = e.stop, f = CUM[stop - 1] / TOT;
    if (anim) cancelAnimationFrame(anim);
    NODES.forEach(function (n, i) { var c = $('#erN' + i); if (!c) return; c.classList.toggle('is-on', i < stop); c.classList.toggle('is-stop', i === stop - 1); });
    var st = $('#erStop');
    if (st) { st.setAttribute('transform', 'translate(' + NODES[stop - 1][0] + ' ' + NODES[stop - 1][1] + ')'); }
    var hop = $('#erHop');
    if (hop) hop.textContent = 'HOP ' + ('0' + stop).slice(-2) + '/04';
    var rd = $('#erRead');
    if (rd) rd.innerHTML = '<b>hop ' + ('0' + stop).slice(-2) + '/04</b> &middot; ' + e.e[S.lang];
    if (!animate || RM.matches) { paint(f); return; }
    var t0 = 0, dur = 900;
    function step(t) {
      if (!t0) t0 = t;
      var k = Math.min(1, (t - t0) / dur);
      var ee = 1 - Math.pow(1 - k, 2);
      paint(f * ee);
      if (k < 1) anim = raf(step);
    }
    paint(0);
    anim = raf(step);
  }

  function setText(code) {
    var e = DATA.filter(function (x) { return x.code === code; })[0] || DATA[0];
    S.code = e.code;
    var c = $('#erCode'); if (c) c.textContent = e.code;
    var t = $('#erT'); if (t) t.textContent = e.t[S.lang];
    var p = $('#erP'); if (p) p.textContent = e.p[S.lang];
    d.title = e.code + ' \u2014 Terra Incognita';
    $$('.ecode').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.code === e.code ? 'true' : 'false'); });
    draw(e.code, false);
  }

  function setCode(code, animate) {
    var e = DATA.filter(function (x) { return x.code === code; })[0];
    if (!e) e = DATA[0];
    setText(e.code);
    if (animate) draw(e.code, true);
    if (history.replaceState) history.replaceState(null, '', location.pathname + '?code=' + e.code);
  }

  function setLang(l) {
    S.lang = l;
    root.lang = l;
    $$('.langbtn').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.lang === l ? 'true' : 'false'); });
    var z = $('#erZone'); if (z) z.textContent = l === 'en' ? 'UNCHARTED ZONE' : 'ZONA TIDAK DIKENAL';
    var e = DATA.filter(function (x) { return x.code === S.code; })[0] || DATA[0];
    var c = $('#erCode'); if (c) c.textContent = e.code;
    var t = $('#erT'); if (t) t.textContent = e.t[l];
    var p = $('#erP'); if (p) p.textContent = e.p[l];
    var rd = $('#erRead');
    if (rd) rd.innerHTML = '<b>hop ' + ('0' + e.stop).slice(-2) + '/04</b> &middot; ' + e.e[l];
  }

  function setPal(p) {
    S.pal = p;
    if (p === 'day') root.removeAttribute('data-pal'); else root.setAttribute('data-pal', p);
    $$('.palctl button').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.pal === p ? 'true' : 'false'); });
  }

  d.addEventListener('click', function (ev) {
    var cb = ev.target.closest('.ecode');
    if (cb) { setCode(cb.dataset.code, false); draw(cb.dataset.code, true); cb.focus(); return; }
    var rp = ev.target.closest('#replay');
    if (rp) { draw(S.code, true); return; }
    var pl = ev.target.closest('.palctl button[data-pal]');
    if (pl) { setPal(pl.dataset.pal); return; }
    var lb = ev.target.closest('.langbtn');
    if (lb) { setLang(lb.dataset.lang); return; }
  });

  function init() {
    len();
    var m = (location.search.match(/[?&]code=(40[0-9]|41[0-9]|50[0-9])/) || [])[1] || (location.hash || '').replace('#', '');
    if (!DATA.filter(function (x) { return x.code === m; }).length) m = '404';
    setLang(S.lang);
    setCode(m, false);
    draw(m, true);
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', init); else init();
})();
