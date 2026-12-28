#!/usr/bin/env python3
"""Generator halaman statis dasril.my.id — TERANG CAIR+ (r2-3+).

Menulis 6 halaman situs (ID+EN) dan 6 halaman error (403 404 410 500 502 503)
sebagai HTML pra-render penuh: konten tetap terbaca tanpa JS.

Jalankan dari root repo:  python3 tools/gen.py
"""
import hashlib
import html
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def asset(rel):
    """URL aset + hash isi (?h=xxxxxxxx) supaya cache edge (7 hari) tidak menyajikan versi lama."""
    p = ROOT / rel
    h = hashlib.sha1(p.read_bytes()).hexdigest()[:8] if p.exists() else "00000000"
    return "/%s?h=%s" % (rel, h)


CVPDF = "/assets/cv/cv-dasril-2026-12.pdf"
ORIGIN = "https://dasril.my.id"

UI = {
 "id": {
  "skip": "Lewati ke konten",
  "navLabel": "Navigasi utama",
  "nav": ["Keahlian", "Pengalaman", "CV", "Proyek", "Sertifikasi", "Kontak"],
  "langLabel": "Pilih bahasa",
  "cari": "Cari",
  "palLabel": "Palet perintah",
  "palPh": "Cari bagian, proyek, sertifikat…",
  "palList": "Hasil pencarian",
  "palFoot": ["↑↓ pilih", "Enter buka", "Esc tutup"],
  "close": "Tutup",
 },
 "en": {
  "skip": "Skip to content",
  "navLabel": "Main navigation",
  "nav": ["Skills", "Experience", "CV", "Projects", "Certifications", "Contact"],
  "langLabel": "Choose language",
  "cari": "Search",
  "palLabel": "Command palette",
  "palPh": "Search sections, projects, certificates…",
  "palList": "Search results",
  "palFoot": ["↑↓ move", "Enter open", "Esc close"],
  "close": "Close",
 },
}

COPYRIGHT = "© 2026 Muhammad Dasril Asdar"

# Halaman: path, bahasa, view, judul, deskripsi, pasangan hreflang (id, en), path kanonik.
PAGES = [
    ("index.html", "id", "home",
     "Muhammad Dasril Asdar, Teknisi Jaringan & Infrastruktur",
     "Portofolio Muhammad Dasril Asdar: teknisi jaringan dan infrastruktur bersertifikat MTCNA di Makassar yang juga menulis kode web.",
     ("/", "/en/"), "/"),
    ("en/index.html", "en", "home",
     "Muhammad Dasril Asdar, Network & Infrastructure Technician",
     "Portfolio of Muhammad Dasril Asdar: MTCNA-certified network and infrastructure technician in Makassar who also writes web code.",
     ("/", "/en/"), "/en/"),
    ("proyek/index.html", "id", "proyek",
     "Proyek — Muhammad Dasril Asdar",
     "Proyek Muhammad Dasril Asdar: enam proyek dari CV dan repositori publik LIinz27 — POS, pemantau PC, keuangan Android, telemetri F1, deteksi kemiripan kode, situs portofolio.",
     ("/proyek/", "/en/projects/"), "/proyek/"),
    ("en/projects/index.html", "en", "proyek",
     "Projects — Muhammad Dasril Asdar",
     "Projects by Muhammad Dasril Asdar: six projects from the CV and LIinz27 public repositories — POS, PC monitoring, Android finance, F1 telemetry, code similarity, portfolio site.",
     ("/proyek/", "/en/projects/"), "/en/projects/"),
    ("cv/index.html", "id", "cv",
     "CV — Muhammad Dasril Asdar",
     "CV Muhammad Dasril Asdar: teknisi IT support & jaringan bersertifikat MTCNA, Makassar.",
     ("/cv/", "/en/cv/"), "/cv/"),
    ("en/cv/index.html", "en", "cv",
     "CV — Muhammad Dasril Asdar",
     "CV of Muhammad Dasril Asdar: MTCNA-certified IT support & network technician, Makassar.",
     ("/cv/", "/en/cv/"), "/en/cv/"),
]

