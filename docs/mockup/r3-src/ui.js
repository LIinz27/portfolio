// ui.js — interaksi & animasi SEMUA komponen non-3D di 3 kandidat r3 (r3+).
// Tanpa library tambahan. Setiap animasi membawa informasi/fungsi (lihat docs/desain-r3-plus.md).
// Progressive: semua konten sudah ada di HTML; modul ini hanya menambah reveal, hitung angka,
// chip, filter, dialog, palette, timeline, rail, dan tombol putar-otomatis kanvas.
(function initUI() {
  const root = document.documentElement;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => Array.from(el.querySelectorAll(s));
  const RM = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const lang = () => (root.dataset.lang === 'en' ? 'en' : 'id');
  const T = (id, en) => (lang() === 'en' ? en : id);
  const clamp01 = (v) => Math.min(1, Math.max(0, v));
  const S = { view: root.dataset.view || 'home', skill: null, auto: false, pal: null };

  function readJSON(id, fb) {
    const el = document.getElementById(id);
    if (!el) return fb;
    try { return JSON.parse(el.textContent); } catch (e) { return fb; }
  }
  const PROJECTS = readJSON('r3-projects', []);
  const SKILLMAP = readJSON('r3-skillmap', {});

  // ------------------------------------------------------------------ 1. reveal + split kata
  const io = 'IntersectionObserver' in window
    ? new IntersectionObserver((es) => {
        es.forEach((e) => {
          if (!e.isIntersecting) return;
          e.target.classList.add('in');
          io.unobserve(e.target);
          countIn(e.target);
        });
      }, { rootMargin: '0px 0px -6% 0px', threshold: 0.05 })
    : null;

  function rv(el, i) {
    if (!el || el.dataset.rv) return;
    el.dataset.rv = '1';
    el.classList.add('rv');
    if (i) el.style.setProperty('--rd', Math.min(i, 6) * 55 + 'ms');
    if (io) io.observe(el); else el.classList.add('in');
  }

  function splitWords(el) {
    if (!el || el.dataset.split) return;
    el.dataset.split = '1';
    const walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT, null);
    const nodes = [];
    while (walk.nextNode()) nodes.push(walk.currentNode);
    let i = 0;
    nodes.forEach((n) => {
      const txt = n.nodeValue;
      if (!txt || !txt.trim()) return;
      const frag = document.createDocumentFragment();
      txt.split(/(\s+)/).forEach((w) => {
        if (!w) return;
        if (/^\s+$/.test(w)) { frag.appendChild(document.createTextNode(' ')); return; }
        const s = document.createElement('span'); s.className = 'w';
        const inner = document.createElement('i'); inner.className = 'wi'; inner.style.fontStyle = 'normal';
        inner.style.setProperty('--i', String(i++));
        inner.textContent = w;
        s.appendChild(inner); frag.appendChild(s);
      });
      if (n.parentNode) n.parentNode.replaceChild(frag, n);
    });
  }

  const CONTAINERS = '.stats,.facts,.skills,.jobs,.prjs,.certs,.idx,.two,.cbox';

  function markReveals() {
    $$('.hero-head > *').forEach((el, i) => rv(el, i));
    $$('.page-head > *,.cv-head > *').forEach((el, i) => rv(el, i));
    $$('.h2').forEach(splitWords);
    $$('.hero-h1').forEach(splitWords);
    $$('.sec').forEach((sec) => {
      const head = sec.querySelector(':scope > .sec-h');
      if (head) rv(head, 0);
      const kids = Array.from(sec.children).filter((el) => el !== head && !el.matches('.filters,.filter-status,.skill-status,.rail'));
      let n = 0;
      kids.forEach((el) => {
        if (el.matches(CONTAINERS)) {
          const items = Array.from(el.children).filter((c) => !c.matches('.filter-status,.skill-status'));
          items.forEach((c, i) => rv(c, i));
          if (!items.length) rv(el, 0);
        } else {
          rv(el, n++);
        }
      });
    });
    $$('.filters').forEach((f) => rv(f, 0));
    $$('.page-body .prj').forEach((el, i) => rv(el, i % 6));
    $$('.foot').forEach((el) => rv(el, 0));
    if (!RM()) $$('.stat [data-count],.ipk [data-count]').forEach((el) => { el.textContent = zeroText(el); });
  }

  function zeroText(el) {
    const dec = +(el.dataset.dec || 0);
    return (el.dataset.pre || '') + (0).toFixed(dec) + (el.dataset.suf || '');
  }

  function countIn(scope) {
    const list = $$('[data-count]', scope);
    if (scope.matches && scope.matches('[data-count]')) list.push(scope);
    list.forEach(runCount);
  }

  function runCount(el) {
    if (el.dataset.counted) return;
    el.dataset.counted = '1';
    const to = parseFloat(el.dataset.count);
    if (isNaN(to)) return;
    const dec = +(el.dataset.dec || 0);
    const pre = el.dataset.pre || '', suf = el.dataset.suf || '';
    const fmt = (v) => pre + v.toFixed(dec) + suf;
    if (RM()) { el.textContent = fmt(to); return; }
    const dur = 950, t0 = performance.now();
    const step = (t) => {
      const p = clamp01((t - t0) / dur);
      const e = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt(to * e);
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }

  // ------------------------------------------------------------------ 2. rail nomor bagian + progress baca + timeline
  const prog = $('.top-prog i');
  const rail = $('.rail');
  const railBtns = rail ? $$('button[data-jump]', rail) : [];
  const railTargets = railBtns.map((b) => document.getElementById(b.dataset.jump));
  const railLab = rail ? $('.rail-lab', rail) : null;
  let railCur = -1;

  function revealInView() {
    const vh = window.innerHeight;
    $$('.rv:not(.in)').forEach((el) => {
      if (el.offsetParent === null) return;
      const r = el.getBoundingClientRect();
      if (r.top < vh * 0.94 && r.bottom > 0) {
        el.classList.add('in');
        countIn(el);
        if (io) io.unobserve(el);
      }
    });
  }

  function tick() {
    const doc = document.documentElement;
    const max = doc.scrollHeight - window.innerHeight;
    const p = max > 0 ? clamp01(window.scrollY / max) : 0;
    if (prog) prog.style.transform = 'scaleX(' + p.toFixed(4) + ')';

    if (rail && S.view === 'home') {
      const line = 150;
      let idx = 0;
      for (let i = 0; i < railTargets.length; i++) {
        const t = railTargets[i];
        if (t && t.getBoundingClientRect().top <= line) idx = i;
      }
      if (idx !== railCur) {
        railCur = idx;
        railBtns.forEach((b, i) => {
          if (i === idx) b.setAttribute('aria-current', 'true'); else b.removeAttribute('aria-current');
        });
        if (railLab) {
          const t = railBtns[idx].querySelector('.rail-txt [data-l="' + lang() + '"]');
          railLab.textContent = t ? t.textContent : '';
        }
      }
    }

    // timeline pengalaman: garis progresif + titik aktif
    $$('.jobs').forEach((j) => {
      if (j.offsetParent === null) return;
      const r = j.getBoundingClientRect();
      const vh = window.innerHeight;
      const pr = clamp01((vh * 0.74 - r.top) / Math.max(1, r.height));
      j.style.setProperty('--p', pr.toFixed(3));
      $$('.job', j).forEach((job) => {
        const jr = job.getBoundingClientRect();
        job.classList.toggle('is-cur', jr.top < vh * 0.74 && jr.bottom > vh * 0.34);
      });
    });
    revealInView();
  }
  let ticking = false;
  function onScroll() {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => { ticking = false; tick(); });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', onScroll);

  railBtns.forEach((b, i) => {
    b.addEventListener('click', () => {
      const t = railTargets[i];
      if (!t) return;
      t.scrollIntoView({ behavior: RM() ? 'auto' : 'smooth', block: 'start' });
      history.replaceState(null, '', '#' + t.id);
      railCur = -1; onScroll();
    });
  });

  // ------------------------------------------------------------------ 3. stat: tautan ke bagian terkait
  $$('.stat[data-jump]').forEach((el) => {
    el.addEventListener('click', (e) => {
      const id = el.dataset.jump;
      if (!id) return;
      const t = document.getElementById(id);
      if (!t) return;
      e.preventDefault();
      jumpTo(id);
    });
  });

  function jumpTo(id) {
    const el = document.getElementById(id);
    if (!el) return;
    const inView = !el.closest('.page') || el.closest('.page').dataset.v === S.view;
    if (!inView) { go('home'); }
    setTimeout(() => {
      el.scrollIntoView({ behavior: RM() ? 'auto' : 'smooth', block: 'start' });
      el.classList.add('is-flash');
      setTimeout(() => el.classList.remove('is-flash'), 1200);
    }, inView ? 0 : 90);
  }

  function go(v) {
    if (window.__r3Shell && window.__r3Shell.go) window.__r3Shell.go(v);
    else { root.dataset.view = v; }
  }

  // ------------------------------------------------------------------ 4. chip keahlian -> sorot proyek & pekerjaan
  const chipStatus = $$('.skill-status');
  function chipLabel(chip) {
    const t = chip.querySelector('.chip-t');
    return t ? t.textContent.trim() : chip.dataset.skill;
  }
  function setSkill(key) {
    S.skill = S.skill === key ? null : key;
    const map = (S.skill && SKILLMAP[S.skill]) || { p: [], j: [] };
    const relP = S.skill ? map.p : [];
    const relJ = S.skill ? map.j : [];
    $$('.chip[data-skill]').forEach((c) => c.setAttribute('aria-pressed', String(c.dataset.skill === S.skill)));
    $$('.prj[data-slug]').forEach((card) => {
      const on = relP.indexOf(card.dataset.slug) >= 0;
      card.classList.toggle('is-rel', !!S.skill && on);
      card.classList.toggle('is-dim', !!S.skill && relP.length > 0 && !on);
    });
    $$('.job[data-job]').forEach((job) => {
      const on = relJ.indexOf(+job.dataset.job) >= 0;
      job.classList.toggle('is-rel', !!S.skill && on);
      job.classList.toggle('is-dim', !!S.skill && relJ.length > 0 && !on);
    });
    let msg;
    if (!S.skill) msg = T('Pilihan keahlian dilepas.', 'Skill selection cleared.');
    else {
      const chip = $('.chip[data-skill="' + S.skill + '"]');
      const name = chip ? chipLabel(chip) : S.skill;
      if (!relP.length && !relJ.length) msg = T('Keahlian "' + name + '" dipilih — belum ada proyek atau pekerjaan tertaut.', 'Skill "' + name + '" selected — no linked project or workplace yet.');
      else msg = T('Keahlian "' + name + '" dipilih — ' + relP.length + ' proyek dan ' + relJ.length + ' pekerjaan disorot.', 'Skill "' + name + '" selected — ' + relP.length + ' projects and ' + relJ.length + ' workplaces highlighted.');
    }
    chipStatus.forEach((st) => { st.textContent = msg; });
  }
  $$('.chip[data-skill]').forEach((c) => c.addEventListener('click', () => setSkill(c.dataset.skill)));

  // ------------------------------------------------------------------ 5. filter proyek
  const FILTER_WRAP = [];
  $$('.filters').forEach((bar) => {
    const scope = bar.parentElement;
    const wrap = scope ? scope.querySelector('.prjs') : null;
    const status = scope ? scope.querySelector('.filter-status') : null;
    if (!wrap) return;
    FILTER_WRAP.push({ bar: bar, wrap: wrap, status: status });
  });
  function applyFilter(key) {
    FILTER_WRAP.forEach((f) => {
      if (!$('.fchip[data-filter="' + key + '"]', f.bar)) return;
      $$('.fchip', f.bar).forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.filter === key)));
      let n = 0;
      $$('.prj', f.wrap).forEach((card) => {
        const cats = (card.dataset.cats || '').split(' ');
        const on = key === 'all' || cats.indexOf(key) >= 0;
        card.classList.toggle('is-hidden', !on);
        if (on) n++;
      });
      f.wrap.classList.remove('anim'); void f.wrap.offsetWidth; f.wrap.classList.add('anim');
      if (f.status) {
        const lab = lang() === 'en'
          ? ({ all: 'All', web: 'Web', python: 'Python', android: 'Android', infra: 'Infrastructure' }[key] || key)
          : ({ all: 'Semua', web: 'Web', python: 'Python', android: 'Android', infra: 'Infrastruktur' }[key] || key);
        f.status.textContent = lang() === 'en'
          ? n + ' projects shown · filter ' + lab
          : n + ' proyek ditampilkan · filter ' + lab;
      }
    });
  }
  $$('.fchip').forEach((b) => b.addEventListener('click', () => applyFilter(b.dataset.filter)));

  // ------------------------------------------------------------------ 6. modal helper (palette, proyek, sertifikat)
  let dlgPrev = null;
  let openEl = null, lastFocus = null;
  const INERT = ['header.top', '#main', 'footer.foot', 'footer.err-foot'];
  function setInert(on) {
    INERT.forEach((sel) => { const el = $(sel); if (el) el.inert = on; });
  }
  function focusables(el) {
    return $$('a[href],button:not([disabled]),input,iframe,[tabindex]:not([tabindex="-1"])', el).filter((x) => x.offsetParent !== null || x === document.activeElement);
  }
  function openModal(el, focusSel) {
    if (openEl && openEl !== el) { openEl.hidden = true; }
    lastFocus = document.activeElement;
    openEl = el;
    el.hidden = false;
    setInert(true);
    const f = (focusSel && el.querySelector(focusSel)) || focusables(el)[0];
    if (f) setTimeout(() => f.focus(), 30);
  }
  function closeModal() {
    if (!openEl) return;
    openEl.hidden = true;
    openEl = null;
    setInert(false);
    if (location.hash.indexOf('#proyek-') === 0) history.replaceState(null, '', dlgPrev || '#proyek');
    dlgPrev = null;
    if (lastFocus && lastFocus.focus) { try { lastFocus.focus(); } catch (e) { /* noop */ } }
    lastFocus = null;
  }

  // ---- dialog proyek (dibangun sekali, isi diganti) ----
  let dlg = null;
  function ensureDlg() {
    if (dlg) return dlg;
    dlg = document.createElement('div');
    dlg.className = 'dlg';
    dlg.id = 'dlg';
    dlg.hidden = true;
    dlg.innerHTML = '<div class="dlg-box" role="dialog" aria-modal="true" aria-labelledby="dlg-title" tabindex="-1">' +
      '<button type="button" class="dlg-x" aria-label="Tutup / Close">✕</button>' +
      '<div class="dlg-body"></div></div>';
    document.body.appendChild(dlg);
    dlg.addEventListener('mousedown', (e) => { if (e.target === dlg) closeModal(); });
    $('.dlg-x', dlg).addEventListener('click', closeModal);
    return dlg;
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])); }

  function openProject(slug, opts) {
    const p = PROJECTS.find((x) => x.slug === slug);
    if (!p) return;
    const l = lang();
    ensureDlg();
    const box = $('.dlg-box', dlg);
    box.className = 'dlg-box';
    const share = location.href.split('#')[0] + '#proyek-' + slug;
    $('.dlg-body', dlg).innerHTML =
      '<p class="dlg-k mono">' + esc(l === 'en' ? 'PROJECT ' : 'PROYEK ') + p.no + ' / ' + String(PROJECTS.length).padStart(2, '0') + ' · ' + esc(p.stack) + '</p>' +
      '<h2 id="dlg-title">' + esc(l === 'en' ? p.title_en : p.title_id) + '</h2>' +
      '<p class="dlg-role">' + esc(l === 'en' ? p.role_en : p.role_id) + '</p>' +
      '<p>' + esc(l === 'en' ? p.long_en : p.long_id) + '</p>' +
      '<div class="dlg-meta">' + (p.year ? '<span class="tag">' + esc(p.year) + '</span>' : '') + '<span class="tag">' + esc(p.stack) + '</span></div>' +
      '<div class="dlg-acts">' +
      '<a class="btn" href="' + esc(p.repo) + '" rel="noopener" target="_blank">' + esc(l === 'en' ? p.lab_en : p.lab_id) + '</a>' +
      '<button type="button" class="btn btn-ghost copy" data-copy="' + esc(share) + '" data-msg="' + esc(l === 'en' ? 'Project link copied: ' : 'Tautan proyek disalin: ') + '">' +
      esc(l === 'en' ? 'Copy link' : 'Salin tautan') + '</button>' +
      '</div>';
    const fromHash = location.hash === '#proyek-' + slug;
    openModal(dlg, '.dlg-body h2');
    if (!fromHash) { dlgPrev = location.hash || '#home'; history.replaceState(null, '', '#proyek-' + slug); }
  }

  // ---- dialog sertifikat (pratinjau PDF) ----
  function openCert(name, links, start) {
    ensureDlg();
    const l = lang();
    let cur = Math.max(0, start || 0);
    const tabs = links.length > 1
      ? '<div class="dlg-tabs" role="group" aria-label="' + esc(T('Pilih berkas', 'Choose file')) + '">' +
        links.map((k, i) => '<button type="button" data-i="' + i + '" aria-pressed="' + (i === cur) + '">' + esc(k.label) + '</button>').join('') + '</div>'
      : '';
    $('.dlg-body', dlg).innerHTML =
      '<p class="dlg-k mono">' + esc(T('SERTIFIKAT · PRATINJAU PDF', 'CERTIFICATE · PDF PREVIEW')) + '</p>' +
      '<h2 id="dlg-title">' + esc(name) + '</h2>' +
      tabs +
      '<div class="dlg-pdf"><iframe title="' + esc(name) + ' — PDF" src="' + esc(links[cur].href) + '"></iframe></div>' +
      '<div class="dlg-acts">' +
      '<a class="btn" href="' + esc(links[cur].href) + '" target="_blank" rel="noopener">' + esc(T('Unduh / buka PDF', 'Download / open PDF')) + '</a>' +
      '<a class="lnk" href="' + esc(links[cur].href) + '" target="_blank" rel="noopener">' + esc(T('Tab baru', 'New tab')) + '</a>' +
      '</div>' +
      '<p class="dlg-note">' + esc(T('Esc atau klik di luar kartu untuk menutup.', 'Esc or click outside the card to close.')) + '</p>';
    $$('.dlg-tabs button', dlg).forEach((b) => b.addEventListener('click', () => {
      cur = +b.dataset.i;
      $$('.dlg-tabs button', dlg).forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
      const f = $('.dlg-pdf iframe', dlg); if (f) f.src = links[cur].href;
      const a = $('.dlg-acts a.btn', dlg); if (a) a.href = links[cur].href;
    }));
    openModal(dlg, '.dlg-x');
  }

  // klik tautan PDF di kartu sertifikat -> pratinjau (bukan langsung unduh)
  document.addEventListener('click', (e) => {
    const a = e.target.closest('a[href$=".pdf"]');
    if (!a) return;
    const card = a.closest('.cert');
    if (!card) return;
    e.preventDefault();
    const nameEl = card.querySelector('h3');
    const links = $$('.cert-links a', card).filter((x) => /\.pdf$/.test(x.getAttribute('href')))
      .map((x) => ({ href: x.getAttribute('href'), label: x.textContent.trim() }));
    const idx = Math.max(0, links.findIndex((x) => x.href === a.getAttribute('href')));
    openCert(nameEl ? nameEl.textContent : 'PDF', links.length ? links : [{ href: a.getAttribute('href'), label: 'PDF' }], idx);
  });

  // ------------------------------------------------------------------ 7. command palette (Cari)
  let pal = null, palInput = null, palList = null, palItems = [], palSel = 0;
  function paletteIndex() {
    const l = lang();
    const out = [];
    out.push({ t: T('Beranda', 'Home'), h: T('halaman', 'page'), run: () => go('home') });
    out.push({ t: 'Proyek', h: T('halaman', 'page'), run: () => go('proyek') });
    out.push({ t: 'CV', h: T('halaman', 'page'), run: () => go('cv') });
    $$('.page[data-v="home"] .sec[id]').forEach((sec) => {
      const h = sec.querySelector('.sec-h .h2');
      if (!h) return;
      const title = (h.innerText || h.textContent || '').replace(/\s+/g, ' ').trim();
      if (!title) return;
      out.push({ t: title, h: T('bagian · ' + sec.id, 'section · ' + sec.id), run: () => jumpTo(sec.id) });
    });
    PROJECTS.forEach((p) => out.push({
      t: l === 'en' ? p.title_en : p.title_id, h: T('proyek · ', 'project · ') + p.stack,
      run: () => openProject(p.slug),
    }));
    const seen = {};
    $$('.page[data-v="home"] .chip[data-skill]').forEach((c) => {
      const k = c.dataset.skill;
      if (seen[k]) return; seen[k] = 1;
      const tt = chipLabel(c);
      out.push({ t: tt, h: T('keahlian', 'skill'), run: () => { jumpTo('s-keahlian'); setTimeout(() => { if (S.skill !== k) setSkill(k); }, 260); } });
    });
    $$('.page[data-v="home"] .cert').forEach((c) => {
      const h3 = c.querySelector('h3'); if (!h3) return;
      const t = h3.textContent.trim();
      if (seen['c' + t]) return; seen['c' + t] = 1;
      const links = $$('.cert-links a', c).filter((x) => /\.pdf$/.test(x.getAttribute('href')))
        .map((x) => ({ href: x.getAttribute('href'), label: x.textContent.trim() }));
      out.push({ t, h: T('sertifikat · PDF', 'certificate · PDF'), run: () => { if (links.length) openCert(t, links, 0); } });
    });
    return out;
  }

  function ensurePal() {
    if (pal) return;
    pal = document.createElement('div');
    pal.className = 'pal';
    pal.id = 'palette';
    pal.hidden = true;
    pal.innerHTML = '<div class="pal-box" role="dialog" aria-modal="true" aria-label="Cari di halaman / Search">' +
      '<input class="pal-in" id="pal-in" type="search" autocomplete="off" spellcheck="false" placeholder="Cari bagian, proyek, keahlian, sertifikat…" role="combobox" aria-expanded="true" aria-controls="pal-list" aria-autocomplete="list">' +
      '<ul class="pal-list" id="pal-list" role="listbox" aria-label="Hasil"></ul>' +
      '<p class="pal-foot mono">↑↓ ' + esc(T('pilih', 'select')) + ' · Enter ' + esc(T('buka', 'open')) + ' · Esc ' + esc(T('tutup', 'close')) + '</p></div>';
    document.body.appendChild(pal);
    palInput = $('.pal-in', pal);
    palList = $('.pal-list', pal);
    pal.addEventListener('mousedown', (e) => { if (e.target === pal) closeModal(); });
    palInput.addEventListener('input', () => renderPal(palInput.value));
    palInput.addEventListener('keydown', (e) => {
      if (e.key === 'ArrowDown') { e.preventDefault(); movePal(1); }
      else if (e.key === 'ArrowUp') { e.preventDefault(); movePal(-1); }
      else if (e.key === 'Enter') { e.preventDefault(); const it = palItems[palSel]; if (it) { closeModal(); it.run(); } }
      else if (e.key === 'Home') { palSel = 0; paintPal(); }
      else if (e.key === 'End') { palSel = palItems.length - 1; paintPal(); }
    });
    palList.addEventListener('click', (e) => {
      const b = e.target.closest('.pal-opt');
      if (!b) return;
      const it = palItems[+b.dataset.i];
      if (it) { closeModal(); it.run(); }
    });
  }

  function hi(text, terms) {
    if (!terms.length) return esc(text);
    let out = esc(text);
    terms.forEach((tm) => {
      if (!tm) return;
      const rx = new RegExp('(' + tm.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig');
      out = out.replace(rx, '<mark>$1</mark>');
    });
    return out;
  }

  function renderPal(q) {
    const terms = q.toLowerCase().split(/\s+/).filter(Boolean);
    const all = paletteIndex();
    palItems = all.filter((it) => {
      const hay = (it.t + ' ' + it.h).toLowerCase();
      return terms.every((tm) => hay.indexOf(tm) >= 0);
    }).sort((a, b) => {
      const at = a.t.toLowerCase().startsWith(terms[0] || '') ? 0 : 1;
      const bt = b.t.toLowerCase().startsWith(terms[0] || '') ? 0 : 1;
      return at - bt;
    }).slice(0, 60);
    palSel = 0;
    if (!palItems.length) {
      palList.innerHTML = '<li class="pal-empty">' + esc(T('Tidak ada hasil untuk “' + q + '”.', 'No results for “' + q + '”.')) + '</li>';
      palInput.removeAttribute('aria-activedescendant');
      return;
    }
    palList.innerHTML = palItems.map((it, i) =>
      '<li role="presentation"><button type="button" class="pal-opt" role="option" id="pal-opt-' + i + '" data-i="' + i + '" aria-selected="' + (i === 0) + '">' +
      '<b>' + hi(it.t, terms) + '</b><small>' + esc(it.h) + '</small></button></li>').join('');
    palInput.setAttribute('aria-activedescendant', 'pal-opt-0');
  }

  function paintPal() {
    $$('.pal-opt', palList).forEach((b, i) => b.setAttribute('aria-selected', String(i === palSel)));
    const cur = $('.pal-opt[aria-selected="true"]', palList);
    if (cur) {
      palInput.setAttribute('aria-activedescendant', cur.id);
      if (cur.scrollIntoView) cur.scrollIntoView({ block: 'nearest' });
    }
  }
  function movePal(d) {
    if (!palItems.length) return;
    palSel = (palSel + d + palItems.length) % palItems.length;
    paintPal();
  }

  function openPalette() {
    ensurePal();
    palInput.placeholder = T('Cari bagian, proyek, keahlian, sertifikat…', 'Search sections, projects, skills, certificates…');
    $('.pal-foot', pal).textContent = '↑↓ ' + T('pilih', 'select') + ' · Enter ' + T('buka', 'open') + ' · Esc ' + T('tutup', 'close');
    palInput.value = '';
    renderPal('');
    openModal(pal, '.pal-in');
  }

  // ------------------------------------------------------------------ 8. tombol Cari + keyboard global
  const cari = $('.cari-btn');
  if (cari) cari.addEventListener('click', openPalette);

  document.addEventListener('keydown', (e) => {
    if ((e.ctrlKey || e.metaKey) && (e.key === 'k' || e.key === 'K')) { e.preventDefault(); if (openEl && openEl.id === 'palette') closeModal(); else openPalette(); return; }
    if (e.key === 'Escape' && openEl) { e.preventDefault(); closeModal(); return; }
    if (e.key === 'Tab' && openEl) {
      const f = focusables(openEl).filter((x) => x.offsetParent !== null);
      if (!f.length) return;
      const first = f[0], last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      return;
    }
    if (e.key === '/' && !e.ctrlKey && !e.metaKey && !/^(INPUT|TEXTAREA|SELECT)$/.test((e.target.tagName || ''))) {
      if (openEl) return;
      e.preventDefault(); openPalette();
    }
  });

  // ------------------------------------------------------------------ 9. tombol putar otomatis kanvas 3D
  const autoBtn = $('.stage-auto');
  function setAuto(v) {
    S.auto = !!v;
    if (autoBtn) autoBtn.setAttribute('aria-pressed', String(S.auto));
    if (window.__r3Auto) window.__r3Auto(S.auto);
  }
  if (autoBtn) autoBtn.addEventListener('click', () => setAuto(!S.auto));
  if (window.MutationObserver) {
    new MutationObserver(() => {
      const gl = document.body.dataset.gl;
      if (gl === 'on' && S.auto && window.__r3Auto) window.__r3Auto(true);
    }).observe(document.body, { attributes: true, attributeFilter: ['data-gl'] });
  }

  // ------------------------------------------------------------------ 10. tombol salin: label berubah sebentar
  $$('.copy[data-copy]').forEach((b) => {
    b.dataset.lab = b.textContent;
    b.addEventListener('click', () => {
      const done = T('Tersalin ✓', 'Copied ✓');
      b.textContent = done;
      b.dataset.copied = '1';
      clearTimeout(b._t);
      b._t = setTimeout(() => { b.textContent = b.dataset.lab; delete b.dataset.copied; }, 1600);
    });
  });

  // ------------------------------------------------------------------ 11. reaksi ganti bahasa / view / hash
  document.addEventListener('r3:view', (e) => {
    S.view = e.detail.view;
    railCur = -1;
    if (e.detail.proj) openProject(e.detail.proj, { via: 'view' });
    else if (openEl && openEl.id === 'dlg') closeModal();
    [0, 60, 240, 520].forEach((ms) => setTimeout(tick, ms));
    requestAnimationFrame(tick);
  });
  document.addEventListener('r3:lang', () => {
    railCur = -1;
    if (openEl && openEl.id === 'dlg') closeModal();
    if (S.skill) { const k = S.skill; S.skill = null; setSkill(k); }
    requestAnimationFrame(tick);
  });
  document.addEventListener('r3:hash', (e) => {
    const a = e.detail.anchor;
    if (!a) return;
    if (a.indexOf('proyek-') === 0) { openProject(a.slice(7), { via: 'view' }); return; }
    const el = document.getElementById(a);
    if (el) el.scrollIntoView({ behavior: RM() ? 'auto' : 'smooth', block: 'start' });
  });

  // ------------------------------------------------------------------ 12. start
  try {
    markReveals();
    root.classList.add('rv-on');
    tick();
    const h0 = (location.hash || '').slice(1);
    if (h0.indexOf('proyek-') === 0) openProject(h0.slice(7), { via: 'view' });
    else if (h0) { const el0 = document.getElementById(h0); if (el0) el0.scrollIntoView(); }
    // jaring aman: kalau ada yang gagal reveal (mis. IO tidak jalan), buka semua
    setTimeout(() => {
      if (!document.querySelector('.rv.in')) root.classList.remove('rv-on');
    }, 3500);
  } catch (err) {
    if (window.console) console.error('[r3-ui]', err);
    root.classList.remove('rv-on');
  }
})();
