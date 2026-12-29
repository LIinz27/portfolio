/* r4-error.js — KONSOL SHIFT · halaman alarm (404 dkk) */
(function () {
  'use strict';

  var root = document.documentElement;
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var G = window.gsap;
  var D = window.R4D;
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)');
  var S = { lang: root.dataset.lang === 'en' ? 'en' : 'id', code: '404', t0: performance.now(), tok: 0 };

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function pad2(n) { return n < 10 ? '0' + n : '' + n; }
  function hms(d) { return pad2(d.getUTCHours()) + ':' + pad2(d.getUTCMinutes()) + ':' + pad2(d.getUTCSeconds()); }
  function clamp(v, a, b) { return v < a ? a : (v > b ? b : v); }
  function vis(el) { var sp = el.querySelector('[data-l="' + S.lang + '"]'); return (sp ? sp.textContent : el.textContent).replace(/\s+/g, ' ').trim(); }

  function errData(code) { return D.err.filter(function (e) { return e.code === code; })[0] || D.err[0]; }

  /* ---------- split kecil untuk angka kode ---------- */
  function splitCode(el, txt) {
    el.innerHTML = '';
    var w = document.createElement('span'); w.className = 'w';
    var i = document.createElement('span'); i.className = 'wi'; i.textContent = txt;
    w.appendChild(i); el.appendChild(w);
    return i;
  }

  function showCode(code, animate) {
    var d = errData(code);
    S.code = d.code;
    $$('.codeb').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.code === d.code)); });
    $('#errT').textContent = d.t[S.lang];
    $('#errP').textContent = d.p[S.lang];
    $('#teleAlarm').textContent = d.code;
    document.title = d.code + ' · ALARM · KONSOL SHIFT · r4 (mockup lokal)';
    $('#telePanel').textContent = 'ALARM · HOP ' + d.stop + '/' + D.hops.length;
    var hc = $('#clkHop'); if (hc) hc.textContent = String(D.hops.length);
    document.title = d.code + ' · ALARM · KONSOL SHIFT · r4 (mockup lokal)';
    var wi = splitCode($('#errCode'), d.code);
    if (animate && !RM.matches && G) {
      G.fromTo(wi, { yPercent: 108 }, { yPercent: 0, duration: 0.62, ease: 'expo.out' });
    }
    drawTrace(d, animate);
    startAlarmLog(d, animate);
    if (history.replaceState) history.replaceState(null, '', '#' + d.code);
  }

  /* ---------- trace: 5 hop, paket berjalan, berhenti di hop yang gagal ---------- */
  function drawTrace(d, animate) {
    var trace = $('#trace'), fill = $('#traceFill'), pkt = $('#pkt'), read = $('#traceRead');
    var hops = $$('.hop', trace);
    var stop = d.stop; // 1-based
    hops.forEach(function (h, i) {
      var n = i + 1;
      h.classList.toggle('is-ok', n < stop);
      h.classList.toggle('is-stop', n === stop);
      h.classList.toggle('is-off', n > stop);
    });
    var tr = trace.getBoundingClientRect();
    var line = $('.trace-line', trace).getBoundingClientRect();
    var stopDot = $('.hop[data-hop="' + stop + '"] .hop-dot').getBoundingClientRect();
    var frac = clamp((stopDot.left + stopDot.width / 2 - line.left) / line.width, 0, 1);
    var x0 = line.left - tr.left + 8, x1 = line.left - tr.left + line.width * frac;

    if (RM.matches || !G) {
      if (fill) fill.style.transform = 'scaleX(' + frac + ')';
      if (pkt) pkt.style.opacity = 0;
    } else {
      if (fill) { G.set(fill, { transformOrigin: '0 50%', scaleX: 0 }); }
      if (pkt) { G.set(pkt, { x: x0, opacity: 0, scale: 0.6 }); }
      G.killTweensOf([fill, pkt].filter(Boolean));
      var tl = G.timeline();
      if (fill) tl.to(fill, { scaleX: frac, duration: 0.34 * stop, ease: 'power1.inOut' }, 0);
      if (pkt) {
        tl.to(pkt, { opacity: 1, scale: 1, duration: 0.14, ease: 'power2.out' }, 0)
          .to(pkt, { x: x1, duration: 0.34 * stop, ease: 'power1.inOut' }, 0)
          .to(pkt, { scale: 1.5, duration: 0.16, ease: 'power2.out' }, 0.34 * stop)
          .to(pkt, { scale: 1.15, duration: 0.3, ease: 'power2.out' }, 0.34 * stop + 0.16);
      }
    }
    var h = D.hops[stop - 1];
    read.className = 'trace-read' + (d.stop === D.hops.length || true ? ' is-alarm' : '');
    read.innerHTML = 'hop <b>' + pad2(stop) + '/' + pad2(D.hops.length) + '</b> · <b>' + esc(h.t[S.lang]) + '</b> — ' + esc(h.s[S.lang]) + ' · ' + esc(d.end[S.lang]);
    read.setAttribute('data-stop', String(stop));
    read.setAttribute('data-x', String(Math.round(x1)));
  }

  /* ---------- alarm log ---------- */
  function alarmLines(d) {
    var lines = [];
    lines.push({ lv: 'alarm', lvTxt: 'ALARM', txt: d.code + ' ' + d.en.toUpperCase() });
    lines.push({ lv: 'info', lvTxt: 'REQ', txt: 'GET ' + (S.lang === 'en' ? '/not-found' : '/tidak-ada') + ' · ' + (S.lang === 'en' ? 'no matching route' : 'rute tidak cocok') });
    var ms = 9;
    for (var i = 1; i <= d.stop; i++) {
      var h = D.hops[i - 1];
      ms += 3 + i * 2;
      if (i < d.stop) lines.push({ lv: 'ok', lvTxt: 'HOP', txt: pad2(i) + '/' + pad2(D.hops.length) + ' ' + h.t[S.lang].toUpperCase() + ' · ok · ' + ms + ' ms' });
      else lines.push({ lv: 'alarm', lvTxt: 'STOP', txt: pad2(i) + '/' + pad2(D.hops.length) + ' ' + h.t[S.lang].toUpperCase() + ' · ' + d.end[S.lang] });
    }
    lines.push({ lv: 'info', lvTxt: 'INFO', txt: (S.lang === 'en' ? 'back: home · projects · cv' : 'kembali: beranda · proyek · cv') });
    return lines;
  }

  function alarmFit(body) {
    if (!body) return;
    var avail = body.clientHeight - 30;
    if (avail <= 0) return;
    var kids = Array.prototype.slice.call(body.children);
    var acc = 0;
    for (var i = kids.length - 1; i >= 0; i--) {
      var el = kids[i];
      el.classList.remove('is-clip');
      var h = el.offsetHeight;
      if (i < kids.length - 1 && acc + h > avail) el.classList.add('is-clip'); else acc += h;
    }
  }

  function mkLine(l, withCur) {
    var row = document.createElement('div');
    row.className = 'lg ' + l.lv + ' is-new';
    var t = document.createElement('span'); t.className = 'lg-t'; t.textContent = hms(new Date());
    var lv = document.createElement('span'); lv.className = 'lg-lv ' + l.lv; lv.textContent = l.lvTxt;
    var x = document.createElement('span'); x.className = 'lg-x'; x.textContent = l.txt;
    if (withCur) { var c = document.createElement('span'); c.className = 'cur'; x.appendChild(c); }
    row.appendChild(t); row.appendChild(lv); row.appendChild(x);
    return row;
  }

  function startAlarmLog(d, animate) {
    var body = $('#alarmBody'); if (!body) return;
    body.innerHTML = '';
    var myTok = ++S.tok;
    var lines = alarmLines(d);
    if (RM.matches || !animate) {
      lines.forEach(function (l) { body.appendChild(mkLine(l, false)); });
      alarmFit(body);
      return;
    }
    var i = 0;
    function next() {
      if (S.tok !== myTok) return;
      if (i >= lines.length) return;
      var L = lines[i];
      if (i < 2) {
        body.appendChild(mkLine(L, false));
        alarmFit(body);
        i++; setTimeout(next, 80); return;
      }
      var row = mkLine({ lv: L.lv, lvTxt: L.lvTxt, txt: '' }, true);
      body.appendChild(row);
      var txt = row.querySelector('.lg-x'), cur = txt.querySelector('.cur');
      var ci = 0;
      (function step() {
        if (S.tok !== myTok) return;
        ci++;
        txt.textContent = L.txt.slice(0, ci);
        if (ci < L.txt.length) setTimeout(step, 7);
        else { if (cur) cur.remove(); alarmFit(body); i++; setTimeout(next, 110); }
      })();
    }
    next();
  }

  /* ---------- clock ---------- */
  function clock() {
    var d = new Date();
    var cu = $('#clkUtc'); if (cu) cu.textContent = hms(d);
    var cs = $('#clkShift'); if (cs) cs.textContent = hms(new Date(performance.now() - S.t0));
    var lc = $('#logClock'); if (lc) lc.textContent = 'UTC ' + hms(d);
  }
  function ttfb() {
    try {
      var n = performance.getEntriesByType('navigation')[0];
      var el = $('#clkTtfb');
      if (el) el.textContent = (n && n.responseStart > 0 ? Math.max(1, Math.round(n.responseStart - n.requestStart)) : '—') + ' ms';
    } catch (e) { /* noop */ }
  }

  /* ---------- lang ---------- */
  function setLang(l) {
    l = l === 'en' ? 'en' : 'id';
    if (l === S.lang) return;
    S.lang = l; root.dataset.lang = l; root.lang = l;
    $$('.lang button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.lang === l)); });
    document.dispatchEvent(new CustomEvent('r4:lang'));
  }

  document.addEventListener('r4:lang', function () {
    var d = errData(S.code);
    $('#errT').textContent = d.t[S.lang];
    $('#errP').textContent = d.p[S.lang];
    drawTrace(d, false);
    startAlarmLog(d, false);
  });

  /* ---------- init ---------- */
  function init() {
    window.addEventListener('hashchange', function () {
      var c = (location.hash || '').replace(/^#/, '');
      if (D.err.some(function (e) { return e.code === c; }) && c !== S.code) showCode(c, true);
    });

    $$('.codeb').forEach(function (b) { b.addEventListener('click', function () { if (b.dataset.code !== S.code) showCode(b.dataset.code, true); }); });
    $$('.hop button').forEach(function (b) {
      var i = +b.closest('.hop').dataset.hop;
      var say = function () {
        var h = D.hops[i - 1], d = errData(S.code);
        var read = $('#traceRead');
        var st = i < d.stop ? 'ok' : (i === d.stop ? (S.lang === 'en' ? 'stops here' : 'berhenti di sini') : (S.lang === 'en' ? 'never reached' : 'tidak pernah tercapai'));
        read.className = 'trace-read' + (i >= d.stop ? ' is-alarm' : '');
        read.innerHTML = 'hop <b>' + pad2(i) + '/' + pad2(D.hops.length) + '</b> · <b>' + esc(h.t[S.lang]) + '</b> — ' + esc(h.s[S.lang]) + ' · ' + st;
      };
      b.addEventListener('pointerenter', say);
      b.addEventListener('focus', say);
    });
    $$('.lang button').forEach(function (b) { b.addEventListener('click', function () { setLang(b.dataset.lang); }); });
    var rp = $('#traceReplay');
    if (rp) rp.addEventListener('click', function () { var d = errData(S.code); drawTrace(d, true); startAlarmLog(d, true); });

    var start = (location.hash || '').replace(/^#/, '');
    var code = D.err.some(function (e) { return e.code === start; }) ? start : '404';
    clock(); ttfb(); setInterval(clock, 1000);
    showCode(code, false);
    if (!RM.matches && G) {
      G.fromTo($('#errT'), { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.5, ease: 'power3.out', delay: 0.25 });
      G.fromTo($('#errP'), { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.5, ease: 'power3.out', delay: 0.33 });
      G.fromTo($('.err-acts'), { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.5, ease: 'power3.out', delay: 0.41 });
    }
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