# Isi tiap halaman (di dalam .page) — diekstrak dari docs/mockup/r2-3-plus.html.
BODY = {}
BODY[("home", "id")] = """\
<section class="hero wrap">
  <p class="hero-meta"><span>Makassar, Indonesia</span><span>MTCNA 2602NA6309</span></p>
  <h1 class="h1" aria-label="Muhammad Dasril Asdar">Muhammad<br>Dasril Asdar</h1>
  <p class="role">Teknisi jaringan &amp; infrastruktur yang juga menulis kode.</p>
  <div class="acts">
    <a class="btn" href="/assets/cv/cv-dasril-2026-12.pdf" download>Unduh CV (PDF)</a>
    <a class="btn btn-ghost" href="/proyek/">Lihat proyek</a>
    <a class="lnk" href="/cv/">Baca CV lengkap</a>
  </div>
</section><section class="wrap"><div class="stats"><div class="stat"><b>100+</b><span>kamera CCTV</span></div><div class="stat"><b>20-40</b><span>kasus perbaikan PC</span></div><div class="stat"><b>MTCNA</b><span>sertifikasi aktif</span></div><div class="stat"><b>3.61</b><span>IPK S1 Informatika</span></div></div></section><section class="sec wrap" data-sec="tentang">
  <div class="sec-h"><h2 class="h2">Topologi yang saya pasang dan rawat.</h2></div>
  <div class="about">
    <p class="lead">Teknisi IT Support &amp; Jaringan bersertifikat MTCNA: 100+ titik CCTV dan 20-40 kasus perbaikan PC di puluhan klien perusahaan dan retail. Terbiasa instalasi LAN/WLAN, troubleshooting hardware &amp; software Windows, serta on-call support mandiri. Menjalankan homelab sendiri (Proxmox VE, Linux server, nginx, Cloudflare Tunnel) dan mengembangkan aplikasi web serta Android. S1 Informatika (IPK 3.61).</p>
    <dl class="facts"><div><dt>lokasi</dt><dd>Makassar, Indonesia</dd></div><div><dt>sertifikasi</dt><dd>MTCNA 2602NA6309</dd></div><div><dt>pendidikan</dt><dd>Universitas Muhammadiyah Makassar / Sarjana Teknik (S1), Teknik Informatika</dd></div><div><dt>bahasa</dt><dd>Indonesia</dd></div><div><dt>fokus</dt><dd>CCTV, LAN/WLAN, server</dd></div><div><dt>kode</dt><dd>Web, Laravel, Rust</dd></div></dl>
  </div>
</section><section class="sec wrap" data-sec="keahlian">
  <div class="sec-h"><h2 class="h2">Keahlian</h2><span class="mono">4 grup</span><span class="mono skl-note" data-skl-note aria-live="polite"></span></div>
  <div class="skills"><div class="skill"><span class="skill-no">01</span><h3>IT Support &amp; Infrastruktur</h3><ul class="skill-list"><li><span class="mono">01.01</span><span>CCTV/NVR (100+ titik)</span></li><li><span class="mono">01.02</span><span>Jaringan LAN/WLAN &amp; penarikan kabel</span></li><li><span class="mono">01.03</span><span>Router MikroTik</span></li><li><span class="mono">01.04</span><span>Troubleshooting hardware &amp; perakitan PC</span></li><li><span class="mono">01.05</span><span>Instalasi Windows</span></li><li><span class="mono">01.06</span><span>On-call support</span></li></ul></div><div class="skill"><span class="skill-no">02</span><h3>Server &amp; Jaringan</h3><ul class="skill-list"><li><span class="mono">02.01</span><span>Proxmox VE (VM)</span></li><li><span class="mono">02.02</span><span>Linux server (Ubuntu/Debian)</span></li><li><span class="mono">02.03</span><span>Homelab (self-hosting)</span></li><li><span class="mono">02.04</span><span>AI (LLM &amp; agent workflow)</span></li></ul></div><div class="skill"><span class="skill-no">03</span><h3>Pemrograman &amp; Web</h3><ul class="skill-list"><li><span class="mono">03.01</span><span>JavaScript</span></li><li><span class="mono">03.02</span><span>Python</span></li><li><span class="mono">03.03</span><span>PHP (Laravel)</span></li><li><span class="mono">03.04</span><span>Rust</span></li><li><span class="mono">03.05</span><span>HTML5 &amp; CSS3 (Tailwind CSS)</span></li><li><span class="mono">03.06</span><span>Alpine.js</span></li></ul></div><div class="skill"><span class="skill-no">04</span><h3>Database &amp; Tools</h3><ul class="skill-list"><li><span class="mono">04.01</span><span>MySQL</span></li><li><span class="mono">04.02</span><span>SQLite</span></li><li><span class="mono">04.03</span><span>Git/GitHub</span></li></ul></div></div>
</section><section class="sec wrap" data-sec="pengalaman">
  <div class="sec-h"><h2 class="h2">Pengalaman kerja</h2><span class="mono">2 tempat</span></div>
  <div class="jobs"><div class="job">
      <div><h3>Prima Karya</h3><span class="mono">sejak Desember 2025, Makassar</span></div>
      <div><p class="job-role">Teknisi IT Support &amp; Jaringan</p><ul><li>Memasang dan mengonfigurasi lebih dari 100 titik CCTV (kamera, NVR, jalur jaringan) untuk puluhan klien perusahaan dan retail.</li><li>Menyelesaikan 20-40 kasus perbaikan PC di lokasi klien (hardware, software, konektivitas).</li><li>Membangun jaringan LAN/WLAN klien, instalasi Windows, dan pembaruan aplikasi pendukung.</li></ul></div>
    </div><div class="job">
      <div><h3>PT Sinar Galesong Pratama</h3><span class="mono">Oktober 2024 sampai Desember 2024, Makassar</span></div>
      <div><p class="job-role">Web Developer &amp; IT Support Intern</p><ul><li>Mengembangkan website portofolio berbasis PHP Laravel untuk operasional tim sales.</li><li>Menangani IT support harian karyawan (hardware &amp; software) serta mengelola kode dengan Git/GitHub.</li></ul></div>
    </div></div>
</section><section class="sec wrap" data-sec="proyek-h">
  <div class="sec-h"><h2 class="h2">Proyek</h2><span class="mono">Tiap tautan mengarah ke repositori publik proyek.</span></div>
  <div class="chips" role="group" aria-label="Saring proyek"><button type="button" class="chip" data-f="all" aria-pressed="true">Semua<span>6</span></button><button type="button" class="chip" data-f="infra" aria-pressed="false">Infra<span>2</span></button><button type="button" class="chip" data-f="web" aria-pressed="false">Web<span>2</span></button><button type="button" class="chip" data-f="tool" aria-pressed="false">Tool<span>2</span></button><button type="button" class="chip" data-f="app" aria-pressed="false">Aplikasi<span>2</span></button><span class="mono chips-n" aria-live="polite">6 dari 6</span></div>
  <div class="prjs"><div class="prj" data-slug="kedaiin" data-tags="app">
      <span class="prj-no">01</span>
      <div><h3 class="prj-title">Kedaiin POS</h3><span class="prj-role">Pembuat produk POS</span>
        <p class="prj-short">Aplikasi kasir (point of sale); repositori publik Kedaiin-release memuat feed pembaruan rilis, kode aplikasi bersifat privat.</p></div>
      <div class="prj-meta"><span class="mono">2026</span><a class="prj-link" href="https://github.com/LIinz27/Kedaiin-release" rel="noopener">feed rilis Kedaiin-release</a></div>
      <span class="prj-stack">POS / Kedaiin-release</span>
    </div><div class="prj" data-slug="pc-monitor" data-tags="infra tool">
      <span class="prj-no">02</span>
      <div><h3 class="prj-title">PC Monitor</h3><span class="prj-role">Pemantau PC &amp; server</span>
        <p class="prj-short">Alat pemantauan kondisi PC dan server, ditulis dalam TypeScript.</p></div>
      <div class="prj-meta"><span class="mono">2026</span><a class="prj-link" href="https://github.com/LIinz27/pc-monitor" rel="noopener">repo pc-monitor</a></div>
      <span class="prj-stack">TypeScript</span>
    </div><div class="prj" data-slug="sceatt" data-tags="app">
      <span class="prj-no">03</span>
      <div><h3 class="prj-title">Sceatt</h3><span class="prj-role">Aplikasi keuangan pribadi, Android</span>
        <p class="prj-short">Aplikasi Android pencatatan keuangan pribadi: inti Rust dengan antarmuka WebView.</p></div>
      <div class="prj-meta"><span class="mono">2026</span><a class="prj-link" href="https://github.com/LIinz27/sceatt" rel="noopener">repo sceatt</a></div>
      <span class="prj-stack">Rust / WebView</span>
    </div><div class="prj" data-slug="race-engineer" data-tags="tool">
      <span class="prj-no">04</span>
      <div><h3 class="prj-title">Race Engineer</h3><span class="prj-role">Tool Python</span>
        <p class="prj-short">Dashboard telemetri F1 real-time untuk balapan.</p></div>
      <div class="prj-meta"><a class="prj-link" href="https://github.com/LIinz27/race-engineer" rel="noopener">repo race-engineer</a></div>
      <span class="prj-stack">Python</span>
    </div><div class="prj" data-slug="code-turnitin" data-tags="web">
      <span class="prj-no">05</span>
      <div><h3 class="prj-title">Code-Turnitin</h3><span class="prj-role">Fullstack Developer, skripsi</span>
        <p class="prj-short">Sistem deteksi kemiripan source code (Winnowing + Jaccard Similarity): backend Python/Flask dengan rolling hash Rabin-Karp, antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js).</p></div>
      <div class="prj-meta"><span class="mono">2025-2026</span><a class="prj-link" href="https://github.com/LIinz27/Code-Turnitin" rel="noopener">repo Code-Turnitin</a></div>
      <span class="prj-stack">Python / Flask / Tailwind CSS / Alpine.js</span>
    </div><div class="prj" data-slug="portfolio" data-tags="web infra">
      <span class="prj-no">06</span>
      <div><h3 class="prj-title">Situs Portofolio (dasril.my.id)</h3><span class="prj-role">Developer &amp; Infrastruktur</span>
        <p class="prj-short">Situs statis dwibahasa ID/EN terang (gading + kanvas WebGL medan cair) dengan GSAP, ScrollTrigger, dan SplitText; library di-vendor lokal, dibundel esbuild. Di-host sendiri: nginx di VM Proxmox VE + Cloudflare Tunnel.</p></div>
      <div class="prj-meta"><span class="mono">2026</span><a class="prj-link" href="https://github.com/LIinz27/portfolio" rel="noopener">repo portfolio</a></div>
      <span class="prj-stack">HTML / CSS / JS / GSAP / WebGL / esbuild / nginx / Cloudflare Tunnel</span>
    </div></div>
</section><section class="sec wrap" data-sec="sertifikasi">
  <div class="sec-h"><h2 class="h2">Sertifikasi &amp; pendidikan</h2><span class="mono">6 PDF</span></div>
  <div class="certs"><div class="cert"><h3>MTCNA</h3><p>MikroTik Certified Network Associate. No. 2602NA6309 (Februari 2026 sampai Februari 2029).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/mtcna.pdf" rel="noopener">Lihat sertifikat (PDF)</a></div></div><div class="cert"><h3>EF SET Certificate</h3><p>English C1 Advanced, skor 66/100 (2022).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/ef-set-c1-advanced.pdf" rel="noopener">Lihat sertifikat (PDF)</a></div></div><div class="cert"><h3>Oracle Academy</h3><p>Java Foundations (2022) dan Database Programming with SQL (2023).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/oracle-java-foundations.pdf" rel="noopener">Lihat: Java Foundations</a><a class="lnk" href="/assets/sertifikat/oracle-database-sql.pdf" rel="noopener">Lihat: Database SQL</a></div></div><div class="cert"><h3>Digitalent VSGA</h3><p>Junior Web Administrator, Kominfo/BBP3SDM Makassar (2024, 24 jam pelatihan).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/vsga-junior-web-administrator.pdf" rel="noopener">Lihat sertifikat (PDF)</a></div></div><div class="cert"><h3>Prokerna</h3><p>Pelatihan Pemrograman Python Tingkat Dasar (2023, predikat Sangat Baik).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/prokerna-python-dasar.pdf" rel="noopener">Lihat sertifikat (PDF)</a></div></div></div>
</section><section class="sec wrap" data-sec="pendidikan"><div class="two">
  <div><div class="sec-h"><h2 class="h2">pendidikan</h2></div><div class="edu-row"><h3>Universitas Muhammadiyah Makassar</h3><p>Sarjana Teknik (S1), Teknik Informatika IPK 3.61, lulus Januari 2026.</p></div><div class="edu-row"><h3>SMK Muhammadiyah 2 Bontoala, Makassar</h3><p>2020.</p></div></div>
  <div><div class="sec-h"><h2 class="h2">bahasa</h2></div><div class="edu-row"><h3>Indonesia</h3><p>penutur asli</p></div><div class="edu-row"><h3>Inggris</h3><p>C1 Advanced (EF SET 66/100, sertifikat 2022)</p></div></div>
</div></section><section class="sec wrap" data-sec="konsol">
  <div class="sec-h"><h2 class="h2">Konsol</h2><span class="mono">3 perintah</span></div>
  <div class="term" data-term>
    <div class="term-top" aria-hidden="true"><i></i><i></i><i></i><span>dasril@vm101 ~</span></div>
    <div class="term-out" role="log" aria-live="polite" aria-label="Keluaran konsol"><span class="ln dim">Ketik <span class="ok">help</span> untuk daftar perintah, atau klik salah satu tombol di bawah.</span></div>
    <form class="term-in" autocomplete="off">
      <label for="tin-id">$</label>
      <input id="tin-id" type="text" name="cmd" spellcheck="false" autocapitalize="off" placeholder="help" aria-label="Perintah konsol">
    </form>
    <div class="tcmds"><button type="button" class="tcmd" data-cmd="whoami">whoami</button><button type="button" class="tcmd" data-cmd="ls proyek">ls proyek</button><button type="button" class="tcmd" data-cmd="cat sertifikat">cat sertifikat</button><button type="button" class="tcmd" data-cmd="help">help</button></div>
  </div>
</section><section class="sec wrap" data-sec="kontak">
  <div class="cbox">
    <div><h2 class="h2">Mari bicara.</h2>
      <a class="mail" href="mailto:dasril.hasdar27@gmail.com">dasril.hasdar27@gmail.com</a></div>
    <div class="cbox-acts">
      <button type="button" class="btn btn-ghost copy" data-copy="dasril.hasdar27@gmail.com" data-msg="Email disalin: dasril.hasdar27@gmail.com">Salin email</button>
      <a class="btn" href="/assets/cv/cv-dasril-2026-12.pdf" download>Unduh CV (PDF)</a>
      <a class="lnk" href="https://github.com/LIinz27" rel="noopener">github · LIinz27</a>
    </div>
  </div>
</section></div>
"""
BODY[("home", "en")] = """\
<section class="hero wrap">
  <p class="hero-meta"><span>Makassar, Indonesia</span><span>MTCNA 2602NA6309</span></p>
  <h1 class="h1" aria-label="Muhammad Dasril Asdar">Muhammad<br>Dasril Asdar</h1>
  <p class="role">Network &amp; infrastructure technician who also writes code.</p>
  <div class="acts">
    <a class="btn" href="/assets/cv/cv-dasril-2026-12.pdf" download>Download CV (PDF)</a>
    <a class="btn btn-ghost" href="/en/projects/">View projects</a>
    <a class="lnk" href="/en/cv/">Read full CV</a>
  </div>
</section><section class="wrap"><div class="stats"><div class="stat"><b>100+</b><span>CCTV cameras</span></div><div class="stat"><b>20-40</b><span>PC repair cases</span></div><div class="stat"><b>MTCNA</b><span>active certification</span></div><div class="stat"><b>3.61</b><span>Informatics GPA</span></div></div></section><section class="sec wrap" data-sec="tentang">
  <div class="sec-h"><h2 class="h2">The topology I install and maintain.</h2></div>
  <div class="about">
    <p class="lead">MTCNA-certified IT support &amp; network technician: 100+ CCTV endpoints and 20-40 PC repair cases for dozens of corporate and retail clients. Experienced in LAN/WLAN installation, Windows hardware &amp; software troubleshooting, and independent on-call support. Runs a personal homelab (Proxmox VE, Linux servers, nginx, Cloudflare Tunnel) and builds web and Android applications. Bachelor of Informatics (GPA 3.61).</p>
    <dl class="facts"><div><dt>location</dt><dd>Makassar, Indonesia</dd></div><div><dt>certification</dt><dd>MTCNA 2602NA6309</dd></div><div><dt>education</dt><dd>Universitas Muhammadiyah Makassar / Bachelor of Engineering (S1), Informatics</dd></div><div><dt>languages</dt><dd>Indonesian</dd></div><div><dt>focus</dt><dd>CCTV, LAN/WLAN, servers</dd></div><div><dt>code</dt><dd>Web, Laravel, Rust</dd></div></dl>
  </div>
</section><section class="sec wrap" data-sec="keahlian">
  <div class="sec-h"><h2 class="h2">Skills</h2><span class="mono">4 groups</span><span class="mono skl-note" data-skl-note aria-live="polite"></span></div>
  <div class="skills"><div class="skill"><span class="skill-no">01</span><h3>IT support &amp; infrastructure</h3><ul class="skill-list"><li><span class="mono">01.01</span><span>CCTV/NVR (100+ endpoints)</span></li><li><span class="mono">01.02</span><span>LAN/WLAN networking &amp; cabling</span></li><li><span class="mono">01.03</span><span>MikroTik routers</span></li><li><span class="mono">01.04</span><span>Hardware troubleshooting &amp; PC assembly</span></li><li><span class="mono">01.05</span><span>Windows installation</span></li><li><span class="mono">01.06</span><span>On-call support</span></li></ul></div><div class="skill"><span class="skill-no">02</span><h3>Servers &amp; networking</h3><ul class="skill-list"><li><span class="mono">02.01</span><span>Proxmox VE (VMs)</span></li><li><span class="mono">02.02</span><span>Linux servers (Ubuntu/Debian)</span></li><li><span class="mono">02.03</span><span>Homelab (self-hosting)</span></li><li><span class="mono">02.04</span><span>AI (LLM &amp; agent workflow)</span></li></ul></div><div class="skill"><span class="skill-no">03</span><h3>Programming &amp; web</h3><ul class="skill-list"><li><span class="mono">03.01</span><span>JavaScript</span></li><li><span class="mono">03.02</span><span>Python</span></li><li><span class="mono">03.03</span><span>PHP (Laravel)</span></li><li><span class="mono">03.04</span><span>Rust</span></li><li><span class="mono">03.05</span><span>HTML5 &amp; CSS3 (Tailwind CSS)</span></li><li><span class="mono">03.06</span><span>Alpine.js</span></li></ul></div><div class="skill"><span class="skill-no">04</span><h3>Databases &amp; tools</h3><ul class="skill-list"><li><span class="mono">04.01</span><span>MySQL</span></li><li><span class="mono">04.02</span><span>SQLite</span></li><li><span class="mono">04.03</span><span>Git/GitHub</span></li></ul></div></div>
</section><section class="sec wrap" data-sec="pengalaman">
  <div class="sec-h"><h2 class="h2">Work experience</h2><span class="mono">2 places</span></div>
  <div class="jobs"><div class="job">
      <div><h3>Prima Karya</h3><span class="mono">since December 2025, Makassar</span></div>
      <div><p class="job-role">IT support &amp; network technician</p><ul><li>Installed and configured 100+ CCTV endpoints (cameras, NVR, network cabling) for dozens of corporate and retail clients.</li><li>Resolved 20-40 PC repair cases at client sites (hardware, software, connectivity).</li><li>Built client LAN/WLAN networks, installed Windows, and updated supporting applications.</li></ul></div>
    </div><div class="job">
      <div><h3>PT Sinar Galesong Pratama</h3><span class="mono">October 2024 to December 2024, Makassar</span></div>
      <div><p class="job-role">Web developer &amp; IT support intern</p><ul><li>Developed a PHP Laravel portfolio website for the sales team operations.</li><li>Handled daily employee IT support (hardware &amp; software) and managed code with Git/GitHub.</li></ul></div>
    </div></div>
</section><section class="sec wrap" data-sec="proyek-h">
  <div class="sec-h"><h2 class="h2">Projects</h2><span class="mono">Each link points to the project’s public repository.</span></div>
  <div class="chips" role="group" aria-label="Filter projects"><button type="button" class="chip" data-f="all" aria-pressed="true">All<span>6</span></button><button type="button" class="chip" data-f="infra" aria-pressed="false">Infra<span>2</span></button><button type="button" class="chip" data-f="web" aria-pressed="false">Web<span>2</span></button><button type="button" class="chip" data-f="tool" aria-pressed="false">Tool<span>2</span></button><button type="button" class="chip" data-f="app" aria-pressed="false">App<span>2</span></button><span class="mono chips-n" aria-live="polite">6 of 6</span></div>
  <div class="prjs"><div class="prj" data-slug="kedaiin" data-tags="app">
      <span class="prj-no">01</span>
      <div><h3 class="prj-title">Kedaiin POS</h3><span class="prj-role">POS product maker</span>
        <p class="prj-short">Point-of-sale app; the public Kedaiin-release repository carries the release update feed, the application code stays private.</p></div>
      <div class="prj-meta"><span class="mono">2026</span><a class="prj-link" href="https://github.com/LIinz27/Kedaiin-release" rel="noopener">Kedaiin-release feed</a></div>
      <span class="prj-stack">POS / Kedaiin-release</span>
    </div><div class="prj" data-slug="pc-monitor" data-tags="infra tool">
      <span class="prj-no">02</span>
      <div><h3 class="prj-title">PC Monitor</h3><span class="prj-role">PC &amp; server monitor</span>
        <p class="prj-short">PC and server condition monitoring tool, written in TypeScript.</p></div>
      <div class="prj-meta"><span class="mono">2026</span><a class="prj-link" href="https://github.com/LIinz27/pc-monitor" rel="noopener">pc-monitor repo</a></div>
      <span class="prj-stack">TypeScript</span>
    </div><div class="prj" data-slug="sceatt" data-tags="app">
      <span class="prj-no">03</span>
      <div><h3 class="prj-title">Sceatt</h3><span class="prj-role">Personal finance app, Android</span>
        <p class="prj-short">Personal finance tracking Android app: Rust core with a WebView interface.</p></div>
      <div class="prj-meta"><span class="mono">2026</span><a class="prj-link" href="https://github.com/LIinz27/sceatt" rel="noopener">sceatt repo</a></div>
      <span class="prj-stack">Rust / WebView</span>
    </div><div class="prj" data-slug="race-engineer" data-tags="tool">
      <span class="prj-no">04</span>
      <div><h3 class="prj-title">Race Engineer</h3><span class="prj-role">Python tool</span>
        <p class="prj-short">Real-time F1 telemetry dashboard for races.</p></div>
      <div class="prj-meta"><a class="prj-link" href="https://github.com/LIinz27/race-engineer" rel="noopener">race-engineer repo</a></div>
      <span class="prj-stack">Python</span>
    </div><div class="prj" data-slug="code-turnitin" data-tags="web">
      <span class="prj-no">05</span>
      <div><h3 class="prj-title">Code-Turnitin</h3><span class="prj-role">Fullstack Developer, thesis</span>
        <p class="prj-short">Source-code similarity detection system (Winnowing + Jaccard similarity): Python/Flask backend with Rabin-Karp rolling hash, two-column comparison interface (Tailwind CSS, Alpine.js).</p></div>
      <div class="prj-meta"><span class="mono">2025-2026</span><a class="prj-link" href="https://github.com/LIinz27/Code-Turnitin" rel="noopener">Code-Turnitin repo</a></div>
      <span class="prj-stack">Python / Flask / Tailwind CSS / Alpine.js</span>
    </div><div class="prj" data-slug="portfolio" data-tags="web infra">
      <span class="prj-no">06</span>
      <div><h3 class="prj-title">Portfolio Site (dasril.my.id)</h3><span class="prj-role">Developer &amp; Infrastructure</span>
        <p class="prj-short">Light bilingual ID/EN static site (ivory + WebGL liquid-field canvas) with GSAP, ScrollTrigger and SplitText; libraries vendored locally and bundled with esbuild. Self-hosted: nginx on a Proxmox VE VM + Cloudflare Tunnel.</p></div>
      <div class="prj-meta"><span class="mono">2026</span><a class="prj-link" href="https://github.com/LIinz27/portfolio" rel="noopener">portfolio repo</a></div>
      <span class="prj-stack">HTML / CSS / JS / GSAP / WebGL / esbuild / nginx / Cloudflare Tunnel</span>
    </div></div>
</section><section class="sec wrap" data-sec="sertifikasi">
  <div class="sec-h"><h2 class="h2">Certifications &amp; education</h2><span class="mono">6 PDF</span></div>
  <div class="certs"><div class="cert"><h3>MTCNA</h3><p>MikroTik Certified Network Associate. No. 2602NA6309 (February 2026 to February 2029).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/mtcna.pdf" rel="noopener">View certificate (PDF)</a></div></div><div class="cert"><h3>EF SET Certificate</h3><p>English C1 Advanced, score 66/100 (2022).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/ef-set-c1-advanced.pdf" rel="noopener">View certificate (PDF)</a></div></div><div class="cert"><h3>Oracle Academy</h3><p>Java Foundations (2022) and Database Programming with SQL (2023).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/oracle-java-foundations.pdf" rel="noopener">View: Java Foundations</a><a class="lnk" href="/assets/sertifikat/oracle-database-sql.pdf" rel="noopener">View: Database SQL</a></div></div><div class="cert"><h3>Digitalent VSGA</h3><p>Junior Web Administrator, Kominfo/BBP3SDM Makassar (2024, 24 training hours).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/vsga-junior-web-administrator.pdf" rel="noopener">View certificate (PDF)</a></div></div><div class="cert"><h3>Prokerna</h3><p>Python Programming Basics training (2023, grade Excellent).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/prokerna-python-dasar.pdf" rel="noopener">View certificate (PDF)</a></div></div></div>
</section><section class="sec wrap" data-sec="pendidikan"><div class="two">
  <div><div class="sec-h"><h2 class="h2">education</h2></div><div class="edu-row"><h3>Universitas Muhammadiyah Makassar</h3><p>Bachelor of Engineering (S1), Informatics GPA 3.61, graduated January 2026.</p></div><div class="edu-row"><h3>SMK Muhammadiyah 2 Bontoala, Makassar</h3><p>2020.</p></div></div>
  <div><div class="sec-h"><h2 class="h2">languages</h2></div><div class="edu-row"><h3>Indonesian</h3><p>native speaker</p></div><div class="edu-row"><h3>English</h3><p>C1 Advanced (EF SET 66/100, certificate 2022)</p></div></div>
</div></section><section class="sec wrap" data-sec="konsol">
  <div class="sec-h"><h2 class="h2">Console</h2><span class="mono">3 commands</span></div>
  <div class="term" data-term>
    <div class="term-top" aria-hidden="true"><i></i><i></i><i></i><span>dasril@vm101 ~</span></div>
    <div class="term-out" role="log" aria-live="polite" aria-label="Console output"><span class="ln dim">Type <span class="ok">help</span> for the command list, or click one of the buttons below.</span></div>
    <form class="term-in" autocomplete="off">
      <label for="tin-en">$</label>
      <input id="tin-en" type="text" name="cmd" spellcheck="false" autocapitalize="off" placeholder="help" aria-label="Console command">
    </form>
    <div class="tcmds"><button type="button" class="tcmd" data-cmd="whoami">whoami</button><button type="button" class="tcmd" data-cmd="ls proyek">ls proyek</button><button type="button" class="tcmd" data-cmd="cat sertifikat">cat sertifikat</button><button type="button" class="tcmd" data-cmd="help">help</button></div>
  </div>
</section><section class="sec wrap" data-sec="kontak">
  <div class="cbox">
    <div><h2 class="h2">Let’s talk.</h2>
      <a class="mail" href="mailto:dasril.hasdar27@gmail.com">dasril.hasdar27@gmail.com</a></div>
    <div class="cbox-acts">
      <button type="button" class="btn btn-ghost copy" data-copy="dasril.hasdar27@gmail.com" data-msg="Email copied: dasril.hasdar27@gmail.com">Copy email</button>
      <a class="btn" href="/assets/cv/cv-dasril-2026-12.pdf" download>Download CV (PDF)</a>
      <a class="lnk" href="https://github.com/LIinz27" rel="noopener">github · LIinz27</a>
    </div>
  </div>
</section></div>
"""
BODY[("proyek", "id")] = """\
<div class="wrap">
  <div class="page-h"><h1 class="h1">Proyek</h1><p class="page-intro">Enam proyek dari CV dan repositori publik LIinz27. Tiap tautan mengarah ke repositori publik; semua angka yang disebut ada di CV.</p></div>
  <div class="chips" role="group" aria-label="Saring proyek"><button type="button" class="chip" data-f="all" aria-pressed="true">Semua<span>6</span></button><button type="button" class="chip" data-f="infra" aria-pressed="false">Infra<span>2</span></button><button type="button" class="chip" data-f="web" aria-pressed="false">Web<span>2</span></button><button type="button" class="chip" data-f="tool" aria-pressed="false">Tool<span>2</span></button><button type="button" class="chip" data-f="app" aria-pressed="false">Aplikasi<span>2</span></button><span class="mono chips-n" aria-live="polite">6 dari 6</span></div>
  <article class="prj-full" data-slug="kedaiin" data-tags="app">
      <div><span class="mono">01</span><h2>Kedaiin POS</h2>
        <div class="meta"><span class="mono">2026</span><span class="mono">Pembuat produk POS</span></div>
        <p class="meta"><a class="prj-link" href="https://github.com/LIinz27/Kedaiin-release" rel="noopener">feed rilis Kedaiin-release</a></p></div>
      <div><ul class="long"><li>Aplikasi kasir (point of sale) untuk resto: aplikasi tablet pelayan dan PC kasir/pelayan, plus server di PC resto.</li><li>Pembaruan lewat feed publik update.json (versi, sha256, URL paket); resto tetap jalan penuh tanpa internet.</li><li>Kode aplikasi tidak dipublikasikan; repo Kedaiin-release hanya memuat feed dan paket rilis.</li></ul><div class="meta"><span class="mono">POS / Kedaiin-release</span></div></div>
    </article><article class="prj-full" data-slug="pc-monitor" data-tags="infra tool">
      <div><span class="mono">02</span><h2>PC Monitor</h2>
        <div class="meta"><span class="mono">2026</span><span class="mono">Pemantau PC &amp; server</span></div>
        <p class="meta"><a class="prj-link" href="https://github.com/LIinz27/pc-monitor" rel="noopener">repo pc-monitor</a></p></div>
      <div><ul class="long"><li>Ditulis dalam TypeScript dengan Next.js.</li></ul><div class="meta"><span class="mono">TypeScript</span></div></div>
    </article><article class="prj-full" data-slug="sceatt" data-tags="app">
      <div><span class="mono">03</span><h2>Sceatt</h2>
        <div class="meta"><span class="mono">2026</span><span class="mono">Aplikasi keuangan pribadi, Android</span></div>
        <p class="meta"><a class="prj-link" href="https://github.com/LIinz27/sceatt" rel="noopener">repo sceatt</a></p></div>
      <div><ul class="long"><li>Aplikasi Android pencatatan keuangan pribadi: dompet harian, kepemilikan emas UBS, dan simpanan berbunga.</li><li>Offline-first: data tinggal di SQLite HP; koneksi keluar hanya untuk mengambil harga emas.</li><li>Inti Rust (JNI) dengan antarmuka WebView; dibangun tanpa Gradle.</li></ul><div class="meta"><span class="mono">Rust / WebView</span></div></div>
    </article><article class="prj-full" data-slug="race-engineer" data-tags="tool">
      <div><span class="mono">04</span><h2>Race Engineer</h2>
        <div class="meta"><span class="mono">Tool Python</span></div>
        <p class="meta"><a class="prj-link" href="https://github.com/LIinz27/race-engineer" rel="noopener">repo race-engineer</a></p></div>
      <div><ul class="long"><li>Dashboard telemetri F1 real-time: data balapan langsung dengan tata letak yang terbaca sekilas.</li><li>Arsitektur client/server terpisah: tampilan dan pengumpul data bisa berjalan di mesin berbeda.</li><li>Mendukung F1 2023, 2024, dan 2025; berdasarkan proyek Pits n’ Giggles (kredit di README).</li></ul><div class="meta"><span class="mono">Python</span></div></div>
    </article><article class="prj-full" data-slug="code-turnitin" data-tags="web">
      <div><span class="mono">05</span><h2>Code-Turnitin</h2>
        <div class="meta"><span class="mono">2025-2026</span><span class="mono">Fullstack Developer, skripsi</span></div>
        <p class="meta"><a class="prj-link" href="https://github.com/LIinz27/Code-Turnitin" rel="noopener">repo Code-Turnitin</a></p></div>
      <div><ul class="long"><li>Sistem deteksi kemiripan source code dengan algoritma Winnowing dan Jaccard Similarity.</li><li>Backend Python/Flask dengan rolling hash Rabin-Karp; antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js).</li><li>Diuji pada 97 repositori (Java, JavaScript, Python), di bawah 10 ms per komparasi.</li></ul><div class="meta"><span class="mono">Python / Flask / Tailwind CSS / Alpine.js</span></div></div>
    </article><article class="prj-full" data-slug="portfolio" data-tags="web infra">
      <div><span class="mono">06</span><h2>Situs Portofolio (dasril.my.id)</h2>
        <div class="meta"><span class="mono">2026</span><span class="mono">Developer &amp; Infrastruktur</span></div>
        <p class="meta"><a class="prj-link" href="https://github.com/LIinz27/portfolio" rel="noopener">repo portfolio</a></p></div>
      <div><ul class="long"><li>Situs statis dwibahasa ID/EN terang (gading + kanvas WebGL medan cair): GSAP core, ScrollTrigger, dan SplitText di-vendor lokal di repo dan dibundel dengan esbuild (tools/build-vendor.sh); shader WebGL ditulis sendiri (~4 KB).</li><li>Di-host sendiri: nginx di VM Proxmox VE, diekspos lewat Cloudflare Tunnel (DNS apex/www di Cloudflare), unit systemd.</li><li>Tanpa port forward router; PDF CV dan sertifikat disajikan sebagai aset statis. Konten tetap terbaca penuh tanpa JS dan di bawah 768 px (gradien CSS menggantikan kanvas).</li></ul><div class="meta"><span class="mono">HTML / CSS / JS / GSAP / WebGL / esbuild / nginx / Cloudflare Tunnel</span></div></div>
    </article>
</div></div>
"""
BODY[("proyek", "en")] = """\
<div class="wrap">
  <div class="page-h"><h1 class="h1">Projects</h1><p class="page-intro">Six projects from the CV and LIinz27’s public repositories. Each link points to the project’s public repository; every number mentioned comes from the CV.</p></div>
  <div class="chips" role="group" aria-label="Filter projects"><button type="button" class="chip" data-f="all" aria-pressed="true">All<span>6</span></button><button type="button" class="chip" data-f="infra" aria-pressed="false">Infra<span>2</span></button><button type="button" class="chip" data-f="web" aria-pressed="false">Web<span>2</span></button><button type="button" class="chip" data-f="tool" aria-pressed="false">Tool<span>2</span></button><button type="button" class="chip" data-f="app" aria-pressed="false">App<span>2</span></button><span class="mono chips-n" aria-live="polite">6 of 6</span></div>
  <article class="prj-full" data-slug="kedaiin" data-tags="app">
      <div><span class="mono">01</span><h2>Kedaiin POS</h2>
        <div class="meta"><span class="mono">2026</span><span class="mono">POS product maker</span></div>
        <p class="meta"><a class="prj-link" href="https://github.com/LIinz27/Kedaiin-release" rel="noopener">Kedaiin-release feed</a></p></div>
      <div><ul class="long"><li>Point-of-sale app for restaurants: a waiter tablet app and a cashier/waiter PC app, plus a server on the restaurant PC.</li><li>Updates through the public update.json feed (version, sha256, package URL); the restaurant keeps running fully offline.</li><li>Application code is not published; the Kedaiin-release repo only carries the feed and release packages.</li></ul><div class="meta"><span class="mono">POS / Kedaiin-release</span></div></div>
    </article><article class="prj-full" data-slug="pc-monitor" data-tags="infra tool">
      <div><span class="mono">02</span><h2>PC Monitor</h2>
        <div class="meta"><span class="mono">2026</span><span class="mono">PC &amp; server monitor</span></div>
        <p class="meta"><a class="prj-link" href="https://github.com/LIinz27/pc-monitor" rel="noopener">pc-monitor repo</a></p></div>
      <div><ul class="long"><li>Written in TypeScript with Next.js.</li></ul><div class="meta"><span class="mono">TypeScript</span></div></div>
    </article><article class="prj-full" data-slug="sceatt" data-tags="app">
      <div><span class="mono">03</span><h2>Sceatt</h2>
        <div class="meta"><span class="mono">2026</span><span class="mono">Personal finance app, Android</span></div>
        <p class="meta"><a class="prj-link" href="https://github.com/LIinz27/sceatt" rel="noopener">sceatt repo</a></p></div>
      <div><ul class="long"><li>Personal finance Android app: daily wallets, UBS gold holdings, and interest-bearing savings.</li><li>Offline-first: data stays in on-device SQLite; the only outbound connection fetches gold prices.</li><li>Rust core (JNI) with a WebView interface; built without Gradle.</li></ul><div class="meta"><span class="mono">Rust / WebView</span></div></div>
    </article><article class="prj-full" data-slug="race-engineer" data-tags="tool">
      <div><span class="mono">04</span><h2>Race Engineer</h2>
        <div class="meta"><span class="mono">Python tool</span></div>
        <p class="meta"><a class="prj-link" href="https://github.com/LIinz27/race-engineer" rel="noopener">race-engineer repo</a></p></div>
      <div><ul class="long"><li>Real-time F1 telemetry dashboard: live race data in a layout readable at a glance.</li><li>Separate client/server architecture: display and data collector can run on different machines.</li><li>Supports F1 2023, 2024, and 2025; based on the Pits n’ Giggles project (credited in the README).</li></ul><div class="meta"><span class="mono">Python</span></div></div>
    </article><article class="prj-full" data-slug="code-turnitin" data-tags="web">
      <div><span class="mono">05</span><h2>Code-Turnitin</h2>
        <div class="meta"><span class="mono">2025-2026</span><span class="mono">Fullstack Developer, thesis</span></div>
        <p class="meta"><a class="prj-link" href="https://github.com/LIinz27/Code-Turnitin" rel="noopener">Code-Turnitin repo</a></p></div>
      <div><ul class="long"><li>Source-code similarity detection system using Winnowing and Jaccard similarity.</li><li>Python/Flask backend with Rabin-Karp rolling hash; two-column comparison interface (Tailwind CSS, Alpine.js).</li><li>Tested on 97 repositories (Java, JavaScript, Python), under 10 ms per comparison.</li></ul><div class="meta"><span class="mono">Python / Flask / Tailwind CSS / Alpine.js</span></div></div>
    </article><article class="prj-full" data-slug="portfolio" data-tags="web infra">
      <div><span class="mono">06</span><h2>Portfolio Site (dasril.my.id)</h2>
        <div class="meta"><span class="mono">2026</span><span class="mono">Developer &amp; Infrastructure</span></div>
        <p class="meta"><a class="prj-link" href="https://github.com/LIinz27/portfolio" rel="noopener">portfolio repo</a></p></div>
      <div><ul class="long"><li>Light bilingual ID/EN static site (ivory + WebGL liquid-field canvas): GSAP core, ScrollTrigger and SplitText vendored locally in the repo and bundled with esbuild (tools/build-vendor.sh); the WebGL shader is written in-house (~4 KB).</li><li>Self-hosted: nginx on a Proxmox VE VM, exposed through Cloudflare Tunnel (apex/www DNS on Cloudflare), systemd units.</li><li>No router port forwarding; the CV PDF and certificates are served as static assets. Content stays fully readable without JS and below 768 px (a CSS gradient replaces the canvas).</li></ul><div class="meta"><span class="mono">HTML / CSS / JS / GSAP / WebGL / esbuild / nginx / Cloudflare Tunnel</span></div></div>
    </article>
</div></div>
"""
BODY[("cv", "id")] = """\
<div class="wrap">
  <div class="cv-head"><div>
      <h1 class="h1" aria-label="Muhammad Dasril Asdar" style="font-size:clamp(2.5rem,6vw,4.6rem)">Muhammad<br>Dasril Asdar</h1>
      <p class="cv-role">Teknisi IT Support &amp; Jaringan · Web Developer</p></div>
    <a class="btn" href="/assets/cv/cv-dasril-2026-12.pdf" download>Unduh CV (PDF)</a></div></div>
  <section class="sec wrap" data-sec="cv-sum"><div class="sec-h"><h2 class="h2">Ringkasan profil</h2></div>
    <p class="lead" style="max-width:60ch">Teknisi IT Support &amp; Jaringan bersertifikat MTCNA: 100+ titik CCTV dan 20-40 kasus perbaikan PC di puluhan klien perusahaan dan retail. Terbiasa instalasi LAN/WLAN, troubleshooting hardware &amp; software Windows, serta on-call support mandiri. Menjalankan homelab sendiri (Proxmox VE, Linux server, nginx, Cloudflare Tunnel) dan mengembangkan aplikasi web serta Android. S1 Informatika (IPK 3.61).</p></section>
  <section class="sec wrap" data-sec="cv-skill">
  <div class="sec-h"><h2 class="h2">Keahlian</h2><span class="mono">4 grup</span><span class="mono skl-note" data-skl-note aria-live="polite"></span></div>
  <div class="skills"><div class="skill"><span class="skill-no">01</span><h3>IT Support &amp; Infrastruktur</h3><ul class="skill-list"><li><span class="mono">01.01</span><span>CCTV/NVR (100+ titik)</span></li><li><span class="mono">01.02</span><span>Jaringan LAN/WLAN &amp; penarikan kabel</span></li><li><span class="mono">01.03</span><span>Router MikroTik</span></li><li><span class="mono">01.04</span><span>Troubleshooting hardware &amp; perakitan PC</span></li><li><span class="mono">01.05</span><span>Instalasi Windows</span></li><li><span class="mono">01.06</span><span>On-call support</span></li></ul></div><div class="skill"><span class="skill-no">02</span><h3>Server &amp; Jaringan</h3><ul class="skill-list"><li><span class="mono">02.01</span><span>Proxmox VE (VM)</span></li><li><span class="mono">02.02</span><span>Linux server (Ubuntu/Debian)</span></li><li><span class="mono">02.03</span><span>Homelab (self-hosting)</span></li><li><span class="mono">02.04</span><span>AI (LLM &amp; agent workflow)</span></li></ul></div><div class="skill"><span class="skill-no">03</span><h3>Pemrograman &amp; Web</h3><ul class="skill-list"><li><span class="mono">03.01</span><span>JavaScript</span></li><li><span class="mono">03.02</span><span>Python</span></li><li><span class="mono">03.03</span><span>PHP (Laravel)</span></li><li><span class="mono">03.04</span><span>Rust</span></li><li><span class="mono">03.05</span><span>HTML5 &amp; CSS3 (Tailwind CSS)</span></li><li><span class="mono">03.06</span><span>Alpine.js</span></li></ul></div><div class="skill"><span class="skill-no">04</span><h3>Database &amp; Tools</h3><ul class="skill-list"><li><span class="mono">04.01</span><span>MySQL</span></li><li><span class="mono">04.02</span><span>SQLite</span></li><li><span class="mono">04.03</span><span>Git/GitHub</span></li></ul></div></div>
</section>
  <section class="sec wrap" data-sec="cv-exp">
  <div class="sec-h"><h2 class="h2">Pengalaman kerja</h2><span class="mono">2 tempat</span></div>
  <div class="jobs"><div class="job">
      <div><h3>Prima Karya</h3><span class="mono">sejak Desember 2025, Makassar</span></div>
      <div><p class="job-role">Teknisi IT Support &amp; Jaringan</p><ul><li>Memasang dan mengonfigurasi lebih dari 100 titik CCTV (kamera, NVR, jalur jaringan) untuk puluhan klien perusahaan dan retail.</li><li>Menyelesaikan 20-40 kasus perbaikan PC di lokasi klien (hardware, software, konektivitas).</li><li>Membangun jaringan LAN/WLAN klien, instalasi Windows, dan pembaruan aplikasi pendukung.</li></ul></div>
    </div><div class="job">
      <div><h3>PT Sinar Galesong Pratama</h3><span class="mono">Oktober 2024 sampai Desember 2024, Makassar</span></div>
      <div><p class="job-role">Web Developer &amp; IT Support Intern</p><ul><li>Mengembangkan website portofolio berbasis PHP Laravel untuk operasional tim sales.</li><li>Menangani IT support harian karyawan (hardware &amp; software) serta mengelola kode dengan Git/GitHub.</li></ul></div>
    </div></div>
</section>
  <section class="sec wrap" data-sec="cv-proj"><div class="sec-h"><h2 class="h2">Proyek</h2></div>
    <div class="certs"><article class="cvcard"><h3>Kedaiin: POS F&amp;B Offline (PWA)</h3><p class="role">Fullstack Developer, Proyek Pribadi</p>
      <p>Mengembangkan POS kafe/rumah makan offline-first (PWA): server lokal Node.js/Fastify + SQLite, React 19 + Vite; peran kasir/pelayan/admin, split bill, struk &amp; KOT ESC/POS, stok/HPP, laporan + CSV.</p><p class="num">Terverifikasi 1.354 test server lulus; rilis terakhir 1.3.2.</p><p class="num"><a href="https://github.com/LIinz27/Kedaiin-release" rel="noopener">github/LIinz27/Kedaiin-release</a></p></article><article class="cvcard"><h3>Sceatt: Aplikasi Keuangan Android</h3><p class="role">Android Developer, Proyek Pribadi</p>
      <p>Membangun aplikasi keuangan pribadi offline-first (SQLite): dompet multi-akun, kepemilikan emas, simpanan berbunga, anggaran, dan usulan transaksi dari notifikasi mutasi bank/e-wallet.</p><p class="num">Core Rust (JNI) + UI WebView (HTML/CSS/JS) + shell Java; 111 test Rust, 1.048 test UI lulus; APK 2,5 MB.</p><p class="num"><a href="https://github.com/LIinz27/sceatt" rel="noopener">github/LIinz27/sceatt</a></p></article><article class="cvcard"><h3>Code-Turnitin: Detektor Kemiripan Kode</h3><p class="role">Fullstack Developer, Skripsi</p>
      <p>Membangun sistem deteksi kemiripan source code (Winnowing + Jaccard Similarity): backend Python dengan rolling hash Rabin-Karp, antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js).</p><p class="num">Menguji pada 97 repositori (Java, JavaScript, Python), di bawah 10 ms per komparasi.</p><p class="num"><a href="https://github.com/LIinz27/Code-Turnitin" rel="noopener">github/LIinz27/Code-Turnitin</a></p></article><article class="cvcard"><h3>Situs Portofolio &amp; Hosting Homelab (dasril.my.id)</h3><p class="role">Developer &amp; Infrastruktur</p>
      <p>Membangun situs statis dwibahasa ID/EN terang (gading + kanvas WebGL medan cair) dengan GSAP/ScrollTrigger/SplitText (library di-vendor lokal, build esbuild), serta hosting sendiri: VM Linux (Ubuntu) + nginx + Cloudflare Tunnel, DNS apex/www di Cloudflare, unit systemd.</p><p class="num"><a href="https://github.com/LIinz27/portfolio" rel="noopener">github/LIinz27/portfolio</a></p></article></div></section>
  <section class="sec wrap" data-sec="cv-cert">
  <div class="sec-h"><h2 class="h2">Sertifikasi &amp; pendidikan</h2><span class="mono">6 PDF</span></div>
  <div class="certs"><div class="cert"><h3>MTCNA</h3><p>MikroTik Certified Network Associate. No. 2602NA6309 (Februari 2026 sampai Februari 2029).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/mtcna.pdf" rel="noopener">Lihat sertifikat (PDF)</a></div></div><div class="cert"><h3>EF SET Certificate</h3><p>English C1 Advanced, skor 66/100 (2022).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/ef-set-c1-advanced.pdf" rel="noopener">Lihat sertifikat (PDF)</a></div></div><div class="cert"><h3>Oracle Academy</h3><p>Java Foundations (2022) dan Database Programming with SQL (2023).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/oracle-java-foundations.pdf" rel="noopener">Lihat: Java Foundations</a><a class="lnk" href="/assets/sertifikat/oracle-database-sql.pdf" rel="noopener">Lihat: Database SQL</a></div></div><div class="cert"><h3>Digitalent VSGA</h3><p>Junior Web Administrator, Kominfo/BBP3SDM Makassar (2024, 24 jam pelatihan).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/vsga-junior-web-administrator.pdf" rel="noopener">Lihat sertifikat (PDF)</a></div></div><div class="cert"><h3>Prokerna</h3><p>Pelatihan Pemrograman Python Tingkat Dasar (2023, predikat Sangat Baik).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/prokerna-python-dasar.pdf" rel="noopener">Lihat sertifikat (PDF)</a></div></div></div>
</section>
  <section class="sec wrap" data-sec="cv-edu"><div class="two">
    <div><div class="sec-h"><h2 class="h2">pendidikan</h2></div><div class="edu-row"><h3>Universitas Muhammadiyah Makassar</h3><p>Sarjana Teknik (S1), Teknik Informatika IPK 3.61, lulus Januari 2026.</p></div><div class="edu-row"><h3>SMK Muhammadiyah 2 Bontoala, Makassar</h3><p> 2020.</p></div></div>
    <div><div class="sec-h"><h2 class="h2">bahasa</h2></div><div class="edu-row"><h3>Indonesia</h3><p>penutur asli</p></div><div class="edu-row"><h3>Inggris</h3><p>C1 Advanced (EF SET 66/100, sertifikat 2022)</p></div></div>
  </div></section>
  <section class="sec wrap" data-sec="cv-kontak">
  <div class="cbox">
    <div><h2 class="h2">Mari bicara.</h2>
      <a class="mail" href="mailto:dasril.hasdar27@gmail.com">dasril.hasdar27@gmail.com</a></div>
    <div class="cbox-acts">
      <button type="button" class="btn btn-ghost copy" data-copy="dasril.hasdar27@gmail.com" data-msg="Email disalin: dasril.hasdar27@gmail.com">Salin email</button>
      <a class="btn" href="/assets/cv/cv-dasril-2026-12.pdf" download>Unduh CV (PDF)</a>
      <a class="lnk" href="https://github.com/LIinz27" rel="noopener">github · LIinz27</a>
    </div>
  </div>
</section></div>
"""
BODY[("cv", "en")] = """\
<div class="wrap">
  <div class="cv-head"><div>
      <h1 class="h1" aria-label="Muhammad Dasril Asdar" style="font-size:clamp(2.5rem,6vw,4.6rem)">Muhammad<br>Dasril Asdar</h1>
      <p class="cv-role">IT Support &amp; Network Technician · Web Developer</p></div>
    <a class="btn" href="/assets/cv/cv-dasril-2026-12.pdf" download>Download CV (PDF)</a></div></div>
  <section class="sec wrap" data-sec="cv-sum"><div class="sec-h"><h2 class="h2">Profile summary</h2></div>
    <p class="lead" style="max-width:60ch">MTCNA-certified IT support &amp; network technician: 100+ CCTV endpoints and 20-40 PC repair cases for dozens of corporate and retail clients. Experienced in LAN/WLAN installation, Windows hardware &amp; software troubleshooting, and independent on-call support. Runs a personal homelab (Proxmox VE, Linux servers, nginx, Cloudflare Tunnel) and builds web and Android applications. Bachelor of Informatics (GPA 3.61).</p></section>
  <section class="sec wrap" data-sec="cv-skill">
  <div class="sec-h"><h2 class="h2">Skills</h2><span class="mono">4 groups</span><span class="mono skl-note" data-skl-note aria-live="polite"></span></div>
  <div class="skills"><div class="skill"><span class="skill-no">01</span><h3>IT support &amp; infrastructure</h3><ul class="skill-list"><li><span class="mono">01.01</span><span>CCTV/NVR (100+ endpoints)</span></li><li><span class="mono">01.02</span><span>LAN/WLAN networking &amp; cabling</span></li><li><span class="mono">01.03</span><span>MikroTik routers</span></li><li><span class="mono">01.04</span><span>Hardware troubleshooting &amp; PC assembly</span></li><li><span class="mono">01.05</span><span>Windows installation</span></li><li><span class="mono">01.06</span><span>On-call support</span></li></ul></div><div class="skill"><span class="skill-no">02</span><h3>Servers &amp; networking</h3><ul class="skill-list"><li><span class="mono">02.01</span><span>Proxmox VE (VMs)</span></li><li><span class="mono">02.02</span><span>Linux servers (Ubuntu/Debian)</span></li><li><span class="mono">02.03</span><span>Homelab (self-hosting)</span></li><li><span class="mono">02.04</span><span>AI (LLM &amp; agent workflow)</span></li></ul></div><div class="skill"><span class="skill-no">03</span><h3>Programming &amp; web</h3><ul class="skill-list"><li><span class="mono">03.01</span><span>JavaScript</span></li><li><span class="mono">03.02</span><span>Python</span></li><li><span class="mono">03.03</span><span>PHP (Laravel)</span></li><li><span class="mono">03.04</span><span>Rust</span></li><li><span class="mono">03.05</span><span>HTML5 &amp; CSS3 (Tailwind CSS)</span></li><li><span class="mono">03.06</span><span>Alpine.js</span></li></ul></div><div class="skill"><span class="skill-no">04</span><h3>Databases &amp; tools</h3><ul class="skill-list"><li><span class="mono">04.01</span><span>MySQL</span></li><li><span class="mono">04.02</span><span>SQLite</span></li><li><span class="mono">04.03</span><span>Git/GitHub</span></li></ul></div></div>
</section>
  <section class="sec wrap" data-sec="cv-exp">
  <div class="sec-h"><h2 class="h2">Work experience</h2><span class="mono">2 places</span></div>
  <div class="jobs"><div class="job">
      <div><h3>Prima Karya</h3><span class="mono">since December 2025, Makassar</span></div>
      <div><p class="job-role">IT support &amp; network technician</p><ul><li>Installed and configured 100+ CCTV endpoints (cameras, NVR, network cabling) for dozens of corporate and retail clients.</li><li>Resolved 20-40 PC repair cases at client sites (hardware, software, connectivity).</li><li>Built client LAN/WLAN networks, installed Windows, and updated supporting applications.</li></ul></div>
    </div><div class="job">
      <div><h3>PT Sinar Galesong Pratama</h3><span class="mono">October 2024 to December 2024, Makassar</span></div>
      <div><p class="job-role">Web developer &amp; IT support intern</p><ul><li>Developed a PHP Laravel portfolio website for the sales team operations.</li><li>Handled daily employee IT support (hardware &amp; software) and managed code with Git/GitHub.</li></ul></div>
    </div></div>
</section>
  <section class="sec wrap" data-sec="cv-proj"><div class="sec-h"><h2 class="h2">Projects</h2></div>
    <div class="certs"><article class="cvcard"><h3>Kedaiin: Offline F&amp;B POS (PWA)</h3><p class="role">Fullstack Developer, Personal Project</p>
      <p>Built an offline-first cafe/restaurant POS (PWA): local Node.js/Fastify + SQLite server, React 19 + Vite; cashier/waiter/admin roles, split bill, ESC/POS receipts &amp; KOT, stock/COGS, reports + CSV.</p><p class="num">Verified 1,354 server tests passing; latest release 1.3.2.</p><p class="num"><a href="https://github.com/LIinz27/Kedaiin-release" rel="noopener">github/LIinz27/Kedaiin-release</a></p></article><article class="cvcard"><h3>Sceatt: Android Finance App</h3><p class="role">Android Developer, Personal Project</p>
      <p>Built an offline-first personal finance app (SQLite): multi-account wallets, gold holdings, interest-bearing savings, budgets, and transaction suggestions from bank/e-wallet mutation notifications.</p><p class="num">Rust core (JNI) + WebView UI (HTML/CSS/JS) + Java shell; 111 Rust tests, 1,048 UI tests passing; 2.5 MB APK.</p><p class="num"><a href="https://github.com/LIinz27/sceatt" rel="noopener">github/LIinz27/sceatt</a></p></article><article class="cvcard"><h3>Code-Turnitin: Code Similarity Detector</h3><p class="role">Fullstack Developer, Thesis</p>
      <p>Built a source-code similarity detection system (Winnowing + Jaccard similarity): Python backend with Rabin-Karp rolling hash, two-column comparison interface (Tailwind CSS, Alpine.js).</p><p class="num">Tested on 97 repositories (Java, JavaScript, Python), under 10 ms per comparison.</p><p class="num"><a href="https://github.com/LIinz27/Code-Turnitin" rel="noopener">github/LIinz27/Code-Turnitin</a></p></article><article class="cvcard"><h3>Portfolio Site &amp; Homelab Hosting (dasril.my.id)</h3><p class="role">Developer &amp; Infrastructure</p>
      <p>Built a light bilingual ID/EN static site (ivory + WebGL liquid-field canvas) with GSAP/ScrollTrigger/SplitText (libraries vendored locally with an esbuild build step), and self-hosting: Linux VM (Ubuntu) + nginx + Cloudflare Tunnel, apex/www DNS on Cloudflare, systemd units.</p><p class="num"><a href="https://github.com/LIinz27/portfolio" rel="noopener">github/LIinz27/portfolio</a></p></article></div></section>
  <section class="sec wrap" data-sec="cv-cert">
  <div class="sec-h"><h2 class="h2">Certifications &amp; education</h2><span class="mono">6 PDF</span></div>
  <div class="certs"><div class="cert"><h3>MTCNA</h3><p>MikroTik Certified Network Associate. No. 2602NA6309 (February 2026 to February 2029).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/mtcna.pdf" rel="noopener">View certificate (PDF)</a></div></div><div class="cert"><h3>EF SET Certificate</h3><p>English C1 Advanced, score 66/100 (2022).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/ef-set-c1-advanced.pdf" rel="noopener">View certificate (PDF)</a></div></div><div class="cert"><h3>Oracle Academy</h3><p>Java Foundations (2022) and Database Programming with SQL (2023).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/oracle-java-foundations.pdf" rel="noopener">View: Java Foundations</a><a class="lnk" href="/assets/sertifikat/oracle-database-sql.pdf" rel="noopener">View: Database SQL</a></div></div><div class="cert"><h3>Digitalent VSGA</h3><p>Junior Web Administrator, Kominfo/BBP3SDM Makassar (2024, 24 training hours).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/vsga-junior-web-administrator.pdf" rel="noopener">View certificate (PDF)</a></div></div><div class="cert"><h3>Prokerna</h3><p>Python Programming Basics training (2023, grade Excellent).</p><div class="cert-links"><a class="lnk" href="/assets/sertifikat/prokerna-python-dasar.pdf" rel="noopener">View certificate (PDF)</a></div></div></div>
</section>
  <section class="sec wrap" data-sec="cv-edu"><div class="two">
    <div><div class="sec-h"><h2 class="h2">education</h2></div><div class="edu-row"><h3>Universitas Muhammadiyah Makassar</h3><p>Bachelor of Engineering (S1), Informatics GPA 3.61, graduated January 2026.</p></div><div class="edu-row"><h3>SMK Muhammadiyah 2 Bontoala, Makassar</h3><p> 2020.</p></div></div>
    <div><div class="sec-h"><h2 class="h2">languages</h2></div><div class="edu-row"><h3>Indonesian</h3><p>native speaker</p></div><div class="edu-row"><h3>English</h3><p>C1 Advanced (EF SET 66/100, certificate 2022)</p></div></div>
  </div></section>
  <section class="sec wrap" data-sec="cv-kontak">
  <div class="cbox">
    <div><h2 class="h2">Let’s talk.</h2>
      <a class="mail" href="mailto:dasril.hasdar27@gmail.com">dasril.hasdar27@gmail.com</a></div>
    <div class="cbox-acts">
      <button type="button" class="btn btn-ghost copy" data-copy="dasril.hasdar27@gmail.com" data-msg="Email copied: dasril.hasdar27@gmail.com">Copy email</button>
      <a class="btn" href="/assets/cv/cv-dasril-2026-12.pdf" download>Download CV (PDF)</a>
      <a class="lnk" href="https://github.com/LIinz27" rel="noopener">github · LIinz27</a>
    </div>
  </div>
</section></div>
"""

