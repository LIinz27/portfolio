/* ==========================================================================
   r5-3 · KALIBER error — CALIBRE NOT FOUND (403–503), satu templat
   Jam berhenti, gigi macet, tombol putar ulang.
   ========================================================================== */
(function () {
  'use strict';
  var d = document, root = d.documentElement;
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };
  var raf = window.requestAnimationFrame.bind(window);
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)');
  function calm() { return RM.matches; }
  var CODES = JSON.parse(($('#erdata') || { textContent: '[]' }).textContent);
  var ST = { lang: root.lang || 'id', code: '404', run: 0 };

  var E = {};
  function el() {
    E.t = $('#erT'); E.p = $('#erP'); E.state = $('#erState'); E.code = $('#erCode');
    E.sec = $('#eSec'); E.min = $('#eMin'); E.hr = $('#eHr'); E.esc = $('#eEsc'); E.fork = $('#eFork');
    E.crown = $('#eCrown'); E.jam = $('#eJam'); E.shake = $('#eShake'); E.apt = $('#eApt');
  }
  function byCode(c) {
    for (var i = 0; i < CODES.length; i++) if (CODES[i].code === c) return CODES[i];
    return CODES[0];
  }
  function titleNow(c) {
    var t = c.t[ST.lang];
    d.title = c.code + ' \u2014 ' + t + ' \u00b7 Muhammad Dasril Asdar';
  }
  function dialStatic(c) {
    /* posisi berhenti: jarum detik & jam menunjuk detik yang "macet" */
    var secA = c.secDeg, minA = 0, hrA = 0;
    if (E.sec) E.sec.setAttribute('transform', 'rotate(' + secA + ' 230 230)');
    if (E.min) E.min.setAttribute('transform', 'rotate(' + minA + ' 230 230)');
    if (E.hr) E.hr.setAttribute('transform', 'rotate(' + hrA + ' 230 230)');
    if (E.esc) E.esc.setAttribute('transform', 'rotate(' + c.escDeg + ' 230 382)');
    if (E.fork) E.fork.setAttribute('transform', 'rotate(' + c.forkDeg + ' 230 356)');
    if (E.crown) E.crown.setAttribute('transform', 'rotate(0 462 230)');
    if (E.apt) E.apt.textContent = 'ERR ' + c.code;
    if (E.jam) E.jam.setAttribute('opacity', '1');
    if (E.state) E.state.textContent = stateText(c);
  }
  function stateText(c) {
    var pre = ST.lang === 'id' ? ('macet di beat 0' + c.beat + '/08') : ('jammed at beat 0' + c.beat + '/08');
    var tail = c.s ? c.s[ST.lang] : (ST.lang === 'id' ? 'roda keseimbangan berhenti' : 'balance wheel stopped');
    return pre + ' \u00b7 ' + tail;
  }
  function render(c, keepDial) {
    ST.code = c.code;
    if (E.code) E.code.textContent = c.code;
    if (E.t) E.t.textContent = c.t[ST.lang];
    if (E.p) E.p.textContent = c.p[ST.lang];
    $$('.ecode').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.code === c.code ? 'true' : 'false'); });
    titleNow(c);
    if (!keepDial) dialStatic(c);
  }
  function replay() {
    var c = byCode(ST.code);
    if (ST.run) { cancelAnimationFrame(ST.run); ST.run = 0; }
    if (calm()) { dialStatic(c); return; }
    if (E.jam) E.jam.setAttribute('opacity', '0');
    if (E.state) E.state.textContent = ST.lang === 'id' ? 'memutar ulang mesin\u2026' : 'rewinding the movement\u2026';
    var t0 = 0, DUR = 1150, beats = 0, lastBeat = -1;
    function frame(t) {
      if (!t0) t0 = t;
      var k = t - t0, p = Math.min(1, k / DUR);
      /* 0–280ms: mahkota diputar */
      var ca = 150 * Math.min(1, k / 280);
      if (E.crown) E.crown.setAttribute('transform', 'rotate(' + ca.toFixed(1) + ' 462 230)');
      /* 280–880ms: escapement melangkah 8 beat/detik (4 beat), jarum detik ikut 2 langkah */
      if (k > 280 && k < 900) {
        beats = Math.floor((k - 280) / 125);
        if (beats !== lastBeat) {
          lastBeat = beats;
          var ea = c.escDeg - (4 - beats) * 12;
          if (E.esc) E.esc.setAttribute('transform', 'rotate(' + ea + ' 230 382)');
          if (E.fork) E.fork.setAttribute('transform', 'rotate(' + (beats % 2 ? 8 : -8) + ' 230 356)');
          var sb = Math.floor(beats / 2);
          if (E.sec) E.sec.setAttribute('transform', 'rotate(' + (c.secDeg - (2 - sb) * 6) + ' 230 230)');
        }
      }
      /* 900–1150ms: macet — sentak kecil lalu diam */
      if (k >= 900) {
        var q = Math.min(1, (k - 900) / 250);
        var sh = (1 - q) * 3;
        if (E.shake) E.shake.setAttribute('transform', 'translate(' + (Math.sin(q * 22) * sh).toFixed(2) + ' ' + (Math.cos(q * 17) * sh * 0.6).toFixed(2) + ')');
        if (E.esc) E.esc.setAttribute('transform', 'rotate(' + c.escDeg + ' 230 382)');
        if (E.fork) E.fork.setAttribute('transform', 'rotate(' + c.forkDeg + ' 230 356)');
        if (E.sec) E.sec.setAttribute('transform', 'rotate(' + c.secDeg + ' 230 230)');
        if (q >= 1) {
          if (E.shake) E.shake.setAttribute('transform', 'translate(0 0)');
          if (E.jam) E.jam.setAttribute('opacity', '1');
          if (E.state) E.state.textContent = stateText(c);
          ST.run = 0;
          return;
        }
      }
      ST.run = raf(frame);
    }
    ST.run = raf(frame);
  }
  function pick(code, push) {
    var c = byCode(code);
    render(c);
    if (E.state) E.state.textContent = stateText(c);
    if (push) { try { history.replaceState(null, '', '?code=' + c.code); } catch (e) {} }
  }
  function setLang(l) {
    ST.lang = l;
    root.lang = l;
    $$('.langbtn').forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.lang === l ? 'true' : 'false'); });
    $$('[data-ai]').forEach(function (n) { n.setAttribute('aria-label', l === 'en' ? (n.dataset.ae || n.dataset.ai) : n.dataset.ai); });
    render(byCode(ST.code), true);
    var c0 = byCode(ST.code);
    if (!ST.run && E.state) E.state.textContent = stateText(c0);
  }
  function init() {
    el();
    var m = /[?&]code=(\d{3})/.exec(location.search);
    var h = (location.hash || '').replace('#', '');
    var want = m ? m[1] : (/^\d{3}$/.test(h) ? h : (root.getAttribute('data-code') || '404'));
    if (!byCode(want) || byCode(want).code !== want) want = '404';
    render(byCode(want));
    pick(want, false);
    $$('.ecode').forEach(function (b) {
      b.addEventListener('click', function () { pick(b.dataset.code, true); });
    });
    var rp = $('#replay'); if (rp) rp.addEventListener('click', replay);
    $$('.langbtn').forEach(function (b) { b.addEventListener('click', function () { setLang(b.dataset.lang); }); });
    window.addEventListener('hashchange', function () {
      var c = (location.hash || '').replace('#', '');
      if (/^\d{3}$/.test(c)) pick(c, false);
    });
    if (!calm()) replay();
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', init); else init();
})();
