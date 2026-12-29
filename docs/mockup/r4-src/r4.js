/* r4.js — KONSOL SHIFT · interaksi & animasi (GSAP 3.13.0, inline di berkas yang sama) */
(function () {
  'use strict';

  var root = document.documentElement;
  var $ = function (s, el) { return (el || document).querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || document).querySelectorAll(s)); };
  var G = window.gsap;
  var D = window.R4D;
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)');
  var FINE = window.matchMedia('(pointer: fine)');
  var S = { lang: root.dataset.lang === 'en' ? 'en' : 'id', view: 'home', busy: false, filter: 'all', skill: null, t0: performance.now(), veilTok: 0, logTok: 0 };

  if (!G) root.classList.add('no-anim');

  /* ------------------------------------------------------------------ util */

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function pad2(n) { return n < 10 ? '0' + n : '' + n; }
  function hms(d) { return pad2(d.getUTCHours()) + ':' + pad2(d.getUTCMinutes()) + ':' + pad2(d.getUTCSeconds()); }
  function vis(el) {
    if (!el) return '';
    var sp = el.querySelector('[data-l="' + S.lang + '"]');
    return (sp ? sp.textContent : el.textContent).replace(/\s+/g, ' ').trim();
  }
  function numFmt(v, dec) { return dec ? v.toFixed(dec) : String(Math.round(v)); }
  function clamp(v, a, b) { return v < a ? a : (v > b ? b : v); }

  function toast(msg) {
    var t = $('#toast'); if (!t) return;
    t.textContent = msg; t.classList.add('is-on');
    clearTimeout(toast._t); toast._t = setTimeout(function () { t.classList.remove('is-on'); }, 2100);
  }

  function copyText(txt, msg) {
    var done = function () { toast(msg); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(txt).then(done, function () { fallbackCopy(txt); done(); });
    else { fallbackCopy(txt); done(); }
  }
  function fallbackCopy(txt) {
    try { var ta = document.createElement('textarea'); ta.value = txt; ta.style.position = 'fixed'; ta.style.left = '-999px'; document.body.appendChild(ta); ta.select(); document.execCommand('copy'); ta.remove(); } catch (e) { /* noop */ }
  }

  /* ------------------------------------------------------------------ split + reveal */

  function splitWords(el) {
    var walk = function (node) {
      Array.prototype.slice.call(node.childNodes).forEach(function (n) {
        if (n.nodeType === 3) {
          var txt = n.textContent;
          if (!txt.trim()) return;
          var frag = document.createDocumentFragment();
          txt.split(/(\s+)/).forEach(function (part) {
            if (!part) return;
            if (/^\s+$/.test(part)) { frag.appendChild(document.createTextNode(' ')); return; }
            var w = document.createElement('span'); w.className = 'w';
            var i = document.createElement('span'); i.className = 'wi'; i.textContent = part;
            w.appendChild(i); frag.appendChild(w);
          });
          n.parentNode.replaceChild(frag, n);
        } else if (n.nodeType === 1 && n.tagName !== 'BR' && !n.classList.contains('w')) walk(n);
      });
    };
    walk(el);
    return $$('.wi', el);
  }

  var rvEls = [];
  function armReveals() {
    $$('.rv').forEach(function (el) {
      if (!RM.matches && G) G.set(el, { opacity: 0, y: 14 });
      rvEls.push(el);
    });
    $$('[data-split]').forEach(function (el) {
      el.__wi = splitWords(el);
      if (!RM.matches && G) G.set(el.__wi, { yPercent: 108 });
      rvEls.push(el);
    });
    $$('[data-count]').forEach(function (el) {
      if (!RM.matches && G) el.textContent = numFmt(0, +el.dataset.dec || 0);
      rvEls.push(el);
    });
    $$('[data-grow]').forEach(function (el) {
      if (!RM.matches && G) el.style.setProperty('--v', 0);
      rvEls.push(el);
    });
    $$('.pline').forEach(function (el) { rvEls.push(el); });
  }

  function runCount(el) {
    var to = parseFloat(el.dataset.count), dec = +el.dataset.dec || 0, suf = el.dataset.suf || '';
    if (RM.matches || !G) { el.textContent = numFmt(to, dec) + suf; return; }
    var o = { v: 0 };
    G.to(o, {
      v: to, duration: 1.05, ease: 'power2.out',
      onUpdate: function () { el.textContent = numFmt(o.v, dec) + suf; },
      onComplete: function () { el.textContent = numFmt(to, dec) + suf; }
    });
  }

  function rvDelay(el) {
    var p = el.parentNode; if (!p) return 0;
    var sibs = Array.prototype.filter.call(p.children, function (c) { return c.classList && c.classList.contains('rv'); });
    var i = sibs.indexOf(el);
    return Math.min(i < 0 ? 0 : i, 6) * 0.055;
  }

  function reveal(el) {
    if (el.__done) return; el.__done = true;
    if (el.hasAttribute('data-split')) {
      if (!RM.matches && G) G.to(el.__wi, { yPercent: 0, duration: 0.8, ease: 'expo.out', stagger: 0.045, overwrite: true });
      else el.__wi.forEach(function (w) { w.style.transform = 'none'; });
    } else if (el.hasAttribute('data-count')) {
      runCount(el);
    } else if (el.hasAttribute('data-grow')) {
      el.style.setProperty('--v', el.dataset.grow);
    } else if (el.classList.contains('pline')) {
      el.classList.add('is-in');
    } else if (!RM.matches && G) {
      G.to(el, { opacity: 1, y: 0, duration: 0.5, ease: 'power3.out', delay: rvDelay(el) });
    } else {
      el.style.opacity = 1; el.style.transform = 'none';
    }
  }

  function checkReveals() {
    var vh = window.innerHeight;
    for (var i = 0; i < rvEls.length; i++) {
      var el = rvEls[i];
      if (el.__done) continue;
      var r = el.getBoundingClientRect();
      if (!r.width && !r.height) continue;
      if (r.top < vh * 0.9) reveal(el);
    }
  }

  /* ------------------------------------------------------------------ telemetry strip */

  var T = { ttfb: null, panelEl: null };

  function setupTelemetry() {
    T.panelEl = $('#telePanel');
    // TTFB nyata dari Navigation Timing (tidak ada angka karangan di telemetry).
    try {
      var n = performance.getEntriesByType('navigation')[0];
      if (n && n.responseStart > 0) T.ttfb = Math.max(1, Math.round(n.responseStart - n.requestStart));
    } catch (e) { /* noop */ }
    var tt = $('#clkTtfb'); if (tt) tt.textContent = (T.ttfb === null ? '—' : T.ttfb) + ' ms';

    var tick = function () {
      var d = new Date();
      var cu = $('#clkUtc'); if (cu) cu.textContent = hms(d);
      var cs = $('#clkShift'); if (cs) cs.textContent = hms(new Date(performance.now() - S.t0));
      var lc = $('#logClock'); if (lc) lc.textContent = 'UTC ' + hms(d);
    };
    tick();
    setInterval(tick, 1000);

    // status tautan: navigator.onLine nyata + event online/offline
    var setLink = function (on) {
      var dot = $('#dotLink'), tx = $('#linkTxt');
      if (dot) { dot.className = 'dot dot-live ' + (on ? 'dot-sig' : 'dot-alarm'); }
      if (tx) {
        tx.innerHTML = on
          ? (S.lang === 'en' ? 'LINK <em style="color:var(--sig)">UP</em>' : 'TAUTAN <em style="color:var(--sig)">UP</em>')
          : (S.lang === 'en' ? 'LINK <em style="color:var(--alarm)">DOWN</em>' : 'TAUTAN <em style="color:var(--alarm)">PUTUS</em>');
      }
    };
    setLink(navigator.onLine !== false);
    window.addEventListener('online', function () { setLink(true); });
    window.addEventListener('offline', function () { setLink(false); });
    document.addEventListener('r4:lang', function () { setLink(navigator.onLine !== false); });
  }

  /* ------------------------------------------------------------------ veil, view, lang, hash */

  function withVeil(label, fn) {
    var veil = $('#veil'), vt = $('#veilTxt');
    if (RM.matches || !G || !veil) { fn(); return; }
    vt.textContent = label;
    veil.classList.add('is-on');
    var myTok = ++S.veilTok;
    G.killTweensOf(veil);
    G.set(veil, { yPercent: -101 });
    G.to(veil, {
      yPercent: 0, duration: 0.18, ease: 'expo.out', overwrite: 'auto',
      onComplete: function () {
        if (myTok !== S.veilTok) return;
        fn();
        G.to(veil, {
          yPercent: 101, duration: 0.17, ease: 'power3.inOut', delay: 0.02, overwrite: 'auto',
          onComplete: function () {
            if (myTok !== S.veilTok) return;
            G.set(veil, { yPercent: -101 });
            veil.classList.remove('is-on');
          }
        });
      }
    });
  }

  var VIEWS = ['home', 'proyek', 'cv'];
  var VL = { home: 'BERANDA', proyek: 'PROYEK', cv: 'CV' };

  function markNav(v) {
    $$('.nav-a').forEach(function (a) {
      if (a.dataset.v === v) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
    });
  }

  function paintView(v) {
    S.view = v;
    root.dataset.view = v;
    VIEWS.forEach(function (k) { var el = $('#v-' + k); if (el) el.hidden = k !== v; });
    markNav(v);
    window.scrollTo(0, 0);
    afterPaint();
  }

  function go(v, opts) {
    opts = opts || {};
    if (VIEWS.indexOf(v) < 0) v = 'home';
    if (S.busy) return;
    if (v === S.view) { if (opts.top) window.scrollTo({ top: 0, behavior: RM.matches ? 'auto' : 'smooth' }); return; }
    if (opts.instant || RM.matches || !G) { paintView(v); return; }
    S.busy = true;
    withVeil('MEMUAT · ' + VL[v], function () { paintView(v); });
    setTimeout(function () { S.busy = false; }, 420);
  }

  function setLang(l) {
    l = l === 'en' ? 'en' : 'id';
    if (l === S.lang) return;
    var apply = function () {
      S.lang = l;
      root.dataset.lang = l; root.lang = l;
      $$('.lang button').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.lang === l)); });
      document.dispatchEvent(new CustomEvent('r4:lang'));
      afterPaint();
    };
    if (RM.matches || !G) apply(); else withVeil('BAHASA · ' + l.toUpperCase(), apply);
  }

  function scrollToSec(id) {
    var el = document.getElementById(id); if (!el) return;
    el.scrollIntoView({ behavior: RM.matches ? 'auto' : 'smooth', block: 'start' });
  }

  function openFromHash() {
    var raw = (location.hash || '').replace(/^#/, '');
    if (!raw) return false;
    if (raw.indexOf('proyek-') === 0) {
      if (S.view !== 'proyek') paintView('proyek');
      openProj(raw.slice(7), false);
      return true;
    }
    if (VIEWS.indexOf(raw) >= 0) { if (S.view !== raw) paintView(raw); return true; }
    var el = document.getElementById(raw);
    if (el && el.closest('#v-home') && S.view !== 'home') paintView('home');
    if (el) setTimeout(function () { scrollToSec(raw); }, 60);
    return false;
  }

  /* ------------------------------------------------------------------ hero log (typewriter) */

  var LOG = { src: [], typing: false, hbTimer: null };

  function logSource() {
    var body = $('#logBody'); if (!body) return [];
    return $$('.lg', body).map(function (el) {
      var lv = 'info';
      ['ok', 'warn', 'alarm', 'cmd'].forEach(function (k) { if (el.classList.contains(k)) lv = k; });
      var x = $('.lg-x', el);
      var sp = x ? x.querySelector('[data-l="id"]') : null;
      var spn = x ? x.querySelector('[data-l="en"]') : null;
      return { lv: lv, id: sp ? sp.textContent : (x ? x.textContent : ''), en: spn ? spn.textContent : '' };
    });
  }

  function logLine(lv, text, withCur) {
    var d = document.createElement('div');
    d.className = 'lg ' + lv + ' is-new';
    var t = document.createElement('span'); t.className = 'lg-t'; t.textContent = hms(new Date());
    var l = document.createElement('span'); l.className = 'lg-lv ' + lv; l.textContent = lv.toUpperCase();
    var x = document.createElement('span'); x.className = 'lg-x'; x.textContent = text;
    if (withCur) { var c = document.createElement('span'); c.className = 'cur'; x.appendChild(c); }
    d.appendChild(t); d.appendChild(l); d.appendChild(x);
    return d;
  }

  function logFit(body) {
    if (!body) return;
    var avail = body.clientHeight - 30;
    if (avail <= 0) return;
    var kids = Array.prototype.slice.call(body.children);
    var acc = 0;
    for (var i = kids.length - 1; i >= 0; i--) {
      var el = kids[i];
      el.classList.remove('is-clip');
      var h = el.offsetHeight;
      if (i < kids.length - 1 && acc + h > avail) el.classList.add('is-clip');
      else acc += h;
    }
  }

  function logAppend(body, node) {
    body.appendChild(node);
    while (body.children.length > 16) body.removeChild(body.firstElementChild);
    logFit(body);
  }

  function startLog() {
    var body = $('#logBody'); if (!body || !LOG.src.length) return;
    LOG.typing = false;
    clearTimeout(LOG.t); clearInterval(LOG.hbTimer);
    var myTok = ++S.logTok;
    var lang = S.lang;
    var lines = LOG.src.map(function (l) { return { lv: l.lv, text: lang === 'en' ? l.en : l.id }; });
    body.innerHTML = '';
    if (RM.matches) {
      lines.forEach(function (l) { logAppend(body, logLine(l.lv, l.text, false)); });
      return;
    }
    var i = 0;
    var PRE = 4;
    function next() {
      if (S.logTok !== myTok) return;
      if (i >= lines.length) { heartbeat(); return; }
      var L = lines[i];
      if (i < PRE) {
        logAppend(body, logLine(L.lv, L.text, false));
        i++; setTimeout(next, 55); return;
      }
      var node = logLine(L.lv, '', true);
      logAppend(body, node);
      var txt = node.querySelector('.lg-x');
      var cur = txt.querySelector('.cur');
      var ci = 0;
      (function step() {
        if (S.logTok !== myTok) return;
        ci++;
        txt.textContent = L.text.slice(0, ci);
        if (cur) txt.appendChild(cur);
        if (ci < L.text.length) setTimeout(step, 8);
        else { if (cur) cur.remove(); logFit(body); i++; setTimeout(next, 130); }
      })();
    }
    function heartbeat() {
      if (S.logTok !== myTok) return;
      LOG.hbTimer = setInterval(function () {
        if (S.logTok !== myTok) { clearInterval(LOG.hbTimer); return; }
        var hbTxt = (S.lang === 'en' ? 'heartbeat · rtt ' : 'heartbeat · rtt ') + T.rtt + ' ms · ' + (S.lang === 'en' ? 'shift ' : 'shift ') + hms(new Date(performance.now() - S.t0));
        logAppend(body, logLine('info', hbTxt, false));
      }, 6500);
    }
    next();
  }

  /* ------------------------------------------------------------------ topologi (canvas 2D) */

  var TOPO = (function () {
    var cv = $('#topo'); if (!cv) return null;
    var ctx = cv.getContext('2d');
    var panel = cv.closest('.sec');
    var P = [[0.055, 0.78], [0.205, 0.52], [0.365, 0.26], [0.535, 0.30], [0.705, 0.14], [0.415, 0.76], [0.635, 0.62], [0.86, 0.66]];
    var E = [[0, 1], [1, 2], [2, 3], [3, 4], [1, 5], [5, 6], [6, 7], [6, 1]];
    var OFF = [[10, -22], [12, -24], [12, -24], [12, 26], [12, -24], [12, -22], [12, 28], [-14, 30]];
    var CURVE = [26, -22, 18, -16, -30, 26, 22, 30];
    var nodes = D.nodes;
    var W = 0, H = 0, dpr = 1, narrow = false;
    var prog = 0, target = 0, raf = 0, last = 0, alive = true;
    var pan = { x: 0, y: 0, vx: 0, vy: 0 }, drag = null, dragging = false;
    var hover = -1, pin = -1, read = $('#topoRead');
    var packets = [];
    var TH = [];
    E.forEach(function (e, k) {
      [e[0], e[1]].forEach(function (n) { var th = (k + 1) / E.length; if (TH[n] === undefined || th < TH[n]) TH[n] = th; });
    });

    function resize() {
      var r = cv.getBoundingClientRect();
      W = r.width; H = r.height;
      if (!W || !H) return;
      dpr = Math.min(2, window.devicePixelRatio || 1);
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      narrow = W < 620;
      if (!packets.length) {
        var n = narrow ? 3 : 5;
        for (var i = 0; i < n; i++) packets.push({ e: i % E.length, t: Math.random(), sp: 0.16 + Math.random() * 0.16, dir: i % 3 === 0 ? -1 : 1 });
      }
      draw();
    }

    function npos(i) { return [P[i][0] * W + pan.x, P[i][1] * H + pan.y]; }

    function ctrl(k) {
      var a = npos(E[k][0]), b = npos(E[k][1]);
      var mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2;
      var dx = b[0] - a[0], dy = b[1] - a[1];
      var len = Math.sqrt(dx * dx + dy * dy) || 1;
      var c = CURVE[k % CURVE.length];
      return [mx - dy / len * c, my + dx / len * c, a, b];
    }

    function bez(c, t) {
      var u = 1 - t;
      return [u * u * c[2][0] + 2 * u * t * c[0] + t * t * c[3][0], u * u * c[2][1] + 2 * u * t * c[1] + t * t * c[3][1]];
    }

    function draw() {
      if (!W || !H) return;
      ctx.clearRect(0, 0, W, H);
      var hi = hover >= 0 ? hover : pin;
      var built = Math.floor(prog * E.length + 0.0001);

      // edges
      for (var k = 0; k < E.length; k++) {
        var frac = clamp(prog * E.length - k, 0, 1);
        if (frac <= 0) continue;
        var c = ctrl(k);
        var on = hi >= 0 && (E[k][0] === hi || E[k][1] === hi);
        ctx.beginPath();
        ctx.moveTo(c[2][0], c[2][1]);
        var steps = Math.max(2, Math.round(28 * frac));
        for (var s = 1; s <= steps; s++) {
          var pt = bez(c, frac * s / steps);
          ctx.lineTo(pt[0], pt[1]);
        }
        ctx.lineWidth = on ? 1.6 : 1;
        ctx.strokeStyle = on ? 'rgba(109,240,166,.85)' : 'rgba(86,120,104,.55)';
        ctx.stroke();
      }

      // packets
      if (!RM.matches && prog > 0.999) {
        for (var pi = 0; pi < packets.length; pi++) {
          var pk = packets[pi];
          if (pk.e >= built) continue;
          var cc = ctrl(pk.e);
          var tt = pk.dir > 0 ? pk.t : 1 - pk.t;
          var pp = bez(cc, tt);
          ctx.beginPath(); ctx.arc(pp[0], pp[1], 5.5, 0, Math.PI * 2);
          ctx.fillStyle = 'rgba(109,240,166,.16)'; ctx.fill();
          ctx.beginPath(); ctx.arc(pp[0], pp[1], 2, 0, Math.PI * 2);
          ctx.fillStyle = '#8ffbbd'; ctx.fill();
        }
      }

      // nodes + labels
      for (var i = 0; i < nodes.length; i++) {
        var th = TH[i] === undefined ? 0 : TH[i];
        var sp = clamp((prog - th) / 0.05 + 1, 0, 1);
        if (prog <= 0) sp = 0;
        if (sp <= 0) continue;
        var pos = npos(i);
        var R = (narrow ? 4.2 : 5) * (0.6 + 0.4 * sp);
        var isHi = hi === i;
        ctx.beginPath(); ctx.arc(pos[0], pos[1], R + 5, 0, Math.PI * 2);
        ctx.fillStyle = isHi ? 'rgba(109,240,166,.14)' : 'rgba(9,12,11,.9)';
        ctx.fill();
        ctx.beginPath(); ctx.arc(pos[0], pos[1], R, 0, Math.PI * 2);
        ctx.fillStyle = isHi ? '#8ffbbd' : '#6df0a6';
        ctx.fill();
        if (!isHi) { ctx.beginPath(); ctx.arc(pos[0], pos[1], R + 0.5, 0, Math.PI * 2); ctx.strokeStyle = 'rgba(109,240,166,.35)'; ctx.lineWidth = 1; ctx.stroke(); }

        if (!narrow) {
          ctx.font = '500 10.5px "IBM Plex Mono", ui-monospace, monospace';
          ctx.textBaseline = 'middle';
          var lx = pos[0] + OFF[i][0], ly = pos[1] + OFF[i][1];
          var right = OFF[i][0] < 0;
          ctx.textAlign = right ? 'right' : 'left';
          ctx.fillStyle = isHi ? '#8ffbbd' : '#c0cbc2';
          ctx.fillText(nodes[i].no + '  ' + nodes[i].t[S.lang].toUpperCase(), lx, ly);
          ctx.fillStyle = '#6c7c72';
          ctx.font = '500 9.5px "IBM Plex Mono", ui-monospace, monospace';
          ctx.fillText(nodes[i].s[S.lang], lx, ly + 13);
        } else if (isHi) {
          ctx.font = '500 10px "IBM Plex Mono", ui-monospace, monospace';
          ctx.textAlign = 'center'; ctx.textBaseline = 'bottom';
          ctx.fillStyle = '#8ffbbd';
          ctx.fillText(nodes[i].no, pos[0], pos[1] - 12);
        }
      }
    }

    function loop(ts) {
      raf = 0;
      if (!alive) return;
      if (!last) last = ts;
      var dt = Math.min(0.05, (ts - last) / 1000); last = ts;
      if (!RM.matches) {
        prog += (target - prog) * Math.min(1, dt * 5.5);
        if (Math.abs(target - prog) < 0.0005) prog = target;
        for (var i = 0; i < packets.length; i++) {
          var p = packets[i]; p.t += p.sp * dt; if (p.t > 1) { p.t = 0; p.e = Math.floor(Math.random() * E.length); p.dir = Math.random() < 0.28 ? -1 : 1; }
        }
      }
      // pan inertia
      if (!drag) {
        if (Math.abs(pan.vx) > 0.05 || Math.abs(pan.vy) > 0.05) { pan.x += pan.vx; pan.y += pan.vy; pan.vx *= 0.93; pan.vy *= 0.93; }
        var lim = 78;
        if (pan.x > lim) { pan.x += (lim - pan.x) * 0.18; pan.vx = 0; }
        if (pan.x < -lim) { pan.x += (-lim - pan.x) * 0.18; pan.vx = 0; }
        if (pan.y > lim * 0.6) { pan.y += (lim * 0.6 - pan.y) * 0.18; pan.vy = 0; }
        if (pan.y < -lim * 0.6) { pan.y += (-lim * 0.6 - pan.y) * 0.18; pan.vy = 0; }
      }
      draw();
      raf = requestAnimationFrame(loop);
    }

    function kick() { if (!raf && alive && !RM.matches) { last = 0; raf = requestAnimationFrame(loop); } }
    function stop() { if (raf) cancelAnimationFrame(raf); raf = 0; }

    function setRead(i) {
      if (!read) return;
      if (i < 0) { read.innerHTML = (S.lang === 'en' ? 'node 01–08 · hover or focus a chip' : 'node 01–08 · arahkan kursor atau fokus ke chip'); return; }
      var n = nodes[i];
      read.innerHTML = '<b>NODE ' + n.no + '</b> ' + esc(n.t[S.lang]) + ' — ' + esc(n.s[S.lang]);
    }

    function setHover(i) { if (hover === i) return; hover = i; setRead(hover >= 0 ? hover : pin); kick(); draw(); }
    function setPin(i) {
      pin = i;
      $$('.nchip').forEach(function (c) { c.setAttribute('aria-pressed', String(+c.dataset.node === pin)); });
      setRead(pin >= 0 ? pin : -1);
      kick(); draw();
    }

    function hit(cx, cy) {
      var best = -1, bd = 9999;
      for (var i = 0; i < nodes.length; i++) {
        if (prog < (TH[i] === undefined ? 0 : TH[i]) - 0.01) continue;
        var p = npos(i), d = Math.abs(p[0] - cx) + Math.abs(p[1] - cy);
        if (d < bd) { bd = d; best = i; }
      }
      var lim = narrow ? 30 : 26;
      for (var j = 0; j < nodes.length; j++) {
        if (prog < (TH[j] === undefined ? 0 : TH[j]) - 0.01) continue;
        var q = npos(j), dd = Math.sqrt((q[0] - cx) * (q[0] - cx) + (q[1] - cy) * (q[1] - cy));
        if (dd < lim) return j;
      }
      return -1;
    }

    // pointer: hover + drag pan with inertia
    cv.addEventListener('pointermove', function (e) {
      var r = cv.getBoundingClientRect();
      var cx = e.clientX - r.left, cy = e.clientY - r.top;
      if (drag) {
        var nx = drag.px + (cx - drag.cx), ny = drag.py + (cy - drag.cy);
        pan.vx = (nx - pan.x) * 0.6; pan.vy = (ny - pan.y) * 0.6;
        pan.x = nx; pan.y = ny;
        if (Math.abs(cx - drag.cx) + Math.abs(cy - drag.cy) > 5) { dragging = true; cv.classList.add('is-drag'); }
        kick(); return;
      }
      if (e.pointerType !== 'mouse') return;
      var h = hit(cx, cy);
      if (h !== hover) setHover(h);
      cv.style.cursor = h >= 0 ? 'pointer' : 'grab';
    });
    cv.addEventListener('pointerdown', function (e) {
      if (e.button !== 0) return;
      var r = cv.getBoundingClientRect();
      drag = { cx: e.clientX - r.left, cy: e.clientY - r.top, px: pan.x, py: pan.y };
      dragging = false; pan.vx = 0; pan.vy = 0;
      try { cv.setPointerCapture(e.pointerId); } catch (err) { /* noop */ }
    });
    function endDrag() {
      if (!drag) return;
      var wasDrag = dragging;
      drag = null; dragging = false; cv.classList.remove('is-drag');
      if (!wasDrag) { /* klik: pin node di bawah kursor */ }
    }
    cv.addEventListener('pointerup', function (e) {
      var wasDrag = dragging;
      endDrag();
      if (!wasDrag) {
        var r = cv.getBoundingClientRect();
        var h = hit(e.clientX - r.left, e.clientY - r.top);
        setPin(h === pin ? -1 : h);
      }
    });
    cv.addEventListener('pointercancel', endDrag);
    cv.addEventListener('pointerleave', function () { if (!drag) setHover(-1); });

    // scroll → build progress
    function onScroll(vh) {
      if (!panel) return;
      var r = cv.getBoundingClientRect();
      if (RM.matches) { if (prog !== 1) { prog = 1; target = 1; draw(); } return; }
      target = clamp((vh * 0.92 - r.top) / (vh * 0.62), 0, 1);
      kick();
    }

    function setLang() { setRead(hover >= 0 ? hover : pin); draw(); }

    // chips
    $$('.nchip').forEach(function (c) {
      var i = +c.dataset.node;
      c.addEventListener('click', function () { setPin(pin === i ? -1 : i); });
      c.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') setHover(i); });
      c.addEventListener('pointerleave', function () { if (hover === i) setHover(-1); });
      c.addEventListener('focus', function () { setHover(i); });
      c.addEventListener('blur', function () { if (hover === i) setHover(-1); });
    });

    window.addEventListener('resize', resize);
    if (window.ResizeObserver) new ResizeObserver(resize).observe(cv);

    resize();
    if (RM.matches) { prog = 1; target = 1; draw(); }
    kick();

    return {
      onScroll: onScroll,
      setLang: setLang,
      resize: resize,
      when: function (rm) { if (rm) { stop(); prog = 1; target = 1; draw(); } else kick(); },
      info: function () { return { prog: Math.round(prog * 100) / 100, nodes: nodes.length, edges: E.length, pan: Math.round(pan.x) }; }
    };
  })();

  /* ------------------------------------------------------------------ peek (pratinjau ikut kursor) */

  var PEEK = { on: false, t: 0, x: null, y: null };

  function setupPeek() {
    var peek = $('#peek'); if (!peek) return;
    var F = { no: $('#peekNo'), yr: $('#peekYr'), st: $('#peekSt'), t: $('#peekT'), r: $('#peekR'), d: $('#peekD'), s: $('#peekStack') };
    function canShow() { return FINE.matches && window.innerWidth > 980 && !RM.matches && G; }
    function fill(p) {
      F.no.textContent = p.no; F.yr.textContent = p.year; F.st.textContent = p.cats.join(' · ');
      F.t.textContent = p.t[S.lang]; F.r.textContent = p.r[S.lang]; F.d.textContent = p.s[S.lang];
      F.s.textContent = p.stack;
    }
    function move(cx, cy) {
      var x = clamp(cx + 26, 8, window.innerWidth - 336);
      var y = clamp(cy + 22, 8, window.innerHeight - 190);
      PEEK.x(x); PEEK.y(y);
    }
    if (canShow()) {
      PEEK.x = G.quickTo(peek, 'x', { duration: 0.4, ease: 'power3.out' });
      PEEK.y = G.quickTo(peek, 'y', { duration: 0.4, ease: 'power3.out' });
    }
    $$('.tkt').forEach(function (row) {
      row.addEventListener('pointerenter', function (e) {
        if (!canShow() || e.pointerType !== 'mouse') return;
        var p = D.projects.filter(function (x) { return x.slug === row.dataset.slug; })[0]; if (!p) return;
        fill(p);
        var tok = ++PEEK.t;
        peek.classList.add('is-on');
        G.set(peek, { x: e.clientX + 26, y: e.clientY + 22, scale: 0.95, opacity: 0 });
        G.to(peek, { opacity: 1, scale: 1, duration: 0.24, ease: 'power3.out', overwrite: true });
        PEEK.on = true;
      });
      row.addEventListener('pointermove', function (e) {
        if (PEEK.on && PEEK.x) move(e.clientX, e.clientY);
      });
      row.addEventListener('pointerleave', function () {
        if (!peek.classList.contains('is-on')) return;
        var tok = PEEK.t;
        PEEK.on = false;
        G.to(peek, { opacity: 0, scale: 0.96, duration: 0.16, ease: 'power2.in', onComplete: function () { if (tok === PEEK.t) peek.classList.remove('is-on'); } });
      });
    });
  }

  /* ------------------------------------------------------------------ hover physics (lift, scale, spring) */

  function setupHover() {
    if (!G || RM.matches) return;
    $$('.stat, .cert').forEach(function (el) {
      el.addEventListener('pointerenter', function (e) {
        if (e.pointerType && e.pointerType !== 'mouse') return;
        G.to(el, { y: -3, scale: 1.02, duration: 0.3, ease: 'back.out(2)', overwrite: 'auto' });
      });
      el.addEventListener('pointerleave', function () {
        G.to(el, { y: 0, scale: 1, duration: 0.55, ease: 'elastic.out(1,0.55)', overwrite: 'auto' });
      });
    });
    $$('.tkt').forEach(function (el) {
      el.addEventListener('pointerenter', function (e) {
        if (e.pointerType && e.pointerType !== 'mouse') return;
        G.to(el, { y: -3, duration: 0.26, ease: 'power3.out', overwrite: 'auto' });
      });
      el.addEventListener('pointerleave', function () {
        G.to(el, { y: 0, duration: 0.45, ease: 'elastic.out(1,0.6)', overwrite: 'auto' });
      });
    });
  }

  /* ------------------------------------------------------------------ filter + skills */

  function statusFilterText(n, key) {
    var name = '';
    [['all', 'Semua', 'All'], ['web', 'Web', 'Web'], ['python', 'Python', 'Python'], ['android', 'Android', 'Android'], ['infra', 'Infrastruktur', 'Infrastructure']].forEach(function (f) { if (f[0] === key) name = S.lang === 'en' ? f[2] : f[1]; });
    if (S.lang === 'en') return n + ' projects shown · filter ' + name;
    return n + ' proyek ditampilkan · filter ' + name;
  }

  function applyFilter(key) {
    S.filter = key;
    $$('.fchip').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.filter === key)); });
    $$('.tickets').forEach(function (list) {
      $$('.tkt', list).forEach(function (r) {
        var cats = (r.dataset.cats || '').split(' ');
        var ok = key === 'all' || cats.indexOf(key) >= 0;
        r.classList.toggle('is-hide', !ok);
        r.classList.remove('is-dim');
      });
    });
    var first = $('#v-home .tickets');
    var shown = first ? $$('.tkt:not(.is-hide)', first).length : 0;
    $$('.filter-status').forEach(function (st) { st.textContent = statusFilterText(shown, key); });
    if (!RM.matches && G) {
      var rows = $$('#v-home .tkt:not(.is-hide)');
      rows.forEach(function (r, i) {
        G.fromTo(r, { opacity: 0, y: 10 }, { opacity: 1, y: 0, duration: 0.34, ease: 'power3.out', delay: Math.min(i, 6) * 0.035, overwrite: 'auto' });
      });
    }
    if (S.skill) clearSkill();
  }

  function skillStatus(n, m) {
    if (!n && !m) return S.lang === 'en' ? 'not linked to any project or job yet' : 'belum tertaut ke proyek atau pekerjaan';
    if (S.lang === 'en') return n + ' projects and ' + m + ' jobs highlighted';
    return n + ' proyek dan ' + m + ' pekerjaan disorot';
  }

  function skillHint() {
    return S.lang === 'en' ? '4 groups · pick a chip to highlight related projects and jobs' : '4 grup · pilih chip untuk menyorot proyek dan pekerjaan terkait';
  }

  function clearSkill() {
    S.skill = null;
    $$('.chip').forEach(function (c) { c.setAttribute('aria-pressed', 'false'); });
    $$('.tkt').forEach(function (r) { r.classList.remove('is-dim'); });
    $$('.job').forEach(function (j) { j.classList.remove('is-dim'); j.classList.remove('is-rel'); });
    var st = $('.skill-status'); if (st) st.textContent = skillHint();
  }

  function setSkill(key) {
    if (key && S.filter !== 'all') applyFilter('all');
    if (!key) { clearSkill(); return; }
    S.skill = key;
    $$('.chip').forEach(function (c) { c.setAttribute('aria-pressed', String(c.dataset.skill === S.skill)); });
    var st = $('.skill-status');
    var m = D.skillmap[S.skill] || { p: [], j: [] };
    $$('.tkt').forEach(function (r) { r.classList.toggle('is-dim', m.p.length ? m.p.indexOf(r.dataset.slug) < 0 : false); });
    $$('.job').forEach(function (j) {
      var on = m.j.indexOf(+j.dataset.job) >= 0;
      j.classList.toggle('is-rel', on);
      j.classList.toggle('is-dim', m.j.length ? !on : false);
    });
    if (st) st.textContent = skillStatus(m.p.length, m.j.length);
  }

  /* ------------------------------------------------------------------ modal manager */

  var MODAL = { cur: null, last: null, bg: ['#main', 'header.top', '.tele', 'footer.foot'] };

  function focusables(el) {
    return $$('a[href], button:not([disabled]), input:not([disabled]), iframe, [tabindex]:not([tabindex="-1"])', el)
      .filter(function (x) { return !!(x.offsetWidth || x.offsetHeight || x.getClientRects().length); });
  }

  function openOverlay(ovl, focusEl) {
    if (MODAL.cur) closeOverlay();
    MODAL.cur = ovl; MODAL.last = document.activeElement;
    ovl.hidden = false;
    MODAL.bg.forEach(function (s) { var el = $(s); if (el) el.inert = true; });
    document.body.style.overflow = 'hidden';
    setTimeout(function () { (focusEl || focusables(ovl)[0] || ovl).focus && (focusEl || focusables(ovl)[0] || ovl).focus(); }, 30);
  }

  function closeOverlay() {
    var ovl = MODAL.cur; if (!ovl) return;
    ovl.hidden = true;
    MODAL.cur = null;
    if (ovl.id === 'dlgOvl' && /^#proyek-/.test(location.hash)) history.replaceState(null, '', '#' + (S.view || 'home'));
    MODAL.bg.forEach(function (s) { var el = $(s); if (el) el.inert = false; });
    document.body.style.overflow = '';
    if (MODAL.last && MODAL.last.focus) { try { MODAL.last.focus(); } catch (e) { /* noop */ } }
    MODAL.last = null;
  }

  document.addEventListener('keydown', function (e) {
    if (!MODAL.cur) return;
    if (e.key === 'Escape') { e.preventDefault(); if (PAL.open) palClose(); else closeOverlay(); return; }
    if (e.key === 'Tab') {
      var f = focusables(MODAL.cur); if (!f.length) return;
      var first = f[0], last = f[f.length - 1];
      if (e.shiftKey && (document.activeElement === first || !MODAL.cur.contains(document.activeElement))) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
    }
  });

  $$('.ovl').forEach(function (ovl) {
    ovl.addEventListener('mousedown', function (e) { if (e.target === ovl) closeOverlay(); });
  });

  /* ------------------------------------------------------------------ dialog proyek */

  var DLG = null;

  function openProj(slug, pushHash) {
    var p = D.projects.filter(function (x) { return x.slug === slug; })[0]; if (!p || !$('#dlgOvl')) return;
    DLG = p;
    $('#dlgK').textContent = p.no + ' · ' + (S.lang === 'en' ? 'TICKET' : 'TIKET') + ' · ' + p.year;
    $('#dlgTitle').textContent = p.t[S.lang];
    $('#dlgRole').textContent = p.r[S.lang];
    $('#dlgDesc').textContent = p.l[S.lang];
    $('#dlgTags').innerHTML = p.cats.map(function (c) { return '<i>' + esc(c) + '</i>'; }).join('') + '<i>' + esc(p.stack) + '</i>';
    $('#dlgRepo').setAttribute('href', p.repo);
    $('#dlgCopy').dataset.slug = slug;
    $('#dlgCopy').dataset.txt = location.href.split('#')[0] + '#proyek-' + slug;
    openOverlay($('#dlgOvl'), $('#dlgX'));
    if (pushHash !== false) history.replaceState(null, '', '#proyek-' + slug);
  }

  function closeProj(resetHash) {
    if (MODAL.cur === $('#dlgOvl')) closeOverlay();
    if (resetHash !== false && /^#proyek-/.test(location.hash)) history.replaceState(null, '', '#' + S.view);
  }

  /* ------------------------------------------------------------------ dialog sertifikat */

  function openCert(ci, tab) {
    var ovl = $('#certOvl'); if (!ovl) return;
    var seen = {};
    var links = $$('.cert-pdf[data-cert="' + ci + '"]').filter(function (a) {
      if (seen[a.dataset.pdf]) return false; seen[a.dataset.pdf] = 1; return true;
    });
    if (!links.length) return;
    var title = links[0].closest('.cert').querySelector('h3').textContent;
    $('#certTitle').textContent = title;
    var tabs = $('#certTabs'); tabs.innerHTML = '';
    tabs.hidden = links.length < 2;
    links.forEach(function (a, i) {
      var b = document.createElement('button');
      b.type = 'button'; b.className = 'cert-tab'; b.setAttribute('role', 'tab'); b.textContent = a.dataset.label;
      b.setAttribute('aria-selected', String(i === (tab || 0)));
      b.addEventListener('click', function () { show(i); });
      tabs.appendChild(b);
    });
    function show(i) {
      var a = links[i];
      $('#certFrame').setAttribute('src', a.dataset.pdf);
      $('#certFrame').setAttribute('title', 'Pratinjau ' + (a.dataset.label || 'PDF'));
      $('#certDl').setAttribute('href', a.dataset.pdf);
      $$('.cert-tab', tabs).forEach(function (b, j) { b.setAttribute('aria-selected', String(j === i)); });
    }
    show(tab || 0);
    openOverlay(ovl, $('#certX'));
  }

  /* ------------------------------------------------------------------ command palette */

  var PAL = { open: false, items: [], idx: 0, ovl: null, input: null, list: null };

  function palEntries() {
    var out = [];
    function add(label, kind, act) { out.push({ label: label, kind: kind, act: act, low: label.toLowerCase() }); }
    $$('.nav-a').forEach(function (a) { add(vis(a), 'view', function () { go(a.dataset.v); }); });
    $$('#v-home .sec').forEach(function (s) {
      var h = s.querySelector('.h2');
      add(vis(h), 'panel ' + (s.dataset.panel || ''), function () {
        if (S.view !== 'home') { go('home'); setTimeout(function () { scrollToSec(s.id); }, 430); } else scrollToSec(s.id);
      });
    });
    $$('#v-home .tkt').forEach(function (row) {
      var p = D.projects.filter(function (x) { return x.slug === row.dataset.slug; })[0]; if (!p) return;
      add(vis(row.querySelector('.tkt-t b')), 'tiket ' + p.no, function () { openProj(p.slug); });
    });
    $$('#v-home .chip').forEach(function (c) {
      add(vis(c.querySelector('.c-t')), 'chip', function () {
        if (S.view !== 'home') { go('home'); setTimeout(function () { scrollToSec('s-keahlian'); setSkill(c.dataset.skill); }, 430); }
        else { scrollToSec('s-keahlian'); setSkill(c.dataset.skill); }
      });
    });
    $$('#s-sertifikat .cert').forEach(function (card) {
      var ci = card.querySelector('.cert-pdf').dataset.cert;
      add(card.querySelector('h3').textContent.trim(), 'sertifikat', function () { openCert(ci, 0); });
    });
    return out;
  }

  function palRender(q) {
    var list = PAL.list; if (!list) return;
    var all = PAL.items;
    var res = q ? all.filter(function (it) { return it.low.indexOf(q.toLowerCase()) >= 0; }) : all;
    res = res.slice(0, 60);
    if (!res.length) {
      list.innerHTML = '<li class="pal-empty" role="presentation">' + (S.lang === 'en' ? 'no match in the console' : 'tidak ada hasil di konsol') + '</li>';
      PAL.input.setAttribute('aria-activedescendant', '');
      return;
    }
    PAL.res = res;
    if (PAL.idx >= res.length) PAL.idx = 0;
    list.innerHTML = res.map(function (it, i) {
      return '<li class="pal-o" role="option" id="pal-o-' + i + '" data-i="' + i + '" aria-selected="' + (i === PAL.idx) + '">' +
        '<span>' + palHi(it.label, q) + '</span><span class="po-k">' + esc(it.kind) + '</span></li>';
    }).join('');
    PAL.input.setAttribute('aria-activedescendant', 'pal-o-' + PAL.idx);
  }

  function palHi(text, q) {
    if (!q) return esc(text);
    var i = text.toLowerCase().indexOf(q.toLowerCase());
    if (i < 0) return esc(text);
    return esc(text.slice(0, i)) + '<mark>' + esc(text.slice(i, i + q.length)) + '</mark>' + esc(text.slice(i + q.length));
  }

  function palSet(i) {
    if (!PAL.res || !PAL.res.length) return;
    PAL.idx = (i + PAL.res.length) % PAL.res.length;
    $$('.pal-o', PAL.list).forEach(function (o) { o.setAttribute('aria-selected', String(+o.dataset.i === PAL.idx)); });
    PAL.input.setAttribute('aria-activedescendant', 'pal-o-' + PAL.idx);
    var cur = $('#pal-o-' + PAL.idx); if (cur && cur.scrollIntoView) cur.scrollIntoView({ block: 'nearest' });
  }

  function palOpen() {
    var ovl = $('#palOvl'); if (!ovl || PAL.open) return;
    PAL.ovl = ovl; PAL.input = $('#palIn'); PAL.list = $('#palList');
    PAL.items = palEntries();
    PAL.idx = 0;
    PAL.input.value = '';
    PAL.input.setAttribute('placeholder', S.lang === 'en' ? 'search sections, tickets, certificates, skills…' : 'cari bagian, tiket, sertifikat, keahlian…');
    palRender('');
    openOverlay(ovl, PAL.input);
    PAL.open = true;
    document.dispatchEvent(new CustomEvent('r4:pal', { detail: { open: true } }));
  }

  function palClose() {
    if (!PAL.open) return;
    PAL.open = false;
    if (MODAL.cur === PAL.ovl) closeOverlay();
    document.dispatchEvent(new CustomEvent('r4:pal', { detail: { open: false } }));
  }

  function palRun(i) {
    var it = PAL.res && PAL.res[i]; if (!it) return;
    palClose();
    setTimeout(function () { it.act(); }, 20);
  }

  function setupPalette() {
    var ovl = $('#palOvl'), input = $('#palIn'), list = $('#palList');
    if (!ovl) return;
    input.addEventListener('input', function () { PAL.idx = 0; palRender(input.value.trim()); });
    input.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowDown') { e.preventDefault(); palSet(PAL.idx + 1); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); palSet(PAL.idx - 1); }
      else if (e.key === 'Home') { e.preventDefault(); palSet(0); }
      else if (e.key === 'End') { e.preventDefault(); palSet((PAL.res || []).length - 1); }
      else if (e.key === 'Enter') { e.preventDefault(); palRun(PAL.idx); }
      else if (e.key === 'Escape') { e.preventDefault(); palClose(); }
    });
    list.addEventListener('mousemove', function (e) {
      var o = e.target.closest ? e.target.closest('.pal-o') : null;
      if (o && +o.dataset.i !== PAL.idx) palSet(+o.dataset.i);
    });
    list.addEventListener('click', function (e) {
      var o = e.target.closest ? e.target.closest('.pal-o') : null;
      if (o) palRun(+o.dataset.i);
    });
    var btn = $('#btnCari'); if (btn) btn.addEventListener('click', function () { palOpen(); });
    document.addEventListener('keydown', function (e) {
      var tag = (e.target && e.target.tagName) || '';
      if ((e.ctrlKey || e.metaKey) && (e.key === 'k' || e.key === 'K')) { e.preventDefault(); if (PAL.open) palClose(); else palOpen(); return; }
      if (e.key === '/' && !MODAL.cur && !/INPUT|TEXTAREA|SELECT/.test(tag) && !e.ctrlKey && !e.metaKey && !e.altKey) { e.preventDefault(); palOpen(); }
    });
    document.addEventListener('r4:pal', function (e) { if (e.detail && e.detail.open === false) { /* closed elsewhere */ } });
  }

  /* ------------------------------------------------------------------ copy / links / clicks */

  function setupDelegation() {
    document.addEventListener('click', function (e) {
      var t = e.target;
      if (!t || !t.closest) return;

      var nav = t.closest('a[data-v]');
      if (nav) {
        e.preventDefault();
        go(nav.dataset.v);
        return;
      }
      if (t.closest('[data-top]')) { e.preventDefault(); window.scrollTo({ top: 0, behavior: RM.matches ? 'auto' : 'smooth' }); return; }
      var langBtn = t.closest('.lang button');
      if (langBtn) { setLang(langBtn.dataset.lang); return; }
      var anch = t.closest('a[href^="#s-"]');
      if (anch) {
        e.preventDefault();
        var id = anch.getAttribute('href').slice(1);
        if (S.view !== 'home') { go('home'); setTimeout(function () { scrollToSec(id); }, 450); } else scrollToSec(id);
        return;
      }
      var copy = t.closest('.copy[data-copy]');
      if (copy) {
        var msg = S.lang === 'en' ? copy.dataset.msgE : copy.dataset.msgI;
        copyText(copy.dataset.copy, msg || copy.dataset.copy);
        return;
      }
      var fchip = t.closest('.fchip');
      if (fchip) { applyFilter(fchip.dataset.filter); return; }
      var chip = t.closest('.chip');
      if (chip) { setSkill(S.skill === chip.dataset.skill ? null : chip.dataset.skill); return; }
      var tOpen = t.closest('[data-open]');
      if (tOpen) { openProj(tOpen.dataset.open); return; }
      var pdf = t.closest('.cert-pdf');
      if (pdf) { e.preventDefault(); openCert(pdf.dataset.cert, +pdf.dataset.tab || 0); return; }
      if (t.closest('#dlgX')) { closeProj(); return; }
      if (t.closest('#certX')) { closeOverlay(); return; }
      var dcopy = t.closest('#dlgCopy');
      if (dcopy) {
        var m = S.lang === 'en' ? 'Project link copied' : 'Tautan proyek disalin';
        copyText(dcopy.dataset.txt || location.href, m + ': ' + (dcopy.dataset.txt || ''));
        return;
      }
      var cjump = t.closest('[data-jump]');
      if (cjump) { /* anchor href menangani; tidak perlu apa-apa */ }
    });

    document.addEventListener('r4:lang', function () {
      /* tutup dialog supaya isinya tidak basi bahasa */
      if (MODAL.cur === $('#dlgOvl')) closeProj(false);
      if (MODAL.cur === $('#certOvl')) closeOverlay();
      var first = $('#v-home .tickets');
      if (first) {
        var shown = $$('.tkt:not(.is-hide)', first).length;
        $$('.filter-status').forEach(function (st) { st.textContent = statusFilterText(shown, S.filter); });
      }
      if (S.skill) { var k = S.skill; S.skill = null; setSkill(k); }
      else { var st = $('.skill-status'); if (st) st.textContent = skillHint(); }
      var rep = $('.topo-hint'); /* statis lewat data-l */
    });
  }

  /* ------------------------------------------------------------------ scroll loop */

  var lastScrollExec = 0;
  function onScrollFrame(vh) {
    // panel marker telemetry
    var secs = $$('#v-home .sec[data-panel]');
    var cur = null;
    for (var i = 0; i < secs.length; i++) {
      var sr = secs[i].getBoundingClientRect();
      if (!sr.width && !sr.height) continue;
      if (sr.top <= vh * 0.35) cur = secs[i];
    }
    if (T.panelEl) {
      if (S.view !== 'home') {
        T.panelEl.textContent = (S.lang === 'en' ? 'VIEW · ' : 'TAMPILAN · ') + (S.view === 'proyek' ? (S.lang === 'en' ? 'PROJECTS' : 'PROYEK') : 'CV');
      } else if (!cur) T.panelEl.textContent = 'PANEL 00/08 · ' + (S.lang === 'en' ? 'OVERVIEW' : 'BERANDA');
      else T.panelEl.textContent = 'PANEL ' + cur.dataset.panel + '/08 · ' + (S.lang === 'en' ? cur.dataset.pnE : cur.dataset.pnI).toUpperCase();
    }
    // timeline fill + current job
    $$('.jobs').forEach(function (box) {
      var r = box.getBoundingClientRect();
      var tl = $('.tl', box);
      var p = clamp((vh * 0.62 - r.top) / Math.max(1, r.height * 0.78), 0, 1);
      if (tl) tl.style.height = Math.round(p * (r.height - 12)) + 'px';
      $$('.job', box).forEach(function (j) {
        var mr = j.getBoundingClientRect();
        j.classList.toggle('is-cur', mr.top <= vh * 0.55 && mr.bottom > vh * 0.3);
      });
    });
    var rd = $('#clkRead');
    if (rd) {
      var max = Math.max(1, document.documentElement.scrollHeight - vh);
      rd.textContent = Math.round(clamp(window.scrollY / max, 0, 1) * 100) + '%';
      if (S.view !== 'home') rd.textContent = '—';
    }
    if (TOPO) TOPO.onScroll(vh);
    checkReveals();
  }

  function setupScroll() {
    var pending = false;
    function run() {
      pending = false;
      onScrollFrame(window.innerHeight);
    }
    function req() { if (!pending) { pending = true; requestAnimationFrame(run); } }
    window.addEventListener('scroll', req, { passive: true });
    window.addEventListener('resize', function () { req(); logFit($('#logBody')); });
    run();
  }

  function afterPaint() {
    onScrollFrame(window.innerHeight);
    [80, 260, 520].forEach(function (ms) { setTimeout(function () { onScrollFrame(window.innerHeight); if (TOPO) TOPO.resize(); }, ms); });
  }

  /* ------------------------------------------------------------------ init */

  function init() {
    LOG.src = logSource();
    markNav(S.view);
    armReveals();
    setupTelemetry();

    $$('.ovl').forEach(function (ovl) {
      var x = $('.dlg-x', ovl);
      if (x) x.addEventListener('click', function () { if (ovl.id === 'dlgOvl') closeProj(); else closeOverlay(); });
    });

    document.addEventListener('r4:lang', function () {
      startLog();
      if (TOPO) TOPO.setLang();
    });

    startLog();
    setupDelegation();
    setupHover();
    setupPeek();
    setupPalette();
    setupScroll();

    $$('.fchip').forEach(function (b) { if (b.dataset.filter === 'all') b.setAttribute('aria-pressed', 'true'); });

    if (RM.addEventListener) {
      RM.addEventListener('change', function () {
        if (RM.matches) {
          if (G) G.killTweensOf(rvEls.length ? $$('.rv') : []);
          rvEls.forEach(function (el) {
            if (el.hasAttribute('data-split')) el.__wi.forEach(function (w) { w.style.transform = 'none'; });
            else if (el.hasAttribute('data-count')) el.textContent = numFmt(parseFloat(el.dataset.count), +el.dataset.dec || 0) + (el.dataset.suf || '');
            else if (el.hasAttribute('data-grow')) el.style.setProperty('--v', el.dataset.grow);
            else { el.style.opacity = 1; el.style.transform = 'none'; }
            el.__done = true;
          });
          if (TOPO) TOPO.when(true);
          startLog();
        }
        afterPaint();
      });
    }

    // hash awal
    if (!openFromHash()) { /* home */ }
    window.addEventListener('hashchange', function () {
      var raw = (location.hash || '').replace(/^#/, '');
      if (/^proyek-/.test(raw)) { openFromHash(); return; }
      if (VIEWS.indexOf(raw) >= 0) { if (S.view !== raw) go(raw); return; }
      if (MODAL.cur === $('#dlgOvl')) closeProj(false);
      var el = document.getElementById(raw);
      if (el && el.closest('#v-home') && raw.indexOf('s-') === 0) { if (S.view !== 'home') go('home'); setTimeout(function () { scrollToSec(raw); }, 120); }
    });

    afterPaint();
  }

  window.__r4 = {
    go: go, setLang: setLang, openProj: openProj, closeProj: closeProj, openCert: openCert,
    palOpen: palOpen, palClose: palClose, applyFilter: applyFilter, setSkill: setSkill,
    state: function () {
      return {
        view: S.view, lang: S.lang, filter: S.filter, skill: S.skill,
        modal: MODAL.cur ? MODAL.cur.id : null, paletteOpen: PAL.open,
        revealPending: rvEls.filter(function (e) { return !e.__done; }).length,
        rvTotal: rvEls.length,
        topo: TOPO ? TOPO.info() : null,
        logLines: $('#logBody') ? $('#logBody').children.length : 0
      };
    }
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