# ---------- error: teks per kode (ID + EN) ----------
ERR = {
 "403": {"en": "Forbidden",
         "id": {"title": "Firewall menolak permintaan ini.", "p": "Alamat ini ada, tetapi akses ke sana ditutup untukmu.", "end": "ditahan di gerbang"},
         "en_": {"title": "The firewall refused this request.", "p": "This address exists, but access to it is closed to you.", "end": "held at the gate"}},
 "404": {"en": "Not Found",
         "id": {"title": "Tidak ada rute ke alamat ini.", "p": "Alamat yang kamu buka tidak ada di situs ini. Rute berhenti di hop keempat, tanpa balasan.", "end": "berhenti di hop 4"},
         "en_": {"title": "There is no route to this address.", "p": "The address you opened does not exist on this site. The route stops at hop four, with no reply.", "end": "stops at hop 4"}},
 "410": {"en": "Gone",
         "id": {"title": "Alamat ini sudah dihapus.", "p": "Halaman pernah ada di sini dan sudah tidak dipakai lagi.", "end": "node dimatikan"},
         "en_": {"title": "This address has been removed.", "p": "A page once lived here and is no longer served.", "end": "node decommissioned"}},
 "500": {"en": "Internal Server Error",
         "id": {"title": "Proses gagal di server.", "p": "Permintaanmu sampai, tetapi server gagal menyelesaikannya.", "end": "paket berbalik"},
         "en_": {"title": "The process failed on the server.", "p": "Your request arrived, but the server failed to complete it.", "end": "packet returned"}},
 "502": {"en": "Bad Gateway",
         "id": {"title": "Gateway tidak mendapat jawaban dari hulu.", "p": "Server di depan sana tidak mendapat balasan dari server di belakangnya.", "end": "hulu diam"},
         "en_": {"title": "The gateway got no answer from upstream.", "p": "The server in front received no reply from the server behind it.", "end": "upstream silent"}},
 "503": {"en": "Service Unavailable",
         "id": {"title": "Layanan sedang tidak tersedia.", "p": "Situs sedang dirawat atau kelebihan beban. Coba lagi sebentar lagi.", "end": "menunggu maintenance"},
         "en_": {"title": "The service is unavailable right now.", "p": "The site is under maintenance or overloaded. Try again shortly.", "end": "waiting for maintenance"}},
}
ERROR_CODES = ["403", "404", "410", "500", "502", "503"]

