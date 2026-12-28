/* =====================================================================
   TERANG CAIR+ (r2-3+) — lapisan interaksi situs dasril.my.id
   Halaman statis: satu berkas per halaman/bahasa; tanpa router SPA.
   Butuh GSAP 3.15.1 core + ScrollTrigger + SplitText (assets/vendor/, defer).
   ===================================================================== */
(function(){
'use strict';
var root = document.documentElement;
var RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var FINE = window.matchMedia('(pointer: fine) and (hover: hover)').matches && window.innerWidth >= 768;
var $ = function(s,r){ return (r||document).querySelector(s); };
var $$ = function(s,r){ return Array.prototype.slice.call((r||document).querySelectorAll(s)); };
var G = window.gsap, ST = window.ScrollTrigger;
if (G && ST) { G.registerPlugin(ST); }
var esc = function(s){ return String(s).replace(/[&<>"']/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); };

var L = {
  id:{search:'Cari', detail:'Detail', copy:'Salin email', copied:'Email disalin', copiedLink:'Tautan disalin', copyLink:'Salin tautan',
      repo:'Buka repo', dl:'Unduh PDF', newtab:'Buka di tab baru', close:'Tutup', ph:'Cari bagian, proyek, sertifikat…',
      empty:'Tidak ada hasil. Coba kata lain.', kSec:'bagian', kPage:'halaman', kProj:'proyek', kCert:'sertifikat', kAct:'aksi',
      related:'terkait:', relatedNone:'tidak ada proyek terkait', sklHint:'arahkan kursor ke keahlian → proyek terkait',
      frame:'Pratinjau PDF same-origin saat live (dasril.my.id).', copyFail:'Tidak bisa menyalin otomatis', proj:'proyek', of:'dari', see:'lihat proyek', notFound:'Proyek tidak ditemukan'},
  en:{search:'Search', detail:'Details', copy:'Copy email', copied:'Email copied', copiedLink:'Link copied', copyLink:'Copy link',
      repo:'Open repo', dl:'Download PDF', newtab:'Open in new tab', close:'Close', ph:'Search sections, projects, certificates…',
      empty:'No results. Try another word.', kSec:'section', kPage:'page', kProj:'project', kCert:'certificate', kAct:'action',
      related:'related:', relatedNone:'no related project', sklHint:'hover a skill → related project',
      frame:'PDF preview is same-origin when live (dasril.my.id).', copyFail:'Could not copy automatically', proj:'projects', of:'of', see:'see project', notFound:'Project not found'}
};
var TAGS = {
  id:{all:'Semua', infra:'Infra', web:'Web', tool:'Tool', app:'Aplikasi'},
  en:{all:'All', infra:'Infra', web:'Web', tool:'Tool', app:'App'}
};

/* ---------------- data proyek (dari halaman Proyek r2-3) ---------------- */
var PROJ = {
  'kedaiin':{repo:'https://github.com/LIinz27/Kedaiin-release', tags:['app'], stack:'POS / Kedaiin-release',
    id:{title:'Kedaiin POS', meta:'2026 · Pembuat produk POS', repoLabel:'feed rilis Kedaiin-release',
        long:['Aplikasi kasir (point of sale) untuk resto: aplikasi tablet pelayan dan PC kasir/pelayan, plus server di PC resto.',
              'Pembaruan lewat feed publik update.json (versi, sha256, URL paket); resto tetap jalan penuh tanpa internet.',
              'Kode aplikasi tidak dipublikasikan; repo Kedaiin-release hanya memuat feed dan paket rilis.']},
    en:{title:'Kedaiin POS', meta:'2026 · POS product maker', repoLabel:'Kedaiin-release feed',
        long:['Point-of-sale app for restaurants: a waiter tablet app and a cashier/waiter PC app, plus a server on the restaurant PC.',
              'Updates through the public update.json feed (version, sha256, package URL); the restaurant keeps running fully offline.',
              'Application code is not published; the Kedaiin-release repo only carries the feed and release packages.']}},
  'pc-monitor':{repo:'https://github.com/LIinz27/pc-monitor', tags:['infra','tool'], stack:'TypeScript',
    id:{title:'PC Monitor', meta:'2026 · Pemantau PC & server', repoLabel:'repo pc-monitor',
        long:['Alat pemantauan kondisi PC dan server, ditulis dalam TypeScript.','Ditulis dalam TypeScript dengan Next.js.']},
    en:{title:'PC Monitor', meta:'2026 · PC & server monitor', repoLabel:'pc-monitor repo',
        long:['Monitoring tool for PC and server condition, written in TypeScript.','Written in TypeScript with Next.js.']}},
  'sceatt':{repo:'https://github.com/LIinz27/sceatt', tags:['app'], stack:'Rust / WebView',
    id:{title:'Sceatt', meta:'2026 · Aplikasi keuangan pribadi, Android', repoLabel:'repo sceatt',
        long:['Aplikasi Android pencatatan keuangan pribadi: dompet harian, kepemilikan emas UBS, dan simpanan berbunga.',
              'Offline-first: data tinggal di SQLite HP; koneksi keluar hanya untuk mengambil harga emas.',
              'Inti Rust (JNI) dengan antarmuka WebView; dibangun tanpa Gradle.']},
    en:{title:'Sceatt', meta:'2026 · Personal finance app, Android', repoLabel:'sceatt repo',
        long:['Personal finance Android app: daily wallets, UBS gold holdings, and interest-bearing savings.',
              'Offline-first: data stays in on-device SQLite; the only outbound connection fetches gold prices.',
              'Rust core (JNI) with a WebView interface; built without Gradle.']}},
  'race-engineer':{repo:'https://github.com/LIinz27/race-engineer', tags:['tool'], stack:'Python',
    id:{title:'Race Engineer', meta:'Tool Python', repoLabel:'repo race-engineer',
        long:['Dashboard telemetri F1 real-time: data balapan langsung dengan tata letak yang terbaca sekilas.',
              'Arsitektur client/server terpisah: tampilan dan pengumpul data bisa berjalan di mesin berbeda.',
              'Mendukung F1 2023, 2024, dan 2025; berdasarkan proyek Pits n’ Giggles (kredit di README).']},
    en:{title:'Race Engineer', meta:'Python tool', repoLabel:'race-engineer repo',
        long:['Real-time F1 telemetry dashboard: live race data in a layout readable at a glance.',
              'Separate client/server architecture: display and data collector can run on different machines.',
              'Supports F1 2023, 2024, and 2025; based on the Pits n’ Giggles project (credited in the README).']}},
  'code-turnitin':{repo:'https://github.com/LIinz27/Code-Turnitin', tags:['web'], stack:'Python / Flask / Tailwind CSS / Alpine.js',
    id:{title:'Code-Turnitin', meta:'2025-2026 · Fullstack Developer, skripsi', repoLabel:'repo Code-Turnitin',
        long:['Sistem deteksi kemiripan source code dengan algoritma Winnowing dan Jaccard Similarity.',
              'Backend Python/Flask dengan rolling hash Rabin-Karp; antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js).',
              'Diuji pada 97 repositori (Java, JavaScript, Python), di bawah 10 ms per komparasi.']},
    en:{title:'Code-Turnitin', meta:'2025-2026 · Fullstack Developer, thesis', repoLabel:'Code-Turnitin repo',
        long:['Source-code similarity detection system using Winnowing and Jaccard similarity.',
              'Python/Flask backend with Rabin-Karp rolling hash; two-column comparison interface (Tailwind CSS, Alpine.js).',
              'Tested on 97 repositories (Java, JavaScript, Python), under 10 ms per comparison.']}},
  'portfolio':{repo:'https://github.com/LIinz27/portfolio', tags:['web','infra'], stack:'HTML / CSS / JS / GSAP / WebGL / esbuild / nginx / Cloudflare Tunnel',
    id:{title:'Situs Portofolio (dasril.my.id)', meta:'2026 · Developer & Infrastruktur', repoLabel:'repo portfolio',
        long:['Situs statis dwibahasa ID/EN terang (gading + kanvas WebGL medan cair): GSAP core, ScrollTrigger, SplitText di-vendor lokal, dibundel esbuild (tools/build-vendor.sh); shader WebGL ditulis sendiri (~4 KB).',
              'Di-host sendiri: nginx di VM Proxmox VE (VM101), diekspos lewat Cloudflare Tunnel, unit systemd.',
              'Tanpa port forward router; PDF CV dan sertifikat disajikan sebagai aset statis.']},
    en:{title:'Portfolio Site (dasril.my.id)', meta:'2026 · Developer & Infrastructure', repoLabel:'portfolio repo',
        long:['Bilingual ID/EN static site, light theme (ivory + WebGL liquid-field canvas): GSAP core, ScrollTrigger and SplitText vendored locally, bundled with esbuild (tools/build-vendor.sh); the WebGL shader is written in-house (~4 KB).',
              'Self-hosted: nginx on a Proxmox VE VM (VM101), exposed through Cloudflare Tunnel, systemd units.',
              'No router port forwarding; the CV PDF and certificates are served as static assets.']}}
};
var CERTS = [
  {f:'mtcna.pdf', id:'MTCNA — MikroTik Certified Network Associate', en:'MTCNA — MikroTik Certified Network Associate', k:'mtcna mikrotik jaringan network'},
  {f:'ef-set-c1-advanced.pdf', id:'EF SET Certificate — English C1 Advanced', en:'EF SET Certificate — English C1 Advanced', k:'ef set english inggris c1'},
  {f:'oracle-java-foundations.pdf', id:'Oracle Academy — Java Foundations', en:'Oracle Academy — Java Foundations', k:'oracle java foundations academy'},
  {f:'oracle-database-sql.pdf', id:'Oracle Academy — Database Programming with SQL', en:'Oracle Academy — Database Programming with SQL', k:'oracle database sql academy'},
  {f:'vsga-junior-web-administrator.pdf', id:'Digitalent VSGA — Junior Web Administrator', en:'Digitalent VSGA — Junior Web Administrator', k:'vsga digitalent web administrator kominfo'},
  {f:'prokerna-python-dasar.pdf', id:'Prokerna — Pemrograman Python Dasar', en:'Prokerna — Python Basics Training', k:'prokerna python dasar'}
];
function certHref(f){ return '/assets/sertifikat/' + f; }

/* halaman statis: view & bahasa dibaca dari atribut <html> (data-v, data-l) */
var URLS = {id:{home:'/', proyek:'/proyek/', cv:'/cv/'}, en:{home:'/en/', proyek:'/en/projects/', cv:'/en/cv/'}};
function pageUrl(v, l){ return (URLS[l] || URLS.id)[v] || (l === 'en' ? '/en/' : '/'); }
function cur(){ return {view:root.getAttribute('data-v')||'home', lang:root.getAttribute('data-l')||'id'}; }
function pageEl(v,l){ return document.querySelector('.page[data-v="'+v+'"][data-l="'+l+'"]'); }

/* ================= 1. progress baca + scrollspy ================= */
var rp = $('#rp');
function progress(){
  if (!rp) return;
  var max = document.documentElement.scrollHeight - window.innerHeight;
  var p = max > 0 ? Math.min(1, Math.max(0, window.scrollY / max)) : 0;
  rp.style.transform = 'scaleX(' + p.toFixed(4) + ')';
}
function spy(){
  var s = cur();
  var anchors = $$('.nav a[data-anchor]');
  if (s.view !== 'home') { anchors.forEach(function(a){ if (a.getAttribute('aria-current') === 'location') a.removeAttribute('aria-current'); }); return; }
  var pg = pageEl('home', s.lang); if (!pg) return;
  var secs = $$('[data-sec]', pg).filter(function(el){ return el.getClientRects().length > 0; });
  var y = window.scrollY + window.innerHeight * 0.38, name = null;
  secs.forEach(function(el){ if (el.getBoundingClientRect().top + window.scrollY <= y) name = el.getAttribute('data-sec'); });
  /* di dasar halaman: seksi terakhir yang punya tautan nav (mis. kontak tidak pernah melewati ambang 38%) */
  if (window.scrollY + window.innerHeight >= document.documentElement.scrollHeight - 2) {
    for (var i = secs.length - 1; i >= 0; i--) {
      var nm = secs[i].getAttribute('data-sec');
      if (anchors.some(function(a){ return a.getAttribute('data-anchor') === '#' + nm; })) { name = nm; break; }
    }
  }
  anchors.forEach(function(a){
    var m = a.getAttribute('data-anchor').slice(1);
    if (m === name) a.setAttribute('aria-current', 'location');
    else if (a.getAttribute('aria-current') === 'location') a.removeAttribute('aria-current');
  });
}
var rafPend = false;
function onScroll(){
  if (rafPend) return; rafPend = true;
  requestAnimationFrame(function(){ rafPend = false; progress(); spy(); });
}
window.addEventListener('scroll', onScroll, {passive:true});
window.addEventListener('resize', onScroll);

/* ================= 2. reveal saat masuk layar ================= */
var RV = '.sec-h .h2,.lead,.facts,.skills .skill,.jobs .job,.certs .cert,.edu-row,.cbox,.chips,.term';
function initReveal(){
  if (RM) return;
  root.classList.add('js');
  var io = ('IntersectionObserver' in window) ? new IntersectionObserver(function(es){
    es.forEach(function(e){ if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
  }, {rootMargin:'0px 0px -8% 0px', threshold:.06}) : null;
  $$('.page').forEach(function(pg){
    $$(RV, pg).forEach(function(el, i){
      if (el.classList.contains('rv')) return;
      el.classList.add('rv');
      el.style.transitionDelay = (Math.min(i, 4) * 45) + 'ms';
      if (io) io.observe(el); else el.classList.add('in');
    });
  });
}

/* ================= 3. count-up angka statistik ================= */
function initCount(){
  if (RM || !('IntersectionObserver' in window)) return;
  var io = new IntersectionObserver(function(es){
    es.forEach(function(e){ if (e.isIntersecting) { io.unobserve(e.target); run(e.target); } });
  }, {threshold:.45});
  $$('.stats .stat b').forEach(function(b){
    if (!/\d/.test(b.textContent) || b.dataset.cu) return;
    b.dataset.cu = '1'; io.observe(b);
  });
  function run(b){
    var finalTxt = b.textContent.trim();
    var nums = finalTxt.match(/\d+(?:\.\d+)?/g) || [];
    if (!nums.length) return;
    var dec = nums.map(function(n){ return n.indexOf('.') >= 0 ? n.split('.')[1].length : 0; });
    var parts = finalTxt.split(/(\d+(?:\.\d+)?)/);
    var t0 = performance.now(), D = 820;
    function tick(now){
      var k = Math.min(1, Math.max(0, (now - t0) / D)), e = 1 - Math.pow(1 - k, 3), out = '', n = 0;
      parts.forEach(function(s){
        if (/^\d/.test(s)) { out += (parseFloat(nums[n]) * e).toFixed(dec[n]); n++; } else out += s;
      });
      b.textContent = k < 1 ? out : finalTxt;
      if (k < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }
}

/* ================= 4b. tombol Detail pada tiap proyek ================= */
function initOpenButtons(){
  $$('.prj[data-slug],.prj-full[data-slug]').forEach(function(el){
    if (el.querySelector('.prj-open')) return;
    var pg = el.closest('.page'); var lang = pg ? (pg.getAttribute('data-l') || 'id') : 'id';
    var slug = el.getAttribute('data-slug');
    var b = document.createElement('button'); b.type = 'button'; b.className = 'prj-open';
    b.setAttribute('data-open', slug); b.setAttribute('aria-haspopup', 'dialog');
    b.innerHTML = esc(L[lang].detail) + ' <span aria-hidden="true">→</span>';
    if (el.classList.contains('prj')) {
      var meta = el.querySelector('.prj-meta');
      if (meta) meta.insertBefore(b, meta.querySelector('.prj-link') || null); else el.appendChild(b);
    } else {
      var pm = el.querySelector('p.meta');
      if (pm) { pm.appendChild(document.createTextNode(' ')); pm.appendChild(b); } else el.appendChild(b);
    }
  });
}

/* ================= 4. filter chip proyek ================= */
function initFilter(){
  $$('.chips').forEach(function(box){
    var pg = box.closest('.page'); if (!pg) return;
    var rows = $$('.prj[data-slug],.prj-full[data-slug]', pg), n = box.querySelector('.chips-n');
    box.addEventListener('click', function(e){
      var c = e.target.closest('.chip'); if (!c) return;
      var f = c.getAttribute('data-f'), lang = pg.getAttribute('data-l') || 'id';
      $$('.chip', box).forEach(function(x){ x.setAttribute('aria-pressed', String(x === c)); });
      var shown = 0;
      rows.forEach(function(r){
        var tags = (r.getAttribute('data-tags') || '').split(' ');
        var ok = f === 'all' || tags.indexOf(f) >= 0;
        r.hidden = !ok; if (ok) shown++;
      });
      pg.setAttribute('data-filter', f);
      if (n) n.textContent = shown + ' ' + L[lang].of + ' ' + rows.length;
    });
  });
}

/* ================= 5. overlay: dialog + palette ================= */
var dlg = $('#dlg'), dlgT = $('#dlg-t'), dlgM = $('#dlg-meta'), dlgB = $('#dlg-b'), dlgPanel = $('#dlg .ov-panel');
var pal = $('#pal'), palQ = $('#pal-q'), palList = $('#pal-list'), palEmpty = $('#pal-empty'), palPanel = $('#pal .ov-panel');
var toastEl = $('#toast'), toastTimer = null;
var dlgKind = null, dlgSlug = null, lastFocus = null;

function toast(msg){
  if (!toastEl) return;
  toastEl.textContent = msg;
  toastEl.classList.add('on');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(function(){ toastEl.classList.remove('on'); }, 2200);
}
function lock(){ var on = !dlg.hidden || !pal.hidden; root.classList.toggle('lock', on); document.body.classList.toggle('lock', on); }
function focusables(panel){
  return $$('a[href],button:not([disabled]),input:not([disabled]),textarea,select,[tabindex]:not([tabindex="-1"])', panel)
    .filter(function(el){ return el.getClientRects().length > 0; });
}
function trap(panel, e){
  if (e.key !== 'Tab') return;
  var f = focusables(panel); if (!f.length) return;
  var first = f[0], last = f[f.length - 1], a = document.activeElement;
  if (e.shiftKey && (a === first || !panel.contains(a))) { e.preventDefault(); last.focus(); }
  else if (!e.shiftKey && a === last) { e.preventDefault(); first.focus(); }
}
/* ----- dialog proyek / sertifikat ----- */
function hasProj(slug){ return Object.prototype.hasOwnProperty.call(PROJ, slug); }
function projMarkup(slug, lang){
  if (!hasProj(slug)) return null;
  var p = PROJ[slug];
  var d = p[lang] || p.id, t = L[lang];
  var tags = (p.tags || []).map(function(x){ return '<span>' + esc(TAGS[lang][x] || x) + '</span>'; }).join('');
  var lis = (d.long || []).map(function(x){ return '<li>' + esc(x) + '</li>'; }).join('');
  return {
    title: d.title, meta: d.meta,
    body: '<div class="dlg-tags">' + tags + '</div><ul>' + lis + '</ul>'
      + '<div class="dlg-acts"><a class="btn" href="' + esc(p.repo) + '" rel="noopener" target="_blank">' + esc(t.repo) + ' · ' + esc(repoPath(p.repo)) + '</a>'
      + '<button type="button" class="btn btn-ghost" data-copy="' + esc(linkFor(slug)) + '" data-msg="' + esc(t.copiedLink) + '">' + esc(t.copyLink) + '</button></div>'
      + '<p class="dlg-note mono">' + esc(p.stack) + '</p>'
  };
}
function linkFor(slug){ return location.href.split('#')[0] + '#proyek-' + slug; }
function repoPath(u){ return String(u || '').replace(/^https?:\/\/github\.com\//, '').replace(/\/$/, ''); }
function openProj(slug, opts){
  opts = opts || {};
  var s = cur(), m = projMarkup(slug, s.lang);
  if (!m) { if (opts.push !== false) toast(L[s.lang].notFound); return; }
  dlgPanel.classList.remove('wide');
  dlgT.textContent = m.title; dlgM.textContent = m.meta; dlgB.innerHTML = m.body;
  dlgKind = 'proj'; dlgSlug = slug;
  dlg.hidden = false;
  if (opts.silent !== true) { lastFocus = document.activeElement; }
  lock();
  dlg.querySelector('.dlg-x').setAttribute('aria-label', L[cur().lang].close);
  var x = dlg.querySelector('.dlg-x'); if (x) x.focus();
  if (opts.push !== false) { try { history.pushState(null, '', '#proyek-' + slug); } catch(e){} }
}
function openCert(href, title){
  var s = cur(), t = L[s.lang];
  dlgPanel.classList.add('wide');
  dlgT.textContent = title; dlgM.textContent = t.kCert + ' · PDF · ' + String(href).split('/').pop();
  dlgB.innerHTML = '<iframe class="dlg-frame" src="' + esc(href) + '" title="' + esc(title) + '" loading="lazy"></iframe>'
    + '<div class="dlg-acts"><a class="btn" href="' + esc(href) + '" target="_blank" rel="noopener">' + esc(t.newtab) + '</a>'
    + '<a class="btn btn-ghost" href="' + esc(href) + '" download>' + esc(t.dl) + '</a></div>'
    + '<p class="dlg-note">' + esc(t.frame) + '</p>';
  dlgKind = 'cert'; dlgSlug = null;
  dlg.hidden = false; lastFocus = document.activeElement; lock();
  dlg.querySelector('.dlg-x').setAttribute('aria-label', t.close);
  var x = dlg.querySelector('.dlg-x'); if (x) x.focus();
}
function closeDlg(silent){
  if (dlg.hidden) return;
  dlg.hidden = true; dlgB.innerHTML = '';
  dlgKind = null; dlgSlug = null;
  lock();
  if (!silent) { try { history.replaceState(null, '', location.pathname + location.search); } catch(e){} }
  if (lastFocus && lastFocus.focus && document.contains(lastFocus)) lastFocus.focus();
  else { var h = document.querySelector('.brand'); if (h) h.focus({preventScroll:true}); }
}
function checkHash(){
  var h = location.hash || '', m = /^#proyek-([a-z0-9-]+)$/.exec(h);
  if (m && hasProj(m[1])) { if (!(dlgKind === 'proj' && dlgSlug === m[1])) openProj(m[1], {push:false, silent:true}); return; }
  if (m) toast(L[cur().lang].notFound);
  if (dlgKind === 'proj' && !dlg.hidden) closeDlg(true);
}

/* ----- command palette ----- */
var SEC_LABELS = {
  id:{'tentang':'Tentang','keahlian':'Keahlian','pengalaman':'Pengalaman kerja','proyek-h':'Proyek','sertifikasi':'Sertifikasi & pendidikan','pendidikan':'Pendidikan & bahasa','konsol':'Konsol','kontak':'Kontak'},
  en:{'tentang':'About','keahlian':'Skills','pengalaman':'Work experience','proyek-h':'Projects','sertifikasi':'Certifications & education','pendidikan':'Education & languages','konsol':'Console','kontak':'Contact'}
};
var TYPE_LABEL = {sec:'kSec', page:'kPage', proj:'kProj', cert:'kCert', act:'kAct'};
function palItems(){
  var s = cur(), lang = s.lang, t = L[lang], items = [];
  var home = pageEl('home', lang);
  var secNames = ['tentang','keahlian','pengalaman','proyek-h','sertifikasi','pendidikan','konsol','kontak'];
  secNames.forEach(function(nm){
    /* di beranda: hanya seksi yang ada di halaman; di halaman lain: semua seksi beranda (navigasi) */
    var el = home ? home.querySelector('[data-sec="' + nm + '"]') : null;
    if (home && !el) return;
    var title = (SEC_LABELS[lang] && SEC_LABELS[lang][nm]) || nm;
    items.push({type:'sec', title:title, k:t.kSec, key:(nm + ' bagian section ' + title).toLowerCase(),
      run:function(){
        if (el) { el.scrollIntoView({block:'start'}); try { history.replaceState(null, '', '#' + nm); } catch(e){} }
        else location.href = pageUrl('home', lang) + '#' + nm;
      }});
  });
  var pages = lang === 'id'
    ? [{v:'home', n:'Beranda', k:'beranda home depan'}, {v:'proyek', n:'Proyek', k:'proyek project portfolio'}, {v:'cv', n:'CV', k:'cv resume riwayat'}]
    : [{v:'home', n:'Home', k:'home beranda depan'}, {v:'proyek', n:'Projects', k:'projects proyek portfolio'}, {v:'cv', n:'CV', k:'cv resume'}];
  pages.forEach(function(p){
    items.push({type:'page', title:p.n, k:t.kPage, key:(p.n + ' ' + p.k).toLowerCase(),
      run:function(){ if (p.v === s.view) window.scrollTo(0, 0); else location.href = pageUrl(p.v, lang); }});
  });
  Object.keys(PROJ).forEach(function(slug){
    var d = PROJ[slug][lang] || PROJ[slug].id;
    items.push({type:'proj', title:d.title, k:t.kProj, key:(d.title + ' ' + d.meta + ' ' + PROJ[slug].stack + ' ' + slug).toLowerCase(),
      run:function(){ openProj(slug); }});
  });
  CERTS.forEach(function(c){
    items.push({type:'cert', title:(lang === 'id' ? c.id : c.en), k:t.kCert, key:(c.id + ' ' + c.en + ' ' + c.k + ' pdf sertifikat certificate').toLowerCase(),
      run:function(){ openCert(certHref(c.f), lang === 'id' ? c.id : c.en); }});
  });
  items.push({type:'act', title:t.copy + ' · dasril.hasdar27@gmail.com', k:t.kAct, key:('salin copy email kontak mail ' + t.copy).toLowerCase(),
    run:function(){ copyText('dasril.hasdar27@gmail.com', t.copied + ': dasril.hasdar27@gmail.com'); }});
  items.push({type:'act', title:lang === 'id' ? 'English' : 'Bahasa Indonesia', k:t.kAct, key:'bahasa language english indonesia switch', run:function(){
    var ns = cur(); location.href = pageUrl(ns.view, ns.lang === 'id' ? 'en' : 'id');
  }});
  return items;
}
var palData = [], palSel = 0;
function palRender(){
  var q = (palQ.value || '').trim().toLowerCase();
  var lang = cur().lang;
  palData = palItems().filter(function(it){ return !q || it.key.indexOf(q) >= 0; });
  if (q) palData.sort(function(a, b){ return (a.title.toLowerCase().indexOf(q) === 0 ? -1 : 0) - (b.title.toLowerCase().indexOf(q) === 0 ? -1 : 0); });
  palData = palData.slice(0, 40);
  palSel = 0;
  palList.innerHTML = palData.map(function(it, i){
    return '<li role="option" id="pal-i-' + i + '" data-i="' + i + '" aria-selected="' + (i === 0) + '"><span>' + esc(it.title) + '</span><span class="k">' + esc(L[lang][it.k] || it.k) + '</span></li>';
  }).join('');
  palEmpty.hidden = palData.length > 0;
  if (!palData.length) palEmpty.textContent = L[lang].empty;
  palQ.setAttribute('aria-activedescendant', palData.length ? 'pal-i-0' : '');
}
function palMove(d){
  if (!palData.length) return;
  palSel = (palSel + d + palData.length) % palData.length;
  $$('li', palList).forEach(function(li, i){ li.setAttribute('aria-selected', String(i === palSel)); });
  palQ.setAttribute('aria-activedescendant', 'pal-i-' + palSel);
  var on = palList.querySelector('[aria-selected="true"]'); if (on && on.scrollIntoView) on.scrollIntoView({block:'nearest'});
}
function palRun(i){
  var it = palData[i]; if (!it) return;
  palQ.value = '';
  closePal(true);
  it.run();
}
function openPal(){
  if (!pal.hidden) return;
  lastFocus = document.activeElement;
  pal.hidden = false; lock();
  palQ.placeholder = L[cur().lang].ph;
  palQ.value = ''; palRender();
  palQ.focus();
}
function closePal(silent){
  if (pal.hidden) return;
  pal.hidden = true; lock();
  if (!silent && lastFocus && lastFocus.focus && document.contains(lastFocus)) lastFocus.focus();
}

/* ================= 6. salin ke clipboard ================= */
function copyText(text, msg){
  function done(){ toast(msg); }
  function fallback(){
    var ta = document.createElement('textarea'); ta.value = text; ta.setAttribute('readonly', '');
    ta.style.position = 'fixed'; ta.style.top = '-1000px'; ta.style.opacity = '0';
    document.body.appendChild(ta); ta.select();
    var ok = false; try { ok = document.execCommand('copy'); } catch(e){}
    document.body.removeChild(ta);
    if (ok) done(); else toast(L[cur().lang].copyFail);
  }
  if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, fallback);
  else fallback();
}

/* ================= 7. keahlian -> sorot proyek ================= */
var RELS = [[/^Rust/, ['sceatt']], [/^Python/, ['race-engineer','code-turnitin']], [/^JavaScript/, ['kedaiin','portfolio']],
  [/^SQLite/, ['sceatt','kedaiin']], [/^Alpine/, ['code-turnitin']], [/^HTML5/, ['code-turnitin','portfolio']],
  [/^Proxmox/, ['portfolio']], [/^Linux server/, ['portfolio']], [/^Homelab/, ['portfolio']]];
function relFor(txt){ for (var i = 0; i < RELS.length; i++) if (RELS[i][0].test(txt)) return RELS[i][1]; return null; }
function sklNote(){
  $$('[data-skl-note]').forEach(function(n){
    var pg = n.closest('.page'); var lang = pg ? (pg.getAttribute('data-l') || 'id') : 'id';
    n.textContent = L[lang].sklHint;
  });
}
function markRel(rel, btn){
  var pg = btn.closest('.page'), lang = pg ? (pg.getAttribute('data-l') || 'id') : 'id';
  var names = [];
  $$('.prj[data-slug],.prj-full[data-slug]').forEach(function(el){
    var hit = rel.indexOf(el.getAttribute('data-slug')) >= 0;
    el.classList.toggle('hit', hit); el.classList.toggle('dim', !hit);
  });
  rel.forEach(function(slug){ var p = PROJ[slug]; if (p) names.push((p[lang] || p.id).title); });
  var txt = btn.textContent.trim() + ' → ' + (names.length ? L[lang].related + ' ' + names.join(', ') : L[lang].relatedNone);
  var live = document.getElementById('skl-note-live'); if (live) live.textContent = txt;
  $$('[data-skl-note]').forEach(function(n){
    var p2 = n.closest('.page'); var l2 = p2 ? (p2.getAttribute('data-l') || 'id') : 'id';
    n.textContent = (l2 === lang) ? txt : L[l2].related + ' ' + names.join(', ');
  });
}
function unmarkRel(){ $$('.prj,.prj-full').forEach(function(el){ el.classList.remove('hit', 'dim'); }); sklNote(); }
function initSkills(){
  $$('.skill-list li').forEach(function(li){
    var sp = li.querySelector('span:last-child'); if (!sp || sp.querySelector('.skl')) return;
    var txt = sp.textContent.trim(), rel = relFor(txt); if (!rel) return;
    var b = document.createElement('button'); b.type = 'button'; b.className = 'skl'; b.textContent = txt;
    b.setAttribute('data-rel', rel.join(' ')); b.setAttribute('aria-describedby', 'skl-note-live');
    sp.textContent = ''; sp.appendChild(b);
    b.addEventListener('pointerenter', function(){ markRel(rel, b); });
    b.addEventListener('pointerleave', unmarkRel);
    b.addEventListener('focus', function(){ markRel(rel, b); });
    b.addEventListener('blur', unmarkRel);
  });
  sklNote();
}

/* ================= 8. garis waktu pengalaman ================= */
function buildRails(){
  $$('.jobs').forEach(function(j){
    if (j.querySelector(':scope > .tl')) return;
    var tl = document.createElement('div'); tl.className = 'tl'; tl.setAttribute('aria-hidden', 'true');
    tl.innerHTML = '<i></i>'; j.insertBefore(tl, j.firstChild);
  });
}
function initRails(){
  if (!ST || !G) { $$('.jobs > .tl > i').forEach(function(i){ i.style.transform = 'scaleY(1)'; }); return; }
  $$('.jobs').forEach(function(j){
    var fill = j.querySelector(':scope > .tl > i'); if (!fill || fill.dataset.done) return;
    fill.dataset.done = '1';
    if (RM) { fill.style.transform = 'scaleY(1)'; return; }
    G.to(fill, {scaleY:1, ease:'none', scrollTrigger:{trigger:j, start:'top 78%', end:'bottom 72%', scrub:0.35}});
  });
}

/* ================= 9. magnet + tilt ================= */
function initMagnet(){
  if (!FINE || RM || !G) return;
  $$('.acts, .cbox-acts').forEach(function(box){
    var list = $$('.btn', box).map(function(b){ return {b:b, x:G.quickTo(b, 'x', {duration:.32, ease:'power3'}), y:G.quickTo(b, 'y', {duration:.32, ease:'power3'})}; });
    if (!list.length) return;
    box.addEventListener('pointermove', function(e){
      list.forEach(function(o){
        var r = o.b.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2;
        var dx = e.clientX - cx, dy = e.clientY - cy;
        var near = Math.abs(dx) < r.width / 2 + 40 && Math.abs(dy) < r.height / 2 + 34;
        if (near) { o.x(Math.max(-9, Math.min(9, dx * 0.26))); o.y(Math.max(-7, Math.min(7, dy * 0.3))); }
        else { o.x(0); o.y(0); }
      });
    });
    box.addEventListener('pointerleave', function(){ list.forEach(function(o){ o.x(0); o.y(0); }); });
  });
}
function initTilt(){
  if (!FINE || RM || !G) return;
  $$('.prj').forEach(function(card){
    G.set(card, {transformPerspective:900});
    var rx = G.quickTo(card, 'rotationX', {duration:.4, ease:'power2'}),
        ry = G.quickTo(card, 'rotationY', {duration:.4, ease:'power2'}),
        yy = G.quickTo(card, 'y', {duration:.4, ease:'power2'});
    card.addEventListener('pointermove', function(e){
      var r = card.getBoundingClientRect();
      var px = (e.clientX - r.left) / r.width - .5, py = (e.clientY - r.top) / r.height - .5;
      rx(-py * 2.6); ry(px * 1.6); yy(-2);
    });
    card.addEventListener('pointerleave', function(){ rx(0); ry(0); yy(0); });
  });
}

/* ================= 10. kursor cincin ================= */
function initCursor(){
  if (!FINE || RM) return;
  var c = $('#cur'); if (!c) return;
  var x = -100, y = -100, tx = -100, ty = -100, shown = false;
  window.addEventListener('pointermove', function(e){
    if (e.pointerType === 'touch') return;
    tx = e.clientX; ty = e.clientY;
    if (!shown) { shown = true; x = tx; y = ty; c.classList.add('on'); }
    var hot = e.target && e.target.closest && e.target.closest('a,button,input,label,[role="button"],.prj,.chip,.skl');
    c.classList.toggle('hot', !!hot);
  }, {passive:true});
  document.addEventListener('pointerleave', function(){ c.classList.remove('on'); shown = false; });
  (function loop(){
    x += (tx - x) * 0.2; y += (ty - y) * 0.2;
    c.style.transform = 'translate3d(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px,0)';
    requestAnimationFrame(loop);
  })();
}

/* ================= 11. hero: split per huruf + reveal + hover ================= */
function initHero(){
  if (!window.SplitText || !G) return;
  $$('.page[data-v="home"] .hero .h1').forEach(function(h){
    if (h.dataset.split) return; h.dataset.split = '1';
    var st = new window.SplitText(h, {type:'chars,words', charsClass:'ch', wordsClass:'wd', aria:false});
    if (RM) return;
    G.from(st.chars, {opacity:0, y:22, stagger:0.022, duration:.62, ease:'power3.out', delay:0.06, clearProps:'opacity,transform'});
    if (!FINE) return;
    st.chars.forEach(function(ch){
      if (!ch.textContent.trim()) return;
      var up = G.quickTo(ch, 'y', {duration:.32, ease:'power2.out'});
      ch.addEventListener('pointerenter', function(){ up(-7); G.to(ch, {color:'#0E3B38', duration:.22, ease:'power1.out', overwrite:'auto'}); });
      ch.addEventListener('pointerleave', function(){ up(0); G.to(ch, {color:'#14130E', duration:.22, ease:'power1.out', overwrite:'auto'}); });
    });
  });
}

/* ================= 12. terminal infra ================= */
function termOut(lang, cmd){
  var id = lang === 'id';
  switch (cmd) {
    case 'help': return [
      ['help            daftar perintah','dim'],
      ['whoami          identitas & sertifikasi','dim'],
      ['ls proyek       enam proyek + repo','dim'],
      ['cat sertifikat  lima sertifikat, enam PDF','dim'],
      ['cat kontak      email & github','dim'],
      ['clear           bersihkan layar','dim']
    ];
    case 'whoami': return [
      ['muhammad dasril asdar','hi'],
      [id ? 'teknisi IT support & jaringan · Makassar, Indonesia' : 'IT support & network technician · Makassar, Indonesia','ok'],
      ['MTCNA 2602NA6309 · S1 Informatika, IPK 3.61' + (id ? ' · lulus Januari 2026' : ' · graduated January 2026'),''],
      [id ? 'homelab: Proxmox VE · Linux · nginx · Cloudflare Tunnel' : 'homelab: Proxmox VE · Linux · nginx · Cloudflare Tunnel','']
    ];
    case 'ls proyek': return [
      ['kedaiin/         POS  · 2026                Kedaiin-release',''],
      ['pc-monitor/      infra tool · TypeScript    pc-monitor',''],
      ['sceatt/          app · Rust/WebView         sceatt',''],
      ['race-engineer/   tool · Python              race-engineer',''],
      ['code-turnitin/   web · Flask/Tailwind       Code-Turnitin',''],
      ['portfolio/       web infra · this site      portfolio','']
    ];
    case 'cat sertifikat': case 'ls sertifikat': return CERTS.map(function(c){
      return ['assets/sertifikat/' + c.f, 'ok'];
    });
    case 'cat kontak': return [
      ['dasril.hasdar27@gmail.com','ok'],
      ['github.com/LIinz27',''],
      ['dasril.my.id','']
    ];
    default: return [[(id ? 'perintah tidak dikenal: ' : 'unknown command: ') + cmd + (id ? ' — ketik help' : ' — type help'), 'dim']];
  }
}
function initTerms(){
  $$('[data-term]').forEach(function(term){
    var out = term.querySelector('.term-out'), form = term.querySelector('.term-in'), input = term.querySelector('input');
    var pg = term.closest('.page'), lang = pg ? (pg.getAttribute('data-l') || 'id') : 'id';
    var hist = [], hp = 0;
    function line(txt, cls){
      var d = document.createElement('span'); d.className = 'ln' + (cls ? ' ' + cls : ''); d.textContent = txt;
      out.appendChild(d); out.scrollTop = out.scrollHeight;
    }
    function run(cmd){
      if (cmd === 'clear') { out.innerHTML = ''; return; }
      termOut(lang, cmd).forEach(function(l){ line(l[0], l[1]); });
    }
    form.addEventListener('submit', function(e){
      e.preventDefault(); var v = input.value.trim(); if (!v) return;
      hist.push(v); hp = hist.length; line('$ ' + v, 'ok'); run(v); input.value = '';
    });
    input.addEventListener('keydown', function(e){
      if (e.key === 'ArrowUp' && hist.length) { hp = Math.max(0, hp - 1); input.value = hist[hp]; e.preventDefault(); }
      else if (e.key === 'ArrowDown') { hp = Math.min(hist.length, hp + 1); input.value = hist[hp] || ''; e.preventDefault(); }
    });
    term.addEventListener('click', function(e){
      var b = e.target.closest('.tcmd');
      if (b) { var c = b.getAttribute('data-cmd'); hist.push(c); hp = hist.length; line('$ ' + c, 'ok'); run(c); input.focus(); return; }
      if (e.target.closest('.term-out')) input.focus();
    });
  });
}

/* ================= 13. klip global: klik, keyboard, hash ================= */
document.addEventListener('click', function(e){
  var t = e.target;
  /* dialog close */
  if (t.closest('[data-close]') || t === dlg) { closeDlg(); return; }
  if (t === pal) { closePal(); return; }
  /* salin */
  var cp = t.closest('[data-copy]');
  if (cp) { e.preventDefault(); copyText(cp.getAttribute('data-copy'), cp.getAttribute('data-msg') || L[cur().lang].copied); return; }
  /* buka detail proyek */
  var op = t.closest('.prj-open');
  if (op) { e.preventDefault(); openProj(op.getAttribute('data-open')); return; }
  var row = t.closest('.prj[data-slug]');
  if (row && !t.closest('a,button')) { openProj(row.getAttribute('data-slug')); return; }
  /* preview PDF sertifikat */
  var pdf = t.closest('a[href*="/assets/sertifikat/"]');
  if (pdf) {
    var cert = pdf.closest('.cert'), h3 = cert ? cert.querySelector('h3') : null;
    e.preventDefault(); openCert(pdf.getAttribute('href'), h3 ? h3.textContent.trim() : 'PDF');
    return;
  }
  /* buka palette dari tombol header */
  var pb = t.closest('[data-open-palette]');
  if (pb) { e.preventDefault(); openPal(); return; }
  /* hasil palette (klik) */
  var li = t.closest('#pal-list li[data-i]');
  if (li) { palRun(parseInt(li.getAttribute('data-i'), 10)); return; }
});
document.addEventListener('input', function(e){ if (e.target === palQ) palRender(); });
document.addEventListener('keydown', function(e){
  var t = e.target;
  var typing = t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.isContentEditable);
  if ((e.key === 'k' || e.key === 'K') && (e.metaKey || e.ctrlKey)) { e.preventDefault(); if (pal.hidden) openPal(); else closePal(); return; }
  if (e.key === '/' && !typing && pal.hidden && dlg.hidden) { e.preventDefault(); openPal(); return; }
  if (e.key === 'Escape') {
    if (!pal.hidden) { e.preventDefault(); closePal(); return; }
    if (!dlg.hidden) { e.preventDefault(); closeDlg(); return; }
  }
  if (!pal.hidden) {
    if (e.key === 'ArrowDown') { e.preventDefault(); palMove(1); return; }
    if (e.key === 'ArrowUp') { e.preventDefault(); palMove(-1); return; }
    if (e.key === 'Enter') { e.preventDefault(); palRun(palSel); return; }
    trap(palPanel, e); return;
  }
  if (!dlg.hidden) { trap(dlgPanel, e); }
});
window.addEventListener('hashchange', checkHash);

/* ================= 14. init ================= */
initReveal();
initCount();
initOpenButtons();
initFilter();
initSkills();
buildRails();
initRails();
initTerms();
initCursor();
initMagnet();
initTilt();
initHero();
onScroll();
checkHash();
if (ST) { window.addEventListener('load', function(){ ST.refresh(); }); }

/* diagnostics untuk uji */
window.__plus = {
  rm: RM, fine: FINE, gsap: !!G, scrollTrigger: !!ST, split: !!window.SplitText,
  openPal: openPal, closePal: closePal, openProj: openProj, openCert: openCert, closeDlg: closeDlg,
  toast: toast, copyText: copyText, palItems: function(){ return palItems().length; }
};
})();