ERR_UI = {
 "id": {
  "home": "Kembali ke beranda", "cv": "CV", "proyek": "Proyek", "other": "English",
  "sheet": "Rute paket di jaringan", "replay": "Putar ulang",
  "trace": "Traceroute lima hop: peramban, edge Cloudflare, tunnel cloudflared, nginx VM101, berkas statis",
  "hops": ["peramban", "edge Cloudflare", "tunnel cloudflared", "nginx (VM101)", "berkas statis"],
  "tip": "klik hop untuk label",
  "note": "Hop yang dilewati menyala teal; hop tempat rute berhenti menyala amber. Medan cair di belakang tetap membeku di satu titik per kode; tombol Putar ulang mengulang perjalanan paket dari hop 1.",
 },
 "en": {
  "home": "Back to home", "cv": "CV", "proyek": "Projects", "other": "Bahasa Indonesia",
  "sheet": "Packet route across the network", "replay": "Replay",
  "trace": "Five-hop traceroute: browser, Cloudflare edge, cloudflared tunnel, nginx VM101, static file",
  "hops": ["browser", "Cloudflare edge", "cloudflared tunnel", "nginx (VM101)", "static file"],
  "tip": "click a hop for its label",
  "note": "Passed hops light up teal; the hop where the route stops lights up amber. The liquid field behind stays frozen at one point per code; Replay restarts the packet from hop 1.",
 },
}
ERR_NAV = {
 "id": [("/#keahlian", "keahlian"), ("/#pengalaman", "pengalaman"), ("/cv/", "cv"), ("/proyek/", "proyek"), ("/#sertifikasi", "sertifikasi"), ("/#kontak", "kontak")],
 "en": [("/en/#keahlian", "keahlian"), ("/en/#pengalaman", "pengalaman"), ("/en/cv/", "cv"), ("/en/projects/", "proyek"), ("/en/#sertifikasi", "sertifikasi"), ("/en/#kontak", "kontak")],
}


def t(s):
    return html.escape(str(s), quote=False)


def a(s):
    return html.escape(str(s), quote=True)


def page_url(view, lang):
    return {"home": {"id": "/", "en": "/en/"}, "proyek": {"id": "/proyek/", "en": "/en/projects/"},
            "cv": {"id": "/cv/", "en": "/en/cv/"}}[view][lang]


def fl_loader():
    """Muat fl.js hanya bila shader benar-benar akan jalan (layar >=768 px, pointer fine, bukan reduced-motion)."""
    return (
        '<script>if(matchMedia("(min-width:768px) and (pointer:fine) and (hover:hover)").matches'
        '&&!matchMedia("(prefers-reduced-motion: reduce)").matches){'
        'var s=document.createElement("script");s.src="%s";document.head.appendChild(s)}'
        'else{document.documentElement.classList.add("no-gl")}</script>' % asset("assets/js/fl.js")
    )


def head(lang, view, title, desc, pair, path):
    alt = {"id": "id_ID", "en": "en_US"}[lang]
    alt2 = {"id": "en_US", "en": "id_ID"}[lang]
    out = [
        "<!doctype html>",
        '<html lang="%s" data-page="%s" data-v="%s" data-l="%s">' % (lang, view, view, lang),
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>%s</title>" % t(title),
        '<meta name="description" content="%s">' % a(desc),
        '<meta name="color-scheme" content="light">',
        '<link rel="canonical" href="%s%s">' % (ORIGIN, path),
        '<link rel="alternate" hreflang="id" href="%s%s">' % (ORIGIN, pair[0]),
        '<link rel="alternate" hreflang="en" href="%s%s">' % (ORIGIN, pair[1]),
        '<link rel="alternate" hreflang="x-default" href="%s%s">' % (ORIGIN, pair[0]),
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Muhammad Dasril Asdar">',
        '<meta property="og:title" content="%s">' % a(title),
        '<meta property="og:description" content="%s">' % a(desc),
        '<meta property="og:locale" content="%s">' % alt,
        '<meta property="og:locale:alternate" content="%s">' % alt2,
        '<meta property="og:url" content="%s%s">' % (ORIGIN, path),
        '<link rel="preload" href="/assets/fonts/space-grotesk-var.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="preload" href="/assets/fonts/ibm-plex-mono-500.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">',
        '<link rel="stylesheet" href="%s">' % asset("assets/css/site.css"),
        '<script src="%s" defer></script>' % asset("assets/vendor/gsap.min.js"),
        '<script src="%s" defer></script>' % asset("assets/vendor/ScrollTrigger.min.js"),
        '<script src="%s" defer></script>' % asset("assets/vendor/SplitText.min.js"),
        '<script src="%s" defer></script>' % asset("assets/js/site.js"),
        "</head>",
    ]
    return "\n".join(out)


def header(lang, view):
    u = UI[lang]
    home = page_url("home", lang)
    apt = "" if view == "home" else home
    items = [
        (apt + "#keahlian", True, False),
        (apt + "#pengalaman", True, False),
        (page_url("cv", lang), False, view == "cv"),
        (page_url("proyek", lang), False, view == "proyek"),
        (apt + "#sertifikasi", True, False),
        (apt + "#kontak", True, False),
    ]
    links = []
    for i, (href, is_anchor, cur) in enumerate(items):
        # data-anchor = "#seksi" (dipakai scrollspy di beranda)
        attrs = ' data-anchor="#%s"' % href.rsplit("#", 1)[1] if is_anchor else ""
        cur_attr = ' aria-current="page"' if cur else ""
        links.append('<a href="%s"%s%s>%s</a>' % (a(href), attrs, cur_attr, t(u["nav"][i])))
    id_href, en_href = page_url(view, "id"), page_url(view, "en")
    return (
        '<header class="top">\n  <div class="wrap top-in">\n'
        '    <a class="brand" href="%s"><b>MDA</b><span>Dasril Asdar</span></a>\n'
        '    <nav class="nav" aria-label="%s">\n      %s\n    </nav>\n'
        '    <button type="button" class="cmdk-btn" data-open-palette aria-haspopup="dialog">%s <kbd>Ctrl K</kbd></button>\n'
        '    <div class="lang" role="group" aria-label="%s">'
        '<a href="%s" hreflang="id" lang="id"%s>ID</a>'
        '<a href="%s" hreflang="en" lang="en"%s>EN</a></div>\n'
        '  </div>\n</header>'
        % (a(home), a(u["navLabel"]), "\n      ".join(links), t(u["cari"]), a(u["langLabel"]),
           a(id_href), ' aria-current="true"' if lang == "id" else "",
           a(en_href), ' aria-current="true"' if lang == "en" else "")
    )


def overlay(lang):
    u = UI[lang]
    return (
        '<div class="ov" id="pal" hidden>\n'
        '  <div class="ov-panel pal" role="dialog" aria-modal="true" aria-label="%s">\n'
        '    <div class="pal-in">\n'
        '      <span class="mono" aria-hidden="true">⌘K</span>\n'
        '      <input id="pal-q" type="text" role="combobox" aria-expanded="true" aria-controls="pal-list" aria-autocomplete="list" aria-activedescendant="" autocomplete="off" spellcheck="false" placeholder="%s">\n'
        '      <kbd class="mono" aria-hidden="true">Esc</kbd>\n'
        '    </div>\n'
        '    <ul class="pal-list" id="pal-list" role="listbox" aria-label="%s"></ul>\n'
        '    <p class="pal-empty" id="pal-empty" hidden></p>\n'
        '    <div class="pal-foot" aria-hidden="true"><span>%s</span><span>%s</span><span>%s</span></div>\n'
        '  </div>\n'
        '</div>\n'
        '<div class="ov" id="dlg" hidden>\n'
        '  <div class="ov-panel dlg" role="dialog" aria-modal="true" aria-labelledby="dlg-t" aria-describedby="dlg-meta">\n'
        '    <div class="dlg-h">\n'
        '      <div><h2 id="dlg-t"></h2><span class="mono" id="dlg-meta"></span></div>\n'
        '      <button type="button" class="dlg-x" data-close aria-label="%s">✕</button>\n'
        '    </div>\n'
        '    <div class="dlg-b" id="dlg-b"></div>\n'
        '  </div>\n'
        '</div>\n'
        '<div class="toast" id="toast" role="status" aria-live="polite" aria-atomic="true"></div>\n'
        '<div id="cur" aria-hidden="true"></div>\n'
        '<span class="sr" id="skl-note-live" aria-live="polite"></span>'
        % (a(u["palLabel"]), a(u["palPh"]), a(u["palList"]), t(u["palFoot"][0]), t(u["palFoot"][1]), t(u["palFoot"][2]), a(u["close"]))
    )


SEC_RE = re.compile(r'<section class="sec wrap" data-sec="([a-z-]+)">')


def body_html(view, lang):
    """Isi .page + id anchor per seksi (data-sec="x" -> id="x") supaya /#x bekerja tanpa JS."""
    b = BODY[(view, lang)]
    b, n = SEC_RE.subn(lambda m: '<section class="sec wrap" id="%s" data-sec="%s">' % (m.group(1), m.group(1)), b)
    assert n == {"home": 8, "proyek": 0, "cv": 7}[view], (view, lang, n)
    assert '<section class="sec wrap" id=' not in BODY[(view, lang)]
    return b


def page_doc(path, lang, view, title, desc, pair, cur_path):
    u = UI[lang]
    return "\n".join([
        head(lang, view, title, desc, pair, cur_path),
        "<body>",
        '<canvas id="fl" aria-hidden="true"></canvas>',
        fl_loader(),
        '<div id="rp" aria-hidden="true"></div>',
        '<a class="skip" href="#main">%s</a>' % t(u["skip"]),
        header(lang, view),
        '<main id="main" tabindex="-1">',
        '<div class="page" data-v="%s" data-l="%s">%s</div>' % (view, lang, body_html(view, lang)),
        "</main>",
        '<footer class="foot"><div class="wrap foot-in"><span>%s</span></div></footer>' % t(COPYRIGHT),
        overlay(lang),
        "</body>",
        "</html>",
        "",
    ])


# ---------- halaman error: satu berkas per kode, dua bahasa (ID default) ----------

def err_header(lang):
    u = UI[lang]
    home = page_url("home", lang)
    links = "".join('<a href="%s">%s</a>' % (a(h), t(u["nav"][i])) for i, (h, _n) in enumerate(ERR_NAV[lang]))
    return (
        '<div class="l-%s"><header class="top">\n  <div class="wrap top-in">\n'
        '    <a class="brand" href="%s"><b>MDA</b><span>Dasril Asdar</span></a>\n'
        '    <nav class="nav" aria-label="%s">%s</nav>\n'
        '    <div class="lang" role="group" aria-label="%s">'
        '<button type="button" data-lang="id" aria-pressed="%s" lang="id">ID</button>'
        '<button type="button" data-lang="en" aria-pressed="%s" lang="en">EN</button></div>\n'
        '  </div>\n</header></div>'
        % (lang, a(home), a(u["navLabel"]), links, a(u["langLabel"]),
           "true" if lang == "id" else "false", "true" if lang == "en" else "false")
    )


def err_acts(lang, code):
    e = ERR[code]
    ui = ERR_UI[lang]
    if lang == "id":
        home, cv, prj, other, other_label = "/", "/cv/", "/proyek/", "/en/", ui["other"]
        other_hreflang = ' hreflang="en"'
    else:
        home, cv, prj, other, other_label = "/en/", "/en/cv/", "/en/projects/", "/", ui["other"]
        other_hreflang = ' hreflang="id"'
    return (
        '<div class="err-acts l-%s">'
        '<a class="btn" href="%s">%s</a>'
        '<a class="lnk" href="%s">%s</a>'
        '<a class="lnk" href="%s">%s</a>'
        '<a class="lnk" href="%s"%s>%s</a>'
        '</div>'
        % (lang, home, t(ui["home"]), cv, t(ui["cv"]), prj, t(ui["proyek"]), other, other_hreflang, t(other_label))
    )


def err_sheet(lang, code):
    ui = ERR_UI[lang]
    e = ERR[code]
    end = e["id"]["end"] if lang == "id" else e["en_"]["end"]
    hops = "".join(
        '<li><button type="button" class="hop" data-hop="%d"><span class="dot">%d</span><span class="hn">%s</span></button></li>'
        % (i + 1, i + 1, t(h)) for i, h in enumerate(ui["hops"]))
    return (
        '<div class="err-sheet l-%s">\n'
        '        <div class="tr-head"><h2>%s</h2><button type="button" class="tr-replay" data-replay>%s</button></div>\n'
        '        <ol class="trace" aria-label="%s">\n          %s\n        </ol>\n'
        '        <p class="tr-tip mono" role="status" aria-live="polite">%s</p>\n'
        '        <p class="end">%s</p>\n'
        '        <p class="tr-note">%s</p>\n'
        '      </div>'
        % (lang, t(ui["sheet"]), t(ui["replay"]), a(ui["trace"]), hops, t(ui["tip"]), t(end), t(ui["note"]))
    )


def error_doc(code):
    e = ERR[code]
    title = "%s %s · Muhammad Dasril Asdar" % (code, e["en"])
    desc = "Halaman error %s — Muhammad Dasril Asdar." % code
    head_lines = [
        "<!doctype html>",
        '<html lang="id" data-lang="id" data-code="%s" data-title-id="%s" data-title-en="%s">' % (code, a(title), a(title)),
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>%s</title>" % t(title),
        '<meta name="description" content="%s">' % a(desc),
        '<meta name="robots" content="noindex">',
        '<meta name="color-scheme" content="light">',
        '<link rel="preload" href="/assets/fonts/space-grotesk-var.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="preload" href="/assets/fonts/ibm-plex-mono-500.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">',
        '<link rel="stylesheet" href="%s">' % asset("assets/css/site.css"),
        '<script src="%s" defer></script>' % asset("assets/js/err.js"),
        "</head>",
    ]
    body = [
        "<body>",
        '<canvas id="fl" aria-hidden="true"></canvas>',
        fl_loader(),
        '<a class="skip" href="#err"><span class="l-id">%s</span><span class="l-en">%s</span></a>' % (t(UI["id"]["skip"]), t(UI["en"]["skip"])),
        err_header("id"),
        err_header("en"),
        '<main id="err" tabindex="-1">',
        '  <div class="wrap err">',
        "    <div>",
        '      <p class="err-status">%s · %s</p>' % (t(code), t(e["en"])),
        '      <p class="err-code" aria-hidden="true">%s</p>' % t(code),
        '      <h1 class="err-title"><span class="l-id">%s</span><span class="l-en">%s</span></h1>' % (t(e["id"]["title"]), t(e["en_"]["title"])),
        '      <p class="err-p"><span class="l-id">%s</span><span class="l-en">%s</span></p>' % (t(e["id"]["p"]), t(e["en_"]["p"])),
        "      " + err_acts("id", code),
        "      " + err_acts("en", code),
        "    </div>",
        "    <div>",
        "      " + err_sheet("id", code),
        "      " + err_sheet("en", code),
        "    </div>",
        "  </div>",
        "</main>",
        '<footer class="foot"><div class="wrap foot-in"><span>%s</span></div></footer>' % t(COPYRIGHT),
        "</body>",
        "</html>",
        "",
    ]
    return "\n".join(head_lines + body)


def main():
    for path, lang, view, title, desc, pair, cur in PAGES:
        out = ROOT / path
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page_doc(path, lang, view, title, desc, pair, cur), encoding="utf-8")
        print("tulis", path)
    for code in ERROR_CODES:
        out = ROOT / ("%s.html" % code)
        out.write_text(error_doc(code), encoding="utf-8")
        print("tulis", out.name)


if __name__ == "__main__":
    main()
