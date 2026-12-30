#!/usr/bin/env python3
"""Generator halaman statis dasril.my.id — KALIBER (r5-3).

Menulis 6 halaman situs (ID+EN: beranda, proyek, CV) dan 6 halaman error
(403 404 410 500 502 503) sebagai HTML pra-render penuh: konten tetap terbaca
tanpa JS. CSS di assets/css/kaliber.css, JS di assets/js/kaliber.js (+ kaliber-err.js).

Jalankan dari root repo:  python3 tools/gen.py
"""
import hashlib
import html
import json
import math
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def asset(rel):
    """URL aset + hash isi (?h=xxxxxxxx) supaya cache edge (7 hari) tidak menyajikan versi lama."""
    p = ROOT / rel
    h = hashlib.sha1(p.read_bytes()).hexdigest()[:8] if p.exists() else "00000000"
    return "/%s?h=%s" % (rel, h)


ORIGIN = 'https://dasril.my.id'
CV_PDF = '/assets/cv/cv-dasril-2026-12.pdf'
MAIL = 'dasril.hasdar27@gmail.com'
GH = 'https://github.com/LIinz27'
PDF = '/assets/sertifikat/'
COPYRIGHT = '© 2026 Muhammad Dasril Asdar'


def L(ii, ee):
    return f'<span data-l="id">{ii}</span><span data-l="en">{ee}</span>'


# Halaman: path, bahasa, view, judul, deskripsi, pasangan hreflang (id, en), path kanonik.
PAGES = [
    ("index.html", "id", "home",
     "Muhammad Dasril Asdar — Kaliber DSR-01",
     "Portofolio Muhammad Dasril Asdar: teknisi jaringan dan infrastruktur bersertifikat MTCNA di Makassar yang juga menulis kode — 100+ titik CCTV, 20–40 kasus PC, IPK 3.61, 6 proyek, 5 sertifikasi, 19 keahlian.",
     ("/", "/en/"), "/"),
    ("en/index.html", "en", "home",
     "Muhammad Dasril Asdar — Calibre DSR-01",
     "Portfolio of Muhammad Dasril Asdar: MTCNA-certified network and infrastructure technician in Makassar who also writes web code — 100+ CCTV endpoints, 20–40 PC cases, GPA 3.61, 6 projects, 5 certificates, 19 skills.",
     ("/", "/en/"), "/en/"),
    ("proyek/index.html", "id", "proyek",
     "Proyek — Kaliber DSR-01 · Muhammad Dasril Asdar",
     "Proyek Muhammad Dasril Asdar: enam proyek dari CV dan repositori publik LIinz27 — POS, pemantau PC, keuangan Android, telemetri F1, deteksi kemiripan kode, situs portofolio.",
     ("/proyek/", "/en/projects/"), "/proyek/"),
    ("en/projects/index.html", "en", "proyek",
     "Projects — Calibre DSR-01 · Muhammad Dasril Asdar",
     "Projects by Muhammad Dasril Asdar: six projects from the CV and LIinz27 public repositories — POS, PC monitoring, Android finance, F1 telemetry, code similarity, portfolio site.",
     ("/proyek/", "/en/projects/"), "/en/projects/"),
    ("cv/index.html", "id", "cv",
     "CV — Fiche technique · Muhammad Dasril Asdar",
     "CV Muhammad Dasril Asdar: teknisi IT support & jaringan bersertifikat MTCNA, Makassar.",
     ("/cv/", "/en/cv/"), "/cv/"),
    ("en/cv/index.html", "en", "cv",
     "CV — Technical sheet · Muhammad Dasril Asdar",
     "CV of Muhammad Dasril Asdar: MTCNA-certified IT support & network technician, Makassar.",
     ("/cv/", "/en/cv/"), "/en/cv/"),
]

# href nav per bahasa: (path, view)
NAV = {
    "id": [("/", "home"), ("/proyek/", "proyek"), ("/cv/", "cv")],
    "en": [("/en/", "home"), ("/en/projects/", "proyek"), ("/en/cv/", "cv")],
}


def page_url(view, lang):
    return META["pair"][view][lang]


META = {
    "origin": ORIGIN,
    "pair": {"home": {"id": "/", "en": "/en/"},
             "proyek": {"id": "/proyek/", "en": "/en/projects/"},
             "cv": {"id": "/cv/", "en": "/en/cv/"}},
    "v": {},
}
for _path, _lang, _view, _t, _dsc, _pair, _cur in PAGES:
    META["v"].setdefault(_view, {})[_lang] = {"t": _t, "d": _dsc, "p": _cur}

FONT_PRELOAD = [
    "/assets/fonts/bodoni-moda-latin-400-normal.woff2",
    "/assets/fonts/jetbrains-mono-latin-400-normal.woff2",
    "/assets/fonts/geist-latin-400-normal.woff2",
]

# ------------------------------------------------------------------ konten nyata

STATS = [
    dict(k='S-01', jump='#s-pengalaman', kicker=('TITIK · CCTV', 'ENDPOINTS · CCTV'),
         num='<b class="tnum"><span class="cnt" data-cnt="100" data-suf="+">100+</span></b>',
         p=100, cls='',
         ti='kamera CCTV terpasang di puluhan klien perusahaan &amp; retail', te='CCTV cameras installed across dozens of corporate &amp; retail clients',
         li='ke pengalaman', le='to experience'),
    dict(k='S-02', jump='#s-pengalaman', kicker=('KASUS PC', 'PC CASES'),
         num='<b class="tnum"><span class="cnt" data-cnt="20">20</span>&ndash;<span class="cnt" data-cnt="40">40</span></b>',
         p=80, cls='sm',
         ti='perbaikan PC di lokasi klien: hardware, software, konektivitas', te='PC repairs at client sites: hardware, software, connectivity',
         li='ke pengalaman', le='to experience'),
    dict(k='S-03', jump='#s-keahlian', kicker=('IPK / 4.00', 'GPA / 4.00'),
         num='<b class="tnum"><span class="cnt" data-cnt="3.61" data-dec="2">3.61</span></b>',
         p=90.25, cls='',
         ti='S1 Informatika, Universitas Muhammadiyah Makassar &middot; lulus Jan 2026', te='Bachelor of Informatics, Universitas Muhammadiyah Makassar &middot; graduated Jan 2026',
         li='ke roda gigi', le='to the wheel train'),
    dict(k='S-04', jump='#s-sertifikat', kicker=('NO. 2602NA6309', 'NO. 2602NA6309'),
         num='<b>MTCNA</b>',
         p=100, cls='xs',
         ti='MikroTik Certified Network Associate &middot; aktif Feb 2026 &ndash; Feb 2029', te='MikroTik Certified Network Associate &middot; valid Feb 2026 &ndash; Feb 2029',
         li='ke sertifikat', le='to certificates'),
]

SKILLS = [
    ('IT Support &amp; Infrastruktur', 'IT support &amp; infrastructure', [
        ('cctv', 'CCTV/NVR (100+ titik)', 'CCTV/NVR (100+ endpoints)'),
        ('lan', 'Jaringan LAN/WLAN &amp; penarikan kabel', 'LAN/WLAN networking &amp; cabling'),
        ('mikrotik', 'Router MikroTik', 'MikroTik routers'),
        ('hw', 'Troubleshooting hardware &amp; perakitan PC', 'Hardware troubleshooting &amp; PC assembly'),
        ('win', 'Instalasi Windows', 'Windows installation'),
        ('oncall', 'On-call support', 'On-call support')]),
    ('Server &amp; Jaringan', 'Servers &amp; networking', [
        ('proxmox', 'Proxmox VE (VM)', 'Proxmox VE (VMs)'),
        ('linux', 'Linux server (Ubuntu/Debian)', 'Linux servers (Ubuntu/Debian)'),
        ('homelab', 'Homelab (self-hosting)', 'Homelab (self-hosting)'),
        ('ai', 'AI (LLM &amp; agent workflow)', 'AI (LLM &amp; agent workflow)')]),
    ('Pemrograman &amp; Web', 'Programming &amp; web', [
        ('js', 'JavaScript', 'JavaScript'),
        ('python', 'Python', 'Python'),
        ('php', 'PHP (Laravel)', 'PHP (Laravel)'),
        ('rust', 'Rust', 'Rust'),
        ('html', 'HTML5 &amp; CSS3 (Tailwind CSS)', 'HTML5 &amp; CSS3 (Tailwind CSS)'),
        ('alpine', 'Alpine.js', 'Alpine.js')]),
    ('Database &amp; Tools', 'Databases &amp; tools', [
        ('mysql', 'MySQL', 'MySQL'),
        ('sqlite', 'SQLite', 'SQLite'),
        ('git', 'Git/GitHub', 'Git/GitHub')]),
]

SKILL_MAP = {
    'cctv': {'p': [], 'j': [0]}, 'lan': {'p': [], 'j': [0]}, 'mikrotik': {'p': [], 'j': [0]},
    'hw': {'p': [], 'j': [0]}, 'win': {'p': [], 'j': [0]}, 'oncall': {'p': [], 'j': [0]},
    'proxmox': {'p': ['portfolio'], 'j': []}, 'linux': {'p': ['portfolio'], 'j': []},
    'homelab': {'p': ['portfolio'], 'j': []}, 'ai': {'p': [], 'j': []},
    'js': {'p': ['portfolio', 'code-turnitin', 'sceatt'], 'j': []},
    'python': {'p': ['race-engineer', 'code-turnitin'], 'j': []},
    'php': {'p': [], 'j': [1]}, 'rust': {'p': ['sceatt'], 'j': []},
    'html': {'p': ['portfolio', 'code-turnitin', 'sceatt'], 'j': []},
    'alpine': {'p': ['code-turnitin'], 'j': []}, 'mysql': {'p': [], 'j': []},
    'sqlite': {'p': ['sceatt'], 'j': []},
    'git': {'p': ['portfolio', 'sceatt', 'code-turnitin'], 'j': []},
}

# 6 proyek = 6 komplikasi (nama komplikasi generik horologi, bukan merek)
PROJECTS = [
    dict(no='01', slug='kedaiin', cats=['web'], year='2026', comp='Réserve de marche', glyph='reserve',
         ti='Kedaiin POS', te='Kedaiin POS', ri='Pembuat produk POS', re_='POS product maker',
         si='Aplikasi kasir (point of sale); repositori publik Kedaiin-release memuat feed pembaruan rilis, kode aplikasi bersifat privat.',
         se='Point-of-sale app; the public Kedaiin-release repository carries the release update feed, the application code stays private.',
         li='Aplikasi kasir (point of sale) untuk resto: aplikasi tablet pelayan dan PC kasir/pelayan, plus server di PC resto. Pembaruan lewat feed publik update.json (versi, sha256, URL paket); resto tetap jalan penuh tanpa internet. Kode aplikasi tidak dipublikasikan; repo Kedaiin-release hanya memuat feed dan paket rilis.',
         le='Point-of-sale app for restaurants: a waiter tablet app and a cashier/waiter PC app, plus a server on the restaurant PC. Updates through the public update.json feed (version, sha256, package URL); the restaurant keeps running fully offline. Application code is not published; the Kedaiin-release repo only carries the feed and release packages.',
         wi='Tetap jalan penuh tanpa internet &mdash; tenaga cadangan yang tidak butuh angin.', we='Runs fully offline &mdash; a power reserve that needs no winding.',
         repo='https://github.com/LIinz27/Kedaiin-release', stack='POS / feed rilis'),
    dict(no='02', slug='pc-monitor', cats=['web', 'infra'], year='2026', comp='Chronographe', glyph='chrono',
         ti='PC Monitor', te='PC Monitor', ri='Pemantau PC &amp; server', re_='PC &amp; server monitor',
         si='Alat pemantauan kondisi PC dan server, ditulis dalam TypeScript dengan Next.js.',
         se='PC and server condition monitoring tool, written in TypeScript with Next.js.',
         li='Alat pemantauan kondisi PC dan server, ditulis dalam TypeScript dengan Next.js.',
         le='PC and server condition monitoring tool, written in TypeScript with Next.js.',
         wi='Mencatat kondisi dari waktu ke waktu &mdash; chronographe mencatat interval.', we='Measures and records condition over time &mdash; a chronograph times intervals.',
         repo='https://github.com/LIinz27/pc-monitor', stack='TypeScript / Next.js'),
    dict(no='03', slug='sceatt', cats=['android'], year='2026', comp='Quantième perpétuel', glyph='quantième',
         ti='Sceatt', te='Sceatt', ri='Aplikasi keuangan pribadi, Android', re_='Personal finance app, Android',
         si='Aplikasi Android pencatatan keuangan pribadi: inti Rust dengan antarmuka WebView.',
         se='Personal finance tracking Android app: Rust core with a WebView interface.',
         li='Aplikasi Android pencatatan keuangan pribadi: dompet harian, kepemilikan emas UBS, dan simpanan berbunga. Offline-first: data tinggal di SQLite HP; koneksi keluar hanya untuk mengambil harga emas. Inti Rust (JNI) dengan antarmuka WebView; dibangun tanpa Gradle.',
         le='Personal finance Android app: daily wallets, UBS gold holdings, and interest-bearing savings. Offline-first: data stays on-device SQLite; the only outbound connection fetches gold prices. Rust core (JNI) with a WebView interface; built without Gradle.',
         wi='Mencatat keuangan lintas bulan dan tahun &mdash; kalender yang tak perlu disetel ulang.', we='Tracks money across months and years &mdash; a calendar that never needs resetting.',
         repo='https://github.com/LIinz27/sceatt', stack='Rust / WebView / SQLite'),
    dict(no='04', slug='race-engineer', cats=['python'], year='2026', comp='Foudroyante', glyph='foudro',
         ti='Race Engineer', te='Race Engineer', ri='Tool Python', re_='Python tool',
         si='Dashboard telemetri F1 real-time untuk balapan.',
         se='Real-time F1 telemetry dashboard for races.',
         li='Dashboard telemetri F1 real-time: data balapan langsung dengan tata letak yang terbaca sekilas. Arsitektur client/server terpisah: tampilan dan pengumpul data bisa berjalan di mesin berbeda. Mendukung F1 2023, 2024, dan 2025; berdasarkan proyek Pits n\u2019 Giggles (kredit di README).',
         le='Real-time F1 telemetry dashboard: live race data in a layout readable at a glance. Separate client/server architecture: display and data collector can run on different machines. Supports F1 2023, 2024, and 2025; based on the Pits n\u2019 Giggles project (credited in the README).',
         wi='Telemetri balap real-time &mdash; jarum yang membaca sepersepuluh detik.', we='Real-time race telemetry &mdash; a hand that reads tenths of a second.',
         repo='https://github.com/LIinz27/race-engineer', stack='Python'),
    dict(no='05', slug='code-turnitin', cats=['web', 'python'], year='2025\u20132026', comp='Tourbillon', glyph='tourbillon',
         ti='Code-Turnitin', te='Code-Turnitin', ri='Fullstack Developer, skripsi', re_='Fullstack developer, thesis',
         si='Sistem deteksi kemiripan source code (Winnowing + Jaccard Similarity): backend Python/Flask dengan rolling hash Rabin-Karp, antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js).',
         se='Source-code similarity detection system (Winnowing + Jaccard similarity): Python/Flask backend with Rabin-Karp rolling hash, two-column comparison interface (Tailwind CSS, Alpine.js).',
         li='Sistem deteksi kemiripan source code dengan algoritma Winnowing dan Jaccard Similarity. Backend Python/Flask dengan rolling hash Rabin-Karp; antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js). Diuji pada 97 repositori (Java, JavaScript, Python), di bawah 10 ms per komparasi.',
         le='Source-code similarity detection system using Winnowing and Jaccard similarity. Python/Flask backend with Rabin-Karp rolling hash; two-column comparison interface (Tailwind CSS, Alpine.js). Tested on 97 repositories (Java, JavaScript, Python), under 10 ms per comparison.',
         wi='Mengoreksi penyimpangan ukuran &mdash; kemiripan kode diukur, bukan dikira.', we='Corrects the deviation in measurement &mdash; code similarity measured, not guessed.',
         repo='https://github.com/LIinz27/Code-Turnitin', stack='Python / Flask / Tailwind / Alpine'),
    dict(no='06', slug='portfolio', cats=['web', 'infra'], year='2026', comp='Répétition minutes', glyph='repetition',
         ti='Situs Portofolio (dasril.my.id)', te='Portfolio site (dasril.my.id)', ri='Developer &amp; Infrastruktur', re_='Developer &amp; infrastructure',
         si='Situs statis dwibahasa ID/EN, di-host sendiri: nginx di VM Proxmox VE + Cloudflare Tunnel.',
         se='Bilingual ID/EN static site, self-hosted: nginx on a Proxmox VE VM + Cloudflare Tunnel.',
         li='Situs statis dwibahasa ID/EN, tema gelap, tanpa library JS: HTML, CSS, vanilla JS, dan SVG, tanpa build step. Font OFL di-host sendiri (Bodoni Moda/SC, JetBrains Mono, Geist). Enam halaman error 403&ndash;503 bertema CALIBRE NOT FOUND. Di-host sendiri: nginx di VM Proxmox VE, diekspos lewat Cloudflare Tunnel (DNS apex/www di Cloudflare), unit systemd. Tanpa port forward router; PDF CV dan sertifikat disajikan sebagai aset statis. Konten tetap terbaca penuh tanpa JS.',
         le='Bilingual ID/EN static site, dark theme only, zero JS libraries: HTML, CSS, vanilla JS, and SVG, no build step. OFL fonts self-hosted (Bodoni Moda/SC, JetBrains Mono, Geist). Six error pages 403&ndash;503 themed CALIBRE NOT FOUND. Self-hosted: nginx on a Proxmox VE VM, exposed through Cloudflare Tunnel (apex/www DNS on Cloudflare), systemd units. No router port forwarding; the CV PDF and certificates are served as static assets. Content stays fully readable without JS.',
         wi='Situs ini sendiri: menjawab saat diminta, di mesin yang menyala 24/7.', we='This site itself: answers on request, on a machine that runs 24/7.',
         repo='https://github.com/LIinz27/portfolio', stack='HTML / CSS / JS / nginx / Cloudflare Tunnel'),
]

FILTERS = [('all', 'Semua', 'All', 6), ('web', 'Web', 'Web', 4), ('python', 'Python', 'Python', 2),
           ('android', 'Android', 'Android', 1), ('infra', 'Infrastruktur', 'Infrastructure', 2)]

CERTS = [
    dict(k='C-01', t='MTCNA', serial='2602NA6309',
         pi='MikroTik Certified Network Associate. No. 2602NA6309 (Februari 2026 &ndash; Februari 2029).',
         pe='MikroTik Certified Network Associate. No. 2602NA6309 (February 2026 &ndash; February 2029).',
         links=[('mtcna.pdf', 'Lihat PDF', 'View PDF')]),
    dict(k='C-02', t='EF SET Certificate', serial=None,
         pi='English C1 Advanced, skor 66/100 (2022).', pe='English C1 Advanced, score 66/100 (2022).',
         links=[('ef-set-c1-advanced.pdf', 'Lihat PDF', 'View PDF')]),
    dict(k='C-03', t='Oracle Academy', serial=None,
         pi='Java Foundations (2022) dan Database Programming with SQL (2023).',
         pe='Java Foundations (2022) and Database Programming with SQL (2023).',
         links=[('oracle-java-foundations.pdf', 'Java Foundations', 'Java Foundations'),
                ('oracle-database-sql.pdf', 'Database SQL', 'Database SQL')]),
    dict(k='C-04', t='Digitalent VSGA', serial=None,
         pi='Junior Web Administrator, Kominfo/BBP3SDM Makassar (2024, 24 jam pelatihan).',
         pe='Junior Web Administrator, Kominfo/BBP3SDM Makassar (2024, 24 training hours).',
         links=[('vsga-junior-web-administrator.pdf', 'Lihat PDF', 'View PDF')]),
    dict(k='C-05', t='Prokerna', serial=None,
         pi='Pelatihan Pemrograman Python Tingkat Dasar (2023, predikat Sangat Baik).',
         pe='Python Programming Basics training (2023, grade Excellent).',
         links=[('prokerna-python-dasar.pdf', 'Lihat PDF', 'View PDF')]),
]

CV_SUM = ('Teknisi IT Support &amp; Jaringan bersertifikat MTCNA: 100+ titik CCTV dan 20&ndash;40 kasus perbaikan PC di puluhan '
          'klien perusahaan dan retail. Terbiasa instalasi LAN/WLAN, troubleshooting hardware &amp; software Windows, serta '
          'on-call support mandiri. Menjalankan homelab sendiri (Proxmox VE, Linux server, nginx, Cloudflare Tunnel) dan '
          'mengembangkan aplikasi web serta Android. S1 Informatika, IPK 3.61.')
CV_SUM_EN = ('MTCNA-certified IT support &amp; network technician: 100+ CCTV endpoints and 20&ndash;40 PC repair cases across dozens '
             'of corporate and retail clients. Experienced in LAN/WLAN installation, Windows hardware &amp; software troubleshooting, '
             'and independent on-call support. Runs a self-hosted homelab (Proxmox VE, Linux servers, nginx, Cloudflare Tunnel) and '
             'builds web and Android applications. Bachelor of Informatics, GPA 3.61.')

JOBS = [
    dict(idx=0, org='Prima Karya', wi='DES 2025 &mdash; SEKARANG', we='DEC 2025 &mdash; PRESENT',
         ri='Teknisi IT Support &amp; Jaringan', re_='IT support &amp; network technician', tag=('AKTIF', 'ACTIVE'), live=True,
         where_i='Makassar', where_e='Makassar',
         bi=[
             ('Memasang dan mengonfigurasi lebih dari 100 titik CCTV (kamera, NVR, jalur jaringan) untuk puluhan klien perusahaan dan retail.',
              'Installed and configured 100+ CCTV endpoints (cameras, NVR, network cabling) for dozens of corporate and retail clients.'),
             ('Menyelesaikan 20&ndash;40 kasus perbaikan PC di lokasi klien (hardware, software, konektivitas).',
              'Resolved 20&ndash;40 PC repair cases at client sites (hardware, software, connectivity).'),
             ('Membangun jaringan LAN/WLAN klien, instalasi Windows, dan pembaruan aplikasi pendukung.',
              'Built client LAN/WLAN networks, installed Windows, and updated supporting applications.'),
         ]),
    dict(idx=1, org='PT Sinar Galesong Pratama', wi='OKT &mdash; DES 2024', we='OCT &mdash; DEC 2024',
         ri='Web Developer &amp; IT Support Intern', re_='Web developer &amp; IT support intern', tag=('SELESAI', 'CLOSED'), live=False,
         where_i='Makassar', where_e='Makassar',
         bi=[
             ('Mengembangkan website portofolio berbasis PHP Laravel untuk operasional tim sales.',
              'Developed a PHP Laravel portfolio website for the sales team operations.'),
             ('Menangani IT support harian karyawan (hardware &amp; software) serta mengelola kode dengan Git/GitHub.',
              'Handled daily employee IT support (hardware &amp; software) and managed code with Git/GitHub.'),
         ]),
]

CV_PROJ = [
    dict(ti='Kedaiin: POS F&amp;B Offline (PWA)', te='Kedaiin: offline F&amp;B POS (PWA)',
         ri='Fullstack Developer, Proyek Pribadi', re_='Fullstack developer, personal project',
         pi='Mengembangkan POS kafe/rumah makan offline-first (PWA): server lokal Node.js/Fastify + SQLite, React 19 + Vite; peran kasir/pelayan/admin, split bill, struk &amp; KOT ESC/POS, stok/HPP, laporan + CSV.',
         pe='Built an offline-first cafe/restaurant POS (PWA): local Node.js/Fastify + SQLite server, React 19 + Vite; cashier/waiter/admin roles, split bill, ESC/POS receipts &amp; KOT, stock/COGS, reports + CSV.',
         ni='Terverifikasi 1.354 test server lulus; rilis terakhir 1.3.2.', ne='Verified 1,354 server tests passing; latest release 1.3.2.',
         url='https://github.com/LIinz27/Kedaiin-release', lab='github/LIinz27/Kedaiin-release'),
    dict(ti='Sceatt: Aplikasi Keuangan Android', te='Sceatt: Android finance app',
         ri='Android Developer, Proyek Pribadi', re_='Android developer, personal project',
         pi='Membangun aplikasi keuangan pribadi offline-first (SQLite): dompet multi-akun, kepemilikan emas, simpanan berbunga, anggaran, dan usulan transaksi dari notifikasi mutasi bank/e-wallet.',
         pe='Built an offline-first personal finance app (SQLite): multi-account wallets, gold holdings, interest-bearing savings, budgets, and transaction suggestions from bank/e-wallet mutation notifications.',
         ni='Core Rust (JNI) + UI WebView (HTML/CSS/JS) + shell Java; 111 test Rust, 1.048 test UI lulus; APK 2,5 MB.',
         ne='Rust core (JNI) + WebView UI (HTML/CSS/JS) + Java shell; 111 Rust tests, 1,048 UI tests passing; 2.5 MB APK.',
         url='https://github.com/LIinz27/sceatt', lab='github/LIinz27/sceatt'),
    dict(ti='Code-Turnitin: Detektor Kemiripan Kode', te='Code-Turnitin: code similarity detector',
         ri='Fullstack Developer, Skripsi', re_='Fullstack developer, thesis',
         pi='Membangun sistem deteksi kemiripan source code (Winnowing + Jaccard Similarity): backend Python dengan rolling hash Rabin-Karp, antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js).',
         pe='Built a source-code similarity detection system (Winnowing + Jaccard similarity): Python backend with Rabin-Karp rolling hash, two-column comparison interface (Tailwind CSS, Alpine.js).',
         ni='Menguji pada 97 repositori (Java, JavaScript, Python), di bawah 10 ms per komparasi.', ne='Tested on 97 repositories (Java, JavaScript, Python), under 10 ms per comparison.',
         url='https://github.com/LIinz27/Code-Turnitin', lab='github/LIinz27/Code-Turnitin'),
    dict(ti='Situs Portofolio &amp; Hosting Homelab (dasril.my.id)', te='Portfolio site &amp; homelab hosting (dasril.my.id)',
         ri='Developer &amp; Infrastruktur', re_='Developer &amp; infrastructure',
         pi='Membangun situs statis dwibahasa ID/EN bertema gelap tanpa library JS (HTML, CSS, vanilla JS, SVG), font OFL di-host sendiri, enam halaman error 403&ndash;503 bertema CALIBRE NOT FOUND, serta hosting sendiri: VM Linux (Ubuntu) + nginx + Cloudflare Tunnel, DNS apex/www di Cloudflare, unit systemd.',
         pe='Built a dark-only bilingual ID/EN static site with zero JS libraries (HTML, CSS, vanilla JS, SVG), self-hosted OFL fonts, six error pages 403&ndash;503 themed CALIBRE NOT FOUND, and self-hosted it: Linux VM (Ubuntu) + nginx + Cloudflare Tunnel, apex/www DNS on Cloudflare, systemd units.',
         ni='', ne='', url='https://github.com/LIinz27/portfolio', lab='github/LIinz27/portfolio'),
    dict(ti='Race Engineer: Telemetri F1', te='Race Engineer: F1 telemetry',
         ri='Tool Python, Proyek Pribadi', re_='Python tool, personal project',
         pi='Dashboard telemetri F1 real-time, arsitektur client/server terpisah; mendukung F1 2023&ndash;2025, berdasarkan proyek Pits n\u2019 Giggles (kredit di README).',
         pe='Real-time F1 telemetry dashboard with a separate client/server architecture; supports F1 2023&ndash;2025, based on the Pits n\u2019 Giggles project (credited in the README).',
         ni='', ne='', url='https://github.com/LIinz27/race-engineer', lab='github/LIinz27/race-engineer'),
]

ERR_CODES = [
    dict(code='404', ti='Kaliber tidak ditemukan.', te='Calibre not found.',
         pi='Alamat yang kamu buka tidak ada di katalog kaliber. Jarum berhenti di detik yang tidak pernah terpasang.',
         pe='The address you opened is not in the calibre register. The hand stops at a second that was never fitted.',
         si='jarum detik berhenti di nol', se='second hand stops at zero',
         beat=0, secDeg=0, escDeg=0, forkDeg=-8),
    dict(code='403', ti='Kaca terkunci.', te='Caseback locked.',
         pi='Kaliber ini ada di katalog, tetapi tidak dibuka untukmu. Memutar mahkota tidak akan menolong.',
         pe='This calibre is in the register, but it is not opened for you. Winding the crown will not help.',
         si='kaca terkunci rapat', se='caseback locked shut',
         beat=2, secDeg=42, escDeg=24, forkDeg=8),
    dict(code='410', ti='Kaliber ditarik dari katalog.', te='Calibre withdrawn.',
         pi='Halaman ini pernah dibuat, lalu ditarik dari katalog dan tidak diproduksi lagi.',
         pe='This page was once made, then withdrawn from the catalogue and is no longer produced.',
         si='ditarik dari katalog', se='withdrawn from the catalogue',
         beat=3, secDeg=180, escDeg=36, forkDeg=-8),
    dict(code='500', ti='Roda keseimbangan pecah.', te='Balance wheel broken.',
         pi='Permintaanmu sampai ke situs, tetapi mesin di dalam gagal menyelesaikan satu beat pun.',
         pe='Your request reached the site, but the movement inside could not finish a single beat.',
         si='roda keseimbangan pecah', se='balance wheel broken',
         beat=4, secDeg=90, escDeg=48, forkDeg=8),
    dict(code='502', ti='Jembatan tidak menjawab.', te='The bridge gives no answer.',
         pi='Situs menerima permintaan, tetapi tidak ada jawaban dari bagian di belakangnya.',
         pe='The site received the request, but nothing answered from behind it.',
         si='jembatan diam', se='the bridge is silent',
         beat=5, secDeg=270, escDeg=60, forkDeg=-8),
    dict(code='503', ti='Mainspring kendor.', te='Mainspring run down.',
         pi='Situs sedang dirawat atau kelebihan muatan. Coba lagi beberapa menit.',
         pe='The site is under maintenance or overloaded. Try again in a few minutes.',
         si='angin habis', se='mainspring run down',
         beat=6, secDeg=312, escDeg=72, forkDeg=8),
]

# ------------------------------------------------------------------ geometri SVG

def gear(cx, cy, r_out, r_root, teeth, ph=0.0):
    pts = []
    for i in range(teeth):
        step = 2 * math.pi / teeth
        a0 = i * step - math.pi / 2 + ph
        for f, rad in ((0.06, r_root), (0.22, r_out), (0.44, r_out), (0.60, r_root)):
            a = a0 + step * f
            pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    return 'M' + ' L'.join('%.1f %.1f' % p for p in pts) + ' Z'


def circ_x(r, a, cx=236, cy=230):
    """titik pada lingkaran; a dalam derajat, 0 = atas (12 jam), searah jarum."""
    ar = math.radians(a)
    return cx + r * math.sin(ar), cy - r * math.cos(ar)


def dial_svg():
    g = []
    g.append('<defs>'
             '<radialGradient id="dialGrad" cx="50%" cy="42%" r="62%"><stop offset="0" stop-color="#17171D"/><stop offset=".6" stop-color="#0C0C10"/><stop offset="1" stop-color="#060609"/></radialGradient>'
             '<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8C7442"/><stop offset=".34" stop-color="#D4BC8B"/><stop offset=".6" stop-color="#F0E0B6"/><stop offset="1" stop-color="#9C8350"/></linearGradient>'
             '<pattern id="guil" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><path d="M0 5 L5 0 L10 5 L5 10 Z" fill="none" stroke="#D4BC8B" stroke-opacity=".3" stroke-width=".55"/></pattern>'
             '<clipPath id="heartClip"><circle cx="236" cy="382" r="33"/></clipPath>'
             '</defs>')
    # case + bezel + face
    g.append('<circle cx="236" cy="230" r="214" fill="#0B0B0E"/>')
    g.append('<circle class="case" cx="236" cy="230" r="214"/>')
    g.append('<circle class="bezel" cx="236" cy="230" r="206"/>')
    g.append('<circle class="face" cx="236" cy="230" r="203"/>')
    g.append('<circle cx="236" cy="230" r="200" fill="url(#guil)"/>')
    g.append('<circle cx="236" cy="230" r="118" fill="#0C0C10"/>')
    g.append('<circle class="ringline" cx="236" cy="230" r="118"/>')
    g.append('<circle class="ringline" cx="236" cy="230" r="200"/>')
    # minute track
    tk = []
    for i in range(60):
        a = i * 6
        if i % 5 == 0:
            tk.append('<line class="mtick m5" x1="236" y1="24" x2="236" y2="40" transform="rotate(%d 236 230)"/>' % a)
        else:
            tk.append('<line class="mtick" x1="236" y1="27" x2="236" y2="35" transform="rotate(%d 236 230)"/>' % a)
    g.append(''.join(tk))
    # applied indices (1..12 kecuali 3,6,9)
    idx = []
    for h in range(12):
        if h in (3, 6, 9):
            continue
        if h == 0:
            idx.append('<rect class="idx" x="224.5" y="50" width="6" height="28" rx="1" transform="rotate(0 236 230)"/>')
            idx.append('<rect class="idx" x="241.5" y="50" width="6" height="28" rx="1" transform="rotate(0 236 230)"/>')
        else:
            idx.append('<rect class="idx" x="232.5" y="50" width="7" height="28" rx="1" transform="rotate(%d 236 230)"/>' % (h * 30))
    g.append(''.join(idx))
    # signature
    g.append('<text class="sig" x="236" y="160" text-anchor="middle">DASRIL</text>')
    g.append('<text class="sig2" x="236" y="176" text-anchor="middle">CAL. DSR-01 &#183; 19 RUBIS</text>')
    g.append('<text class="sig2" x="236" y="330" text-anchor="middle">28 800 A/h &#183; 4 Hz</text>')
    # aperture 3h (date) & 9h (reserve)
    g.append('<rect class="apl" x="356" y="217" width="64" height="26" rx="2"/>')
    g.append('<text class="apt" id="dateApt" x="388" y="234">--</text>')
    g.append('<rect class="apl" x="52" y="217" width="64" height="26" rx="2"/>')
    g.append('<text class="apt" id="resApt" x="84" y="234">0%</text>')
    # open heart at 6
    g.append('<circle cx="236" cy="382" r="37" fill="#060609"/>')
    g.append('<circle cx="236" cy="382" r="37" fill="none" stroke="#5A5340" stroke-width="1.1"/>')
    g.append('<g clip-path="url(#heartClip)">')
    g.append('<g id="escW"><path class="esc-s" d="%s"/><circle class="esc-w" cx="236" cy="382" r="14"/><circle class="esc-w" cx="236" cy="382" r="5.5"/></g>'
             % gear(236, 382, 27, 21, 15))
    g.append('<circle cx="236" cy="382" r="2.8" fill="#B4253B"/>')
    g.append('<g id="fork"><path class="fork" d="M236 349 L245 358 L238.5 363 L238.5 370 L233.5 370 L233.5 363 L227 358 Z"/></g>')
    g.append('</g>')
    # hands
    g.append('<g id="hHour"><path class="hand" d="M231.2 246 L234 140 L236 130 L238 140 L240.8 246 L236 253 Z"/></g>')
    g.append('<g id="hMin"><path class="hand" d="M232.4 250 L234.6 110 L236 99 L237.4 110 L239.6 250 L236 256 Z"/></g>')
    g.append('<g id="hSec"><line class="sec-h" x1="236" y1="274" x2="236" y2="64"/><circle class="sec-r" cx="236" cy="274" r="6"/><circle class="sec-r" cx="236" cy="82" r="4"/></g>')
    g.append('<circle class="cap1" cx="236" cy="230" r="9"/><circle class="cap2" cx="236" cy="230" r="3.4"/>')
    # crown (dekoratif)
    g.append('<g class="crown-d"><rect x="448" y="214" width="13" height="32" rx="2"/><rect x="459" y="202" width="17" height="56" rx="5.5"/><path d="M464 207 V253 M469 207 V253 M474 207 V253" fill="none" stroke="#5A5340" stroke-width="1.1"/></g>')
    return '<svg id="dial" viewBox="0 0 520 460" aria-hidden="true">%s</svg>' % ''.join(g)


def rail_svg():
    def one(gid, cx, cy, ro, ri, teeth):
        return ('<g id="%s"><path class="gr" d="%s"/><circle class="gh" cx="%d" cy="%d" r="%.1f"/><circle cx="%d" cy="%d" r="2.4" fill="#5C5648"/></g>'
                % (gid, gear(cx, cy, ro, ri, teeth), cx, cy, ri * 0.5, cx, cy))
    return ('<svg viewBox="0 0 48 220" aria-hidden="true">%s%s%s</svg>'
            % (one('rg0', 24, 46, 22, 16, 18), one('rg1', 24, 112, 16, 11.4, 13), one('rg2', 24, 170, 12.5, 9, 10)))


def mv_svg():
    g = []
    g.append('<defs>'
             '<linearGradient id="brgGrad" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2E2E38"/><stop offset=".45" stop-color="#1D1D25"/><stop offset="1" stop-color="#26262F"/></linearGradient>'
             '<pattern id="cotes" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(32)"><line x1="0" y1="0" x2="0" y2="8" stroke="#26262E" stroke-width="1"/></pattern>'
             '</defs>')
    g.append('<rect class="plate" x="34" y="44" width="452" height="468" rx="20"/>')
    g.append('<rect x="34" y="44" width="452" height="468" rx="20" fill="url(#cotes)"/>')
    # gear train (di bawah jembatan)
    gears = [(150, 113, 58, 46, 24), (336, 236, 48, 38, 20), (146, 332, 54, 43, 22), (392, 388, 42, 33, 16)]
    for i, (cx, cy, ro, ri, t) in enumerate(gears):
        g.append('<g class="mv-g" data-cx="%d" data-cy="%d"><path class="gear-b" d="%s"/><circle class="gear-t" cx="%d" cy="%d" r="%.1f"/>'
                 '<circle cx="%d" cy="%d" r="9" fill="#26262E" stroke="#6E6A60" stroke-width=".9"/>'
                 '<circle class="jwl" cx="%d" cy="%d" r="4.4"/><circle class="jwl-r" cx="%d" cy="%d" r="7.6"/></g>'
                 % (cx, cy, gear(cx, cy, ro, ri, t), cx, cy, ri * 0.44, cx, cy, cx, cy, cx, cy))
    g.append('<text class="brg-tx2" x="260" y="490" text-anchor="middle">CAL. DSR-01 &#183; 19 RUBIS &#183; 28 800 A/h</text>')
    # bridge 01 (atas-kiri)
    g.append('<g id="mvA">'
             '<rect x="52" y="84" width="300" height="74" rx="37" fill="#000" opacity=".45"/>'
             '<rect class="brg" x="48" y="76" width="300" height="74" rx="37"/>'
             '<circle class="screw" cx="78" cy="113" r="7"/><path class="screw-s" d="M73 108 L83 118"/>'
             '<circle class="screw" cx="318" cy="113" r="7"/><path class="screw-s" d="M313 113 L323 113"/>'
             '<text class="brg-tx" x="104" y="110">01 &#183; PRIMA KARYA</text>'
             '<text class="brg-tx2" x="104" y="128">D&#200;S 2025 &#183; 6 RUBIS &#183; AKTIF</text>'
             '</g>')
    # bridge 02 (bawah-kanan)
    g.append('<g id="mvB">'
             '<rect x="210" y="358" width="274" height="74" rx="37" fill="#000" opacity=".45"/>'
             '<rect class="brg" x="206" y="350" width="274" height="74" rx="37"/>'
             '<circle class="screw" cx="236" cy="387" r="7"/><path class="screw-s" d="M231 382 L241 392"/>'
             '<circle class="screw" cx="450" cy="387" r="7"/><path class="screw-s" d="M445 387 L455 387"/>'
             '<text class="brg-tx" x="262" y="384">02 &#183; SINAR GALESONG</text>'
             '<text class="brg-tx2" x="262" y="402">OKT &#8212; DES 2024 &#183; 2 RUBIS</text>'
             '</g>')
    return '<svg id="mvSvg" viewBox="0 0 520 540" role="img" aria-label="Movement DSR-01: dua jembatan di atas pelat dan empat roda gigi. / DSR-01 movement: two bridges over a plate and four wheels.">%s</svg>' % ''.join(g)


def tr_svg():
    g = []
    gears = [(196, 214, 118, 98, 34), (402, 150, 72, 58, 22), (386, 374, 84, 68, 26), (140, 436, 52, 42, 16)]
    counts = [6, 4, 6, 3]
    keys = []
    for _t, _te, items in SKILLS:
        for k, _a, _b in items:
            keys.append(k)
    ki = 0
    for gi, (cx, cy, ro, ri, t) in enumerate(gears):
        g.append('<g class="grp-g" data-grp="%d">' % gi)
        g.append('<path class="gear-b" d="%s"/>' % gear(cx, cy, ro, ri, t))
        g.append('<circle class="gear-t" cx="%d" cy="%d" r="%.1f"/>' % (cx, cy, ri * 0.62))
        g.append('<circle class="gear-t" cx="%d" cy="%d" r="%.1f"/>' % (cx, cy, ri * 0.26))
        n = counts[gi]
        jr = ri * 0.58 if gi == 0 else ri * 0.62
        for j in range(n):
            a = -90 + 360.0 * j / n + (20 if gi == 1 else 0)
            x = cx + jr * math.cos(math.radians(a))
            y = cy + jr * math.sin(math.radians(a))
            g.append('<g class="jwl-g"><circle class="jwl-r" data-skill="%s" cx="%.1f" cy="%.1f" r="9.5"/><circle class="jwl" data-skill="%s" cx="%.1f" cy="%.1f" r="4.6"/></g>'
                     % (keys[ki], x, y, keys[ki], x, y))
            ki += 1
        g.append('</g>')
    g.append('<circle cx="196" cy="214" r="13" fill="#26262E" stroke="#6E6A60" stroke-width="1"/>')
    g.append('<circle cx="196" cy="214" r="5" fill="#B4253B"/>')
    return '<svg id="trSvg" viewBox="0 0 520 520" role="img" aria-label="Roda gigi dan 19 rubis: 4 kelompok keahlian. / Wheel train and 19 jewels: 4 skill groups.">%s</svg>' % ''.join(g)


def glyph(name):
    s = '<svg viewBox="0 0 24 24" aria-hidden="true">'
    if name == 'reserve':
        return s + '<path d="M4.5 17.5 A9 9 0 1 1 19.5 17.5"/><path d="M12 17.5 L16.2 11.4"/><circle cx="12" cy="17.5" r="1.2" fill="currentColor" stroke="none"/></svg>'
    if name == 'chrono':
        return s + '<circle cx="12" cy="13.5" r="7"/><path d="M12 10 V13.5 L14.6 15"/><path d="M10 4.5 H14 M12 4.5 V6.5 M18.8 7.4 L20.2 6"/></svg>'
    if name == 'quanti\u00e8me':
        return s + '<rect x="3.8" y="5.5" width="16.4" height="14.5" rx="2"/><path d="M3.8 10 H20.2 M8.2 3.6 V7.4 M15.8 3.6 V7.4"/><path d="M9 14.6 H15"/></svg>'
    if name == 'foudro':
        return s + '<circle cx="12" cy="12" r="8"/><path d="M12 12 L18.6 8.2"/><circle cx="12" cy="12" r="1.4"/><path d="M12 4 V5.6 M12 18.4 V20 M4 12 H5.6 M18.4 12 H20"/></svg>'
    if name == 'tourbillon':
        return s + '<circle cx="12" cy="12" r="8.2"/><path d="M12 3.8 V20.2 M3.8 12 H20.2"/><circle cx="12" cy="12" r="3.1"/></svg>'
    if name == 'repetition':
        return s + '<path d="M6.4 17.4 A6.6 6.6 0 0 1 17.6 17.4"/><path d="M12 10.8 V4.4 M9.4 4.4 H14.6"/><path d="M18.6 6 L20.6 9.6"/><circle cx="12" cy="17.4" r="1.1" fill="currentColor" stroke="none"/></svg>'
    return s + '</svg>'


def ic(name):
    s = '<svg viewBox="0 0 24 24" aria-hidden="true">'
    if name == 'search':
        return '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="M16 16 L20.5 20.5"/></svg>'
    if name == 'x':
        return '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M6 6 L18 18 M18 6 L6 18"/></svg>'
    if name == 'copy':
        return '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="9" y="9" width="11" height="11" rx="1.6"/><path d="M15 6.5 V5.6 A1.6 1.6 0 0 0 13.4 4 H5.6 A1.6 1.6 0 0 0 4 5.6 v7.8 A1.6 1.6 0 0 0 5.6 15 h.9"/></svg>'
    if name == 'pdf':
        return '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6.5 3.5 h7 l4 4 v13 h-11 z"/><path d="M13.5 3.5 v4 h4"/><path d="M9 14 h6 M9 17 h4"/></svg>'
    if name == 'replay':
        return '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12 A7 7 0 1 0 7.2 6.7"/><path d="M4.6 3.8 V7.4 H8.2"/><path d="M12 9 V12.4 L14.4 13.8"/></svg>'
    return s + '</svg>'


def brandmark():
    ticks = ''.join('<line x1="16" y1="3.4" x2="16" y2="6.6" transform="rotate(%d 16 16)"/>' % (i * 30) for i in range(12))
    return ('<svg class="brand-m" viewBox="0 0 32 32" aria-hidden="true" fill="none">'
            '<circle cx="16" cy="16" r="13.4" stroke="currentColor" stroke-width="1.1"/>'
            '<g stroke="currentColor" stroke-width=".8" opacity=".8">%s</g>'
            '<circle cx="16" cy="16" r="7.6" stroke="currentColor" stroke-width=".8"/>'
            '<path d="M16 9.6 V11.6" stroke="currentColor" stroke-width="1.2"/>'
            '<circle cx="16" cy="16" r="3" fill="#B4253B"/>'
            '</svg>') % ticks


def crown_svg():
    return ('<svg viewBox="0 0 44 44" aria-hidden="true" fill="none" stroke="currentColor" stroke-linecap="round">'
            '<rect x="4.5" y="18.4" width="9" height="7.2" rx="2" stroke-width="1.3"/>'
            '<rect x="12.5" y="10.4" width="23" height="23.2" rx="5.6" stroke-width="1.4"/>'
            '<path d="M17.8 12.6 V31.4 M22 12.6 V31.4 M26.2 12.6 V31.4 M30.4 12.6 V31.4" stroke-width="1" opacity=".75"/>'
            '</svg>')


def rosette():
    petals = ''.join('<ellipse cx="100" cy="100" rx="88" ry="26" transform="rotate(%d 100 100)"/>' % (i * 15) for i in range(24))
    rings = ''.join('<circle cx="100" cy="100" r="%d"/>' % r for r in (94, 86, 74, 60, 46))
    return '<svg viewBox="0 0 200 200" aria-hidden="true" fill="none" stroke="currentColor" stroke-width=".7">%s%s</svg>' % (petals, rings)


# ------------------------------------------------------------------ halaman utama

def t(s):
    return html.escape(str(s), quote=False)


def a(s):
    return html.escape(str(s), quote=True)


def header_html(view, lang):
    links = []
    for href, v in NAV[lang]:
        cur = ' aria-current="true"' if v == view else ''
        label = {'home': L('Beranda', 'Home'), 'proyek': L('Proyek', 'Projects'), 'cv': 'CV'}[v]
        links.append(f'<a href="{href}" data-view="{v}"{cur}>{label}</a>')
    id_href, en_href = page_url(view, 'id'), page_url(view, 'en')
    return f'''<header class="hdr" id="hdr">
  <div class="hdr-in">
    <a class="brand" href="{page_url('home', lang)}" id="brand">
      {brandmark()}
      <span class="brand-t"><b>DASRIL</b><i>CAL. DSR-01</i></span>
    </a>
    <span class="hdr-sig" aria-hidden="true">19 RUBIS &middot; 28 800 A/h &middot; MAKASSAR</span>
    <nav class="nav" aria-label="Tampilan / View">
      {''.join(links)}
    </nav>
    <div class="tools">
      <button class="tbtn" id="palBtn" type="button" data-pal-open aria-keyshortcuts="Control+K" data-ai="Cari indeks kaliber (Ctrl+K)" data-ae="Search the calibre index (Ctrl+K)" aria-label="Cari indeks kaliber (Ctrl+K)">{ic('search')}<span>{L('Cari', 'Search')}</span><kbd>Ctrl K</kbd></button>
      <div class="seg" role="group" aria-label="Bahasa / Language">
        <a class="langbtn" href="{a(id_href)}" hreflang="id" lang="id" data-lang="id"{' aria-current="true"' if lang == 'id' else ''}>ID</a>
        <a class="langbtn" href="{a(en_href)}" hreflang="en" lang="en" data-lang="en"{' aria-current="true"' if lang == 'en' else ''}>EN</a>
      </div>
      <button class="crown" id="crownBtn" type="button" data-ai="Mahkota &mdash; seret naik/turun untuk memutar halaman, atau panah atas/bawah saat fokus" data-ae="Crown &mdash; drag up/down to wind the page, or arrow up/down when focused" aria-label="Mahkota &mdash; seret naik/turun untuk memutar halaman, atau panah atas/bawah saat fokus">{crown_svg()}</button>
      <span class="res-mini tnum" id="resMini" aria-hidden="true">R&Eacute;S 0%</span>
    </div>
  </div>
  <div class="prog" aria-hidden="true"><i id="prog"></i></div>
</header>'''


def hero_html(lang):
    lead_i = ('Muhammad Dasril Asdar &mdash; teknisi jaringan &amp; infrastruktur di Makassar. Merawat 100+ titik CCTV, '
              '20&ndash;40 kasus PC, dan homelab yang menyala 24/7: setiap bagian mengunci bagian lain, seperti roda gigi dalam satu kaliber.')
    lead_e = ('Muhammad Dasril Asdar &mdash; network &amp; infrastructure technician in Makassar. Keeps 100+ CCTV endpoints, '
              '20&ndash;40 PC repair cases, and a homelab running 24/7: every part locks into the next, like wheels in one calibre.')
    return f'''<div class="hero">
  <div class="wrap hero-in">
    <div class="hero-c">
      <p class="kicker hero-k"><i class="dot" aria-hidden="true"></i><span>CAL. DSR-01</span><span class="sep">&middot;</span><span>28 800 A/h</span><span class="sep">&middot;</span><span>19 {L('RUBIS', 'JEWELS')}</span></p>
      <h1 class="h1 split">{L('Mesin yang <em>tidak berhenti.</em>', 'A movement that <em>never stops.</em>')}</h1>
      <p class="lead">{L(lead_i, lead_e)}</p>
      <div class="hero-cta">
        <a class="btn btn-pri" href="#s-komplikasi">{L('Lihat komplikasi', 'See the complications')} <span class="arr" aria-hidden="true">&rarr;</span></a>
        <a class="btn" href="{page_url('cv', lang)}" data-goto="cv">{L('Fiche CV', 'CV sheet')}</a>
      </div>
      <ul class="facts">
        <li><b>MTCNA</b> 2602NA6309</li>
        <li><b>{L('IPK 3.61', 'GPA 3.61')}</b> &middot; {L('S1 Informatika', 'Bachelor of Informatics')}</li>
        <li><b>MAKASSAR</b> &middot; {L('aktif sejak Des 2025', 'active since Dec 2025')}</li>
      </ul>
    </div>
    <div class="hero-d">
      <div class="dialbox">
        {dial_svg()}
        <p class="dialcap"><span>WITA &middot; MAKASSAR</span><span class="tnum" id="clk">--:--:--</span></p>
        <p class="dialhint">{L('Seret mahkota di header (kanan atas) naik atau turun untuk memutar halaman &mdash; atau &uarr; &darr; saat mahkota difokus.', 'Drag the crown in the header (top right) up or down to wind through the page &mdash; or &uarr; &darr; while the crown is focused.')}</p>
      </div>
    </div>
  </div>
</div>'''


def sections_html():
    out = []

    # 01 subdial
    cards = []
    for s in STATS:
        ticks = ''.join('<line class="g-tk" x1="60" y1="4" x2="60" y2="9" transform="rotate(%d 60 60)"/>' % (a * 30) for a in range(12))
        cards.append(f'''<article class="sub rv">
  <div class="sub-gauge">
    <svg viewBox="0 0 120 120" aria-hidden="true">
      <circle class="g-tr" cx="60" cy="60" r="50" pathLength="100" transform="rotate(-90 60 60)"/>
      <circle class="g-ar" cx="60" cy="60" r="50" pathLength="100" transform="rotate(-90 60 60)" style="--p:{s['p']}"/>
      {ticks}
    </svg>
    <span class="sub-n {s['cls']}">{s['num']}</span>
  </div>
  <p class="sub-k">{L(s['kicker'][0], s['kicker'][1])}</p>
  <p class="sub-t">{L(s['ti'], s['te'])}</p>
  <a class="sub-a" href="{s['jump']}">{L(s['li'], s['le'])} <span class="arr" aria-hidden="true">&rarr;</span></a>
</article>''')
    out.append(f'''<section class="sec" id="s-subdial">
  <header class="sh">
    <span class="sh-no" aria-hidden="true">01</span>
    <div class="sh-tx">
      <p class="sh-k">SUBDIAL &middot; {L('EMPAT REGISTER', 'FOUR REGISTERS')}</p>
      <h2 class="h2 split">{L('Empat angka, empat register.', 'Four figures, four registers.')}</h2>
      <p class="sh-lead">{L('Setiap angka punya skalanya sendiri &mdash; dibaca seperti subdial: jarumnya penuh, angkanya nyata.', 'Each figure has its own scale &mdash; read like a subdial: the hand sweeps, the number is real.')}</p>
    </div>
  </header>
  <div class="subs rv-g">
    {''.join(cards)}
  </div>
</section>''')

    # 02 mouvement
    jobs = []
    for j in JOBS:
        bl = ''.join('<li>%s</li>' % L(a, b) for a, b in j['bi'])
        tag = ''
        if j['live']:
            tag = '<span class="xp-tag"><i class="dot" aria-hidden="true"></i>%s</span>' % L(j['tag'][0], j['tag'][1])
        else:
            tag = '<span class="xp-tag">%s</span>' % L(j['tag'][0], j['tag'][1])
        jobs.append(f'''<article class="xp" data-job="{j['idx']}">
  <p class="xp-k"><span class="xp-no">0{j['idx'] + 1}</span><span>{L(j['wi'], j['we'])}</span><span>&middot;</span><span>{L(j['where_i'], j['where_e'])}</span>{tag}</p>
  <h3 class="xp-t">{j['org']}</h3>
  <p class="xp-r">{L(j['ri'], j['re_'])}</p>
  <ul class="xp-b">{bl}</ul>
</article>''')
    out.append(f'''<section class="sec sec-alt" id="s-pengalaman">
  <header class="sh">
    <span class="sh-no" aria-hidden="true">02</span>
    <div class="sh-tx">
      <p class="sh-k">MOUVEMENT &middot; {L('JEMBATAN &amp; RODA GIGI', 'BRIDGES &amp; WHEELS')}</p>
      <h2 class="h2 split">{L('Dua jembatan, dua posisi.', 'Two bridges, two posts.')}</h2>
      <p class="sh-lead">{L('Jembatan menahan poros roda gigi. Angkat jembatannya &mdash; tiap posisi menampilkan beban yang ditahan.', 'A bridge holds the wheel pivots. Lift them &mdash; each post shows the load it carries.')}</p>
    </div>
  </header>
  <div class="mv" id="mvSec">
    <div class="mv-l">
      <div class="mv-stage">
        {mv_svg()}
        <p class="mv-cap"><span>{L('MOUVEMENT CAL. DSR-01', 'MOUVEMENT CAL. DSR-01')} &middot; 4 ROUES</span><b>01 &mdash; 02</b></p>
      </div>
    </div>
    <div class="mv-r">{''.join(jobs)}</div>
  </div>
</section>''')

    # 03 keahlian
    groups = []
    for gi, (ti, te, items) in enumerate(SKILLS):
        chips = ''.join(
            f'<button class="chip" type="button" data-skill="{k}" aria-pressed="false"><i class="jd" aria-hidden="true"></i>{L(a, b)}</button>'
            for k, a, b in items)
        groups.append(f'''<div class="grp" data-grp="{gi}">
  <p class="grp-h"><span class="grp-t">{L(ti, te)}</span><span class="grp-n tnum">{len(items):02d} RUBIS</span></p>
  <div class="chips">{chips}</div>
</div>''')
    out.append(f'''<section class="sec" id="s-keahlian">
  <header class="sh">
    <span class="sh-no" aria-hidden="true">03</span>
    <div class="sh-tx">
      <p class="sh-k">ROUAGE &amp; RUBIS &middot; {L('RODA GIGI &amp; PERMATA', 'WHEEL TRAIN &amp; JEWELS')}</p>
      <h2 class="h2 split">{L('Satu rubis untuk tiap keahlian.', 'One ruby for every skill.')}</h2>
      <p class="sh-lead">{L('19 rubis, 4 roda. Pilih rubisnya &mdash; komplikasi dan jembatan yang memakai keahlian itu ikut tersorot.', '19 jewels, 4 wheels. Pick a ruby &mdash; the complications and bridges that use that skill light up.')}</p>
    </div>
  </header>
  <p class="skstatus" id="skillStat" role="status" aria-live="polite"></p>
  <div class="sk">
    <div class="sk-l">
      {tr_svg()}
      <p class="sk-cap">{L('4 roda &middot; 19 rubis = 19 keahlian', '4 wheels &middot; 19 jewels = 19 skills')}</p>
    </div>
    <div class="sk-r">{''.join(groups)}</div>
  </div>
</section>''')

    # 04 komplikasi
    chips = ''.join(
        f'<button class="fchip" type="button" data-cat="{k}" aria-pressed="{"true" if k == "all" else "false"}">{L(a, b)} <i class="tnum">{n}</i></button>'
        for k, a, b, n in FILTERS)
    cards = []
    for i, p in enumerate(PROJECTS):
        cards.append(f'''<article class="pcard rv" data-cats="{','.join(p['cats'])}" data-slug="{p['slug']}" data-i="{i}">
  <span class="pc-bg" aria-hidden="true">{p['no']}</span>
  <span class="pc-glyph" aria-hidden="true">{glyph(p['glyph'].replace('quantième', 'quanti\u00e8me'))}</span>
  <p class="pc-top"><span class="pc-n">N&deg; {p['no']}</span><span class="pc-comp">{p['comp']}</span><span class="pc-yr tnum">{p['year']}</span></p>
  <h3 class="pc-t">{L(p['ti'], p['te'])}</h3>
  <p class="pc-r">{L(p['ri'], p['re_'])}</p>
  <p class="pc-s">{L(p['si'], p['se'])}</p>
  <p class="pc-st">{p['stack']}</p>
  <div class="pc-f">
    <button class="btn btn-sm" type="button" data-open="{p['slug']}">{L('Lembar', 'Sheet')} <span class="arr" aria-hidden="true">&rarr;</span></button>
    <a class="lnk" href="{p['repo']}" target="_blank" rel="noopener">repo <span class="arr up" aria-hidden="true">&#8599;</span></a>
  </div>
</article>''')
    out.append(f'''<section class="sec sec-alt" id="s-komplikasi">
  <header class="sh">
    <span class="sh-no" aria-hidden="true">04</span>
    <div class="sh-tx">
      <p class="sh-k">COMPLICATIONS &middot; {L('ENAM PROYEK', 'SIX PROJECTS')}</p>
      <h2 class="h2 split">{L('Enam komplikasi.', 'Six complications.')}</h2>
      <p class="sh-lead">{L('Setiap proyek menambah fungsi, bukan hiasan &mdash; seperti komplikasi pada movement. Pilih kelompoknya, lalu buka lembarnya.', 'Every project adds function, not decoration &mdash; like a complication in a movement. Pick a group, then open its sheet.')}</p>
    </div>
  </header>
  <div class="flt" role="group" aria-label="Filter kategori / Filter by category">
    <span class="flt-l">FILTRE</span>
    {chips}
    <span class="flt-status" role="status" aria-live="polite">{L('6 komplikasi ditampilkan &middot; filter Semua', '6 complications shown &middot; filter All')}</span>
  </div>
  <div class="pcards" id="pcards">{''.join(cards)}</div>
</section>''')

    # 05 sertifikat
    certs = []
    for i, c in enumerate(CERTS):
        d = f'<div><dt>S&Eacute;RIE</dt><dd class="tnum">{c["serial"]}</dd></div>' if c['serial'] else '<div><dt>S&Eacute;RIE</dt><dd class="none">&mdash;</dd></div>'
        files = ' &middot; '.join(fn for fn, _a, _b in c['links'])
        d += f'<div><dt>BERKAS</dt><dd class="fn">{files}</dd></div>'
        bb = ''.join(
            f'<a class="btn btn-sm" href="{PDF}{fn}" data-cert="{i}" data-pdf="{k}" target="_blank" rel="noopener">{ic("pdf")}{L(a, b)}</a>'
            for k, (fn, a, b) in enumerate(c['links']))
        certs.append(f'''<article class="cert rv">
  <div class="cert-bg" aria-hidden="true">{rosette()}</div>
  <p class="cert-k"><span>{c['k']}</span><span class="cert-tp">{L('SERTIFIKAT KEASLIAN', 'CERTIFICATE OF AUTHENTICITY')}</span></p>
  <h3 class="cert-t">{c['t']}</h3>
  <p class="cert-p">{L(c['pi'], c['pe'])}</p>
  <dl class="cert-d">{d}</dl>
  <div class="cert-a">{bb}</div>
</article>''')
    out.append(f'''<section class="sec" id="s-sertifikat">
  <header class="sh">
    <span class="sh-no" aria-hidden="true">05</span>
    <div class="sh-tx">
      <p class="sh-k">CERTIFICATS &middot; {L('SERTIFIKAT KEASLIAN', 'CERTIFICATES OF AUTHENTICITY')}</p>
      <h2 class="h2 split">{L('Bernomor seri, bisa diperiksa.', 'Serial-numbered, open to inspection.')}</h2>
      <p class="sh-lead">{L('Nomor seri hanya ditulis kalau memang ada &mdash; MTCNA 2602NA6309. Sisanya menyebut berkas PDF-nya apa adanya.', 'A serial is printed only where one exists &mdash; MTCNA 2602NA6309. The rest name their PDF file as it is.')}</p>
    </div>
  </header>
  <div class="certs">{''.join(certs)}</div>
</section>''')

    # 06 pelat grafit
    out.append(f'''<section class="sec sec-alt" id="s-pelat">
  <header class="sh">
    <span class="sh-no" aria-hidden="true">06</span>
    <div class="sh-tx">
      <p class="sh-k">PLATINES &middot; {L('PELAT GRAFIT', 'GRAPHITE PLATES')}</p>
      <h2 class="h2 split">{L('Terukir di pelat.', 'Engraved on the plate.')}</h2>
      <p class="sh-lead">{L('Pendidikan dan bahasa: dua baris yang tidak berubah sejak awal.', 'Education and languages: two lines unchanged since the start.')}</p>
    </div>
  </header>
  <div class="plates rv-g">
    <article class="plate rv">
      <p class="plate-k">{L('FORMASI', 'EDUCATION')}</p>
      <div class="plate-row">
        <div class="gpa">
          <svg viewBox="0 0 92 92" aria-hidden="true">
            <circle class="g-tr" cx="46" cy="46" r="38" pathLength="100" transform="rotate(-90 46 46)"/>
            <circle class="g-ar" cx="46" cy="46" r="38" pathLength="100" transform="rotate(-90 46 46)" style="--p:90.25"/>
          </svg>
          <b class="tnum">3.61</b>
        </div>
        <div>
          <h3>Universitas Muhammadiyah Makassar</h3>
          <p>{L('S1 Informatika &middot; lulus Jan 2026 &middot; IPK 3.61 / 4.00', 'Bachelor of Informatics &middot; graduated Jan 2026 &middot; GPA 3.61 / 4.00')}</p>
          <p class="small">{L('Skripsi: Code-Turnitin &mdash; detektor kemiripan source code.', 'Thesis: Code-Turnitin &mdash; source-code similarity detector.')}</p>
        </div>
      </div>
      <hr>
      <div>
        <h3>SMK Muhammadiyah 2 Bontoala</h3>
        <p>{L('Makassar &middot; lulus 2020', 'Makassar &middot; graduated 2020')}</p>
      </div>
    </article>
    <article class="plate rv">
      <p class="plate-k">LANGUES</p>
      <div class="lang">
        <p class="lang-h"><b>Indonesia</b><span class="tnum">100</span></p>
        <div class="bar" role="progressbar" aria-label="Indonesia" aria-valuemin="0" aria-valuemax="100" aria-valuenow="100"><i style="--p:100"></i></div>
      </div>
      <div class="lang">
        <p class="lang-h"><b>{L('Inggris', 'English')}</b><span class="tnum">66</span></p>
        <div class="bar" role="progressbar" aria-label="English" aria-valuemin="0" aria-valuemax="100" aria-valuenow="66"><i style="--p:66"></i></div>
        <p class="small" style="margin-top:8px">EF SET C1 Advanced &middot; 66/100 (2022)</p>
      </div>
    </article>
  </div>
</section>''')

    # 07 registre + remontoir
    out.append(f'''<section class="sec" id="s-kontak">
  <header class="sh">
    <span class="sh-no" aria-hidden="true">07</span>
    <div class="sh-tx">
      <p class="sh-k">REGISTRE &amp; REMONTOIR &middot; {L('KONTAK', 'CONTACT')}</p>
      <h2 class="h2 split">{L('Kartu registrasi &amp; angin.', 'Registration card &amp; winding.')}</h2>
      <p class="sh-lead">{L('Kartu jaminan untuk pekerjaan IT support, jaringan, dan pengembangan web. R&eacute;serve di kanan = posisi gulirmu &mdash; diputar oleh mahkota di kanan atas.', 'A warranty card for IT support, networking, and web development work. The r&eacute;serve on the right is your scroll position &mdash; wound by the crown at the top right.')}</p>
    </div>
  </header>
  <div class="reg rv-g">
    <article class="regc rv">
      <p class="regc-k">CARTE DE REGISTRE &middot; <span class="tnum">DSR-01</span></p>
      <dl class="regc-d">
        <div><dt>EMAIL</dt><dd><a class="mono" href="mailto:{MAIL}">{MAIL}</a><button class="copybtn" type="button" data-mail data-ai="Salin email" data-ae="Copy email" aria-label="Salin email">{ic('copy')}</button></dd></div>
        <div><dt>CV</dt><dd><a class="lnk" href="{CV_PDF}" target="_blank" rel="noopener">cv-dasril-2026-12.pdf <span class="arr up" aria-hidden="true">&#8599;</span></a></dd></div>
        <div><dt>CODE</dt><dd><a class="lnk" href="{GH}" target="_blank" rel="noopener">github.com/LIinz27 <span class="arr up" aria-hidden="true">&#8599;</span></a></dd></div>
        <div><dt>LIEU</dt><dd>{L('Makassar, Sulawesi Selatan', 'Makassar, South Sulawesi')}</dd></div>
        <div><dt>STATUT</dt><dd><i class="dot" aria-hidden="true"></i>{L('Tersedia &mdash; on-call &amp; proyek', 'Available &mdash; on-call &amp; projects')}</dd></div>
      </dl>
    </article>
    <article class="wind rv">
      <p class="wind-k">REMONTOIR &middot; R&Eacute;SERVE</p>
      <p class="wind-v"><b class="tnum" id="resBig">0</b><span>%</span></p>
      <div class="bar bar-lg" aria-hidden="true"><i id="resBar" style="--p:0"></i></div>
      <p class="wind-p">{L('R&eacute;serve = posisi gulir halaman ini. Mahkota di kanan atas memutar halaman (seret naik/turun, atau panah atas/bawah saat fokus). Tombol di bawah: jalur sentuh &amp; tanpa gerak.', 'R&eacute;serve = your scroll position on this page. The crown at the top right winds the page (drag up/down, or arrow up/down when focused). The buttons below are the touch &amp; no-motion route.')}</p>
      <div class="wind-a">
        <button class="btn btn-sm" type="button" id="wind10">{L('Putar +10%', 'Wind +10%')}</button>
        <button class="btn btn-sm" type="button" id="windEnd">{L('Ke akhir', 'To the end')}</button>
        <button class="btn btn-sm" type="button" id="windTop">{L('Ke atas', 'To the top')}</button>
      </div>
    </article>
  </div>
</section>''')

    return ''.join(out)


def filters_html():
    chips = ''.join(
        f'<button class="fchip" type="button" data-cat="{k}" aria-pressed="{"true" if k == "all" else "false"}">{L(a, b)} <i class="tnum">{n}</i></button>'
        for k, a, b, n in FILTERS)
    return f'''<div class="flt" role="group" aria-label="Filter kategori / Filter by category">
  <span class="flt-l">FILTRE</span>
  {chips}
  <span class="flt-status" role="status" aria-live="polite">{L('6 komplikasi ditampilkan &middot; filter Semua', '6 complications shown &middot; filter All')}</span>
</div>'''


def proyek_view(hidden=False):
    rows = []
    for p in PROJECTS:
        rows.append(f'''<tr class="prow" data-cats="{','.join(p['cats'])}" data-slug="{p['slug']}">
  <td class="c-no" data-th="N&deg;">{p['no']}</td>
  <td data-th="Komplikasi / Complication"><span class="sp-comp">{p['comp']}</span><button class="sp-t" type="button" data-open="{p['slug']}">{L(p['ti'], p['te'])}</button></td>
  <td data-th="Peran / Role">{L(p['ri'], p['re_'])}</td>
  <td class="c-stack" data-th="Stack">{p['stack']}</td>
  <td class="c-yr" data-th="Tahun / Year">{p['year']}</td>
  <td class="c-links" data-th="Tautan / Links"><a class="lnk" href="{p['repo']}" target="_blank" rel="noopener">repo <span class="arr up" aria-hidden="true">&#8599;</span></a></td>
</tr>''')
    return f'''<section class="view" id="v-proyek" data-view="proyek"{' hidden' if hidden else ''}>
  <div class="wrap vhead">
    <p class="kicker">FICHE TECHNIQUE &middot; COMPLICATIONS</p>
    <h1 class="h1 split">{L('Enam komplikasi.', 'Six complications.')}</h1>
    <p class="lead">{L('Daftar lengkap seperti lembar spesifikasi movement: setiap proyek adalah komplikasi yang menambah fungsi, bukan hiasan. Filter untuk memilih kelompoknya, lalu buka lembar tiap proyek.', 'The full register as a movement spec sheet: every project is a complication that adds function, not decoration. Filter to pick a group, then open each project sheet.')}</p>
  </div>
  <div class="wrap">
    {filters_html()}
    <table class="spec">
      <thead><tr><th class="c-no">N&deg;</th><th>{L('Komplikasi / Proyek', 'Complication / Project')}</th><th>{L('Peran', 'Role')}</th><th>Stack</th><th>{L('Tahun', 'Year')}</th><th>{L('Tautan', 'Links')}</th></tr></thead>
      <tbody>{''.join(rows)}</tbody>
    </table>
  </div>
</section>'''


def cv_view(hidden=False):
    jobs = []
    for j in JOBS:
        bl = ''.join('<li>%s</li>' % L(a, b) for a, b in j['bi'])
        jobs.append(f'''<div class="cvj">
  <h3>{j['org']}</h3>
  <p class="cvj-r">{L(j['ri'], j['re_'])} &middot; {L(j['wi'], j['we'])} &middot; {L(j['where_i'], j['where_e'])}</p>
  <ul>{bl}</ul>
</div>''')
    projs = []
    for p in CV_PROJ:
        note = f'<p class="cvp-n">{L(p["ni"], p["ne"])}</p>' if p['ni'] else ''
        projs.append(f'''<div class="cvp">
  <h3>{L(p['ti'], p['te'])}</h3>
  <p class="cvp-m">{L(p['ri'], p['re_'])}</p>
  <p>{L(p['pi'], p['pe'])}</p>
  {note}
  <p><a class="lnk" href="{p['url']}" target="_blank" rel="noopener">{p['lab']} <span class="arr up" aria-hidden="true">&#8599;</span></a></p>
</div>''')
    certs = []
    for c in CERTS:
        lk = ''.join(f'<a class="lnk" href="{PDF}{fn}" target="_blank" rel="noopener">{L(a, b)} <span class="arr up" aria-hidden="true">&#8599;</span></a>' for fn, a, b in c['links'])
        ser = f'<span class="mono"> &middot; S&Eacute;RIE {c["serial"]}</span>' if c['serial'] else ''
        certs.append(f'''<div class="cvp">
  <h3>{c['t']}{ser}</h3>
  <p>{L(c['pi'], c['pe'])}</p>
  <p style="margin-top:6px;display:flex;flex-wrap:wrap;gap:6px 18px">{lk}</p>
</div>''')
    return f'''<section class="view" id="v-cv" data-view="cv"{' hidden' if hidden else ''}>
  <div class="wrap vhead">
    <p class="kicker">FICHE TECHNIQUE &middot; CAL. DSR-01</p>
    <h1 class="h1 split">{L('Spesifikasi kaliber.', 'Movement specification.')}</h1>
    <p class="lead">{L('Satu halaman, setara lembar CV: identitas, pengalaman, komplikasi terpilih, sertifikat, pelat pendidikan, dan kontak.', 'One page, equal to the CV sheet: identity, experience, selected complications, certificates, education plates, and contact.')}</p>
  </div>
  <div class="wrap cv">
    <aside class="cv-l">
      <dl class="cvspec">
        <div><dt>CALIBRE</dt><dd>Muhammad Dasril Asdar</dd></div>
        <div><dt>FONCTION</dt><dd>{L('Teknisi IT Support &amp; Jaringan', 'IT support &amp; network technician')}</dd></div>
        <div><dt>RUBIS</dt><dd>19</dd></div>
        <div><dt>FR&Eacute;QUENCE</dt><dd>28 800 A/h &middot; 4 Hz</dd></div>
        <div><dt>CERTIFICATION</dt><dd><span class="mono">MTCNA 2602NA6309</span></dd></div>
        <div><dt>GARANTIE</dt><dd>{L('Feb 2026 &mdash; Feb 2029', 'Feb 2026 &mdash; Feb 2029')}</dd></div>
        <div><dt>FORMATION</dt><dd>{L('S1 Informatika &middot; IPK 3.61', 'Bachelor of Informatics &middot; GPA 3.61')}</dd></div>
        <div><dt>ORIGINE</dt><dd>Makassar</dd></div>
        <div><dt>CONTACT</dt><dd><a class="mono" href="mailto:{MAIL}">{MAIL}</a></dd></div>
      </dl>
    </aside>
    <div class="cvb">
      <section>
        <h2>{L('Ringkasan', 'Summary')}</h2>
        <p>{L(CV_SUM, CV_SUM_EN)}</p>
      </section>
      <section>
        <h2>{L('Pengalaman', 'Experience')}</h2>
        {''.join(jobs)}
      </section>
      <section>
        <h2>{L('Komplikasi terpilih', 'Selected complications')}</h2>
        {''.join(projs)}
      </section>
      <section>
        <h2>{L('Sertifikat', 'Certificates')}</h2>
        {''.join(certs)}
      </section>
      <section>
        <h2>{L('Pendidikan &amp; bahasa', 'Education &amp; languages')}</h2>
        <p>Universitas Muhammadiyah Makassar &mdash; {L('S1 Informatika, lulus Jan 2026, IPK 3.61. Skripsi: Code-Turnitin.', 'Bachelor of Informatics, graduated Jan 2026, GPA 3.61. Thesis: Code-Turnitin.')}</p>
        <p>SMK Muhammadiyah 2 Bontoala &mdash; {L('Makassar, lulus 2020.', 'Makassar, graduated 2020.')}</p>
        <p>{L('Bahasa: Indonesia 100 &middot; Inggris 66 (EF SET C1 Advanced, 2022).', 'Languages: Indonesian 100 &middot; English 66 (EF SET C1 Advanced, 2022).')}</p>
      </section>
      <section>
        <h2>{L('Kontak', 'Contact')}</h2>
        <p><a class="lnk" href="mailto:{MAIL}">{MAIL}</a></p>
        <div class="cv-ct">
          <a class="btn btn-pri" href="mailto:{MAIL}">{L('Kirim email', 'Send an email')} <span class="arr" aria-hidden="true">&rarr;</span></a>
          <a class="btn" href="{CV_PDF}" target="_blank" rel="noopener">{L('Unduh CV PDF', 'Download CV PDF')} <span class="arr up" aria-hidden="true">&#8599;</span></a>
          <a class="btn" href="{GH}" target="_blank" rel="noopener">GitHub <span class="arr up" aria-hidden="true">&#8599;</span></a>
        </div>
      </section>
    </div>
  </div>
</section>'''


def footer_html():
    return f'''<footer class="ftr">
  <div class="ftr-in">
    <span><b>CAL. DSR-01</b> &middot; 19 RUBIS &middot; 28 800 A/h</span>
    <span>&copy; 2026 Muhammad Dasril Asdar</span>
    <span>dasril.my.id</span>
    <span class="sp">{L('KALIBER FIKTIF &mdash; BAGIAN DARI KONSEP DESAIN', 'FICTIONAL CALIBRE &mdash; PART OF THE DESIGN CONCEPT')}</span>
  </div>
</footer>'''


def overlays_html():
    return f'''<div class="loupe" id="loupe" aria-hidden="true"></div>
<div class="ovl" id="ovl" hidden>
  <div class="ovl-bd" data-close></div>
  <div class="dlg" role="dialog" aria-modal="true" aria-labelledby="dlg-t" tabindex="-1">
    <button class="dlg-x" type="button" data-close aria-label="Tutup / Close">{ic('x')}</button>
    <div id="dlg-body"></div>
  </div>
</div>
<div class="pal" id="pal" hidden>
  <div class="ovl-bd"></div>
  <div class="pal-box" role="dialog" aria-modal="true" aria-label="Indeks kaliber / Calibre index">
    <div class="pal-in">
      {ic('search')}
      <input id="palIn" type="text" role="combobox" aria-expanded="true" aria-controls="palList" aria-autocomplete="list"
             aria-label="Cari di indeks kaliber" data-ai="Cari di indeks kaliber" data-ae="Search the calibre index"
             placeholder="Cari bagian, komplikasi, keahlian, sertifikat&hellip;" data-pi="Cari bagian, komplikasi, keahlian, sertifikat&hellip;" data-pe="Search sections, complications, skills, certificates&hellip;"
             autocomplete="off" spellcheck="false">
      <kbd>Esc</kbd>
    </div>
    <div class="pal-list" id="palList" role="listbox" aria-label="Hasil / Results"></div>
    <p class="pal-foot"><span>&uarr;&darr; {L('pilih', 'select')}</span><span>Enter {L('buka', 'open')}</span><span>Esc {L('tutup', 'close')}</span><span style="margin-left:auto" id="palCount"></span></p>
  </div>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<div id="veil" aria-hidden="true"><span class="veil-mark">DASRIL</span><span class="veil-sub">CAL. DSR-01</span></div>'''


def jdata():
    d = dict(
        projects=[dict(slug=p['slug'], no=p['no'], year=p['year'], cats=p['cats'], stack=p['stack'], repo=p['repo'],
                       comp={'id': p['comp'], 'en': p['comp']},
                       w={'id': p['wi'], 'en': p['we']},
                       t={'id': p['ti'], 'en': p['te']}, r={'id': p['ri'], 'en': p['re_']},
                       s={'id': p['si'], 'en': p['se']}, l={'id': p['li'], 'en': p['le']})
                  for p in PROJECTS],
        skillmap=SKILL_MAP,
        filters={k: {'id': a, 'en': b} for k, a, b, _ in FILTERS},
        certs=[dict(k=c['k'], t=c['t'], p={'id': c['pi'], 'en': c['pe']},
                    links=[dict(href=PDF + fn, t=t) for fn, _, t in c['links']]) for c in CERTS],
        mail=MAIL,
    )
    return json.dumps(d, ensure_ascii=False).replace('</', '<\\/')


def pdata():
    items = []
    for vid, ti, te in (('home', 'Beranda', 'Home'), ('proyek', 'Proyek', 'Projects'), ('cv', 'Fiche CV', 'CV sheet')):
        items.append(dict(k='view', id=vid, t={'id': ti, 'en': te}, sb={'id': 'tampilan', 'en': 'view'}, ic='V'))
    secs = [('s-subdial', 'Subdial — 4 angka', 'Subdial — 4 figures'),
            ('s-pengalaman', 'Jembatan & roda gigi — pengalaman', 'Bridges & wheels — experience'),
            ('s-keahlian', 'Rubis — keahlian', 'Jewels — skills'),
            ('s-komplikasi', 'Komplikasi — proyek', 'Complications — projects'),
            ('s-sertifikat', 'Sertifikat keaslian', 'Certificates of authenticity'),
            ('s-pelat', 'Pelat grafit — pendidikan, bahasa', 'Graphite plates — education, languages'),
            ('s-kontak', 'Registre & remontoir — kontak', 'Register & winding — contact')]
    for sid, ti, te in secs:
        items.append(dict(k='sec', id=sid, t={'id': ti, 'en': te}, sb={'id': 'bagian', 'en': 'section'}, ic='&sect;'))
    for p in PROJECTS:
        items.append(dict(k='proj', id=p['slug'], t={'id': p['ti'], 'en': p['te']},
                          sb={'id': 'N\u00b0 ' + p['no'] + ' \u00b7 ' + p['comp'], 'en': 'N\u00b0 ' + p['no'] + ' \u00b7 ' + p['comp']}, ic='N\u00b0'))
    for _t, _te, its in SKILLS:
        for key, si, se in its:
            items.append(dict(k='skill', id=key, t={'id': si, 'en': se}, sb={'id': 'keahlian', 'en': 'skill'}, ic='\u25c6'))
    for i, c in enumerate(CERTS):
        items.append(dict(k='cert', id=str(i), i=i, t={'id': c['t'], 'en': c['t']},
                          sb={'id': c['k'] + ' \u00b7 PDF', 'en': c['k'] + ' \u00b7 PDF'}, ic='C'))
    items.append(dict(k='link', id='cvpdf', href=CV_PDF, t={'id': 'Unduh CV (PDF)', 'en': 'Download CV (PDF)'}, sb={'id': 'berkas', 'en': 'file'}, ic='\u2197'))
    items.append(dict(k='link', id='github', href=GH, t={'id': 'GitHub — LIinz27', 'en': 'GitHub — LIinz27'}, sb={'id': 'tautan', 'en': 'link'}, ic='\u2197'))
    for it in items:
        it['q'] = it['t']['id'] + ' ' + it['t']['en'] + ' ' + (it.get('sb', {}).get('id', ''))
    return json.dumps(items, ensure_ascii=False).replace('</', '<\\/')


def home_view(lang, view):
    hid = '' if view == 'home' else ' hidden'
    return ('<section class="view" id="v-home" data-view="home"%s>' % hid
            + hero_html(lang)
            + '<div class="wrap">' + sections_html() + '</div></section>')


def head(lang, view, title, desc, pair, path):
    alt = {'id': 'id_ID', 'en': 'en_US'}[lang]
    alt2 = {'id': 'en_US', 'en': 'id_ID'}[lang]
    out = [
        '<!doctype html>',
        '<html lang="%s" data-view="%s">' % (lang, view),
        '<head>',
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<title>%s</title>' % t(title),
        '<meta name="description" content="%s">' % a(desc),
        '<meta name="color-scheme" content="dark">',
        '<meta name="theme-color" content="#0A0A0C">',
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
        '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">',
    ]
    for f in FONT_PRELOAD:
        out.append('<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin>' % f)
    out += [
        "<script>document.documentElement.className+=' js';</script>",
        '<link rel="stylesheet" href="%s">' % asset("assets/css/kaliber.css"),
        '<script src="%s" defer></script>' % asset("assets/js/kaliber.js"),
        '</head>',
    ]
    return '\n'.join(out)


def page_doc(path, lang, view, title, desc, pair, cur_path):
    body = (header_html(view, lang)
            + '<aside class="rail" aria-hidden="true">' + rail_svg() + '</aside>'
            + '<main id="main">'
            + home_view(lang, view) + proyek_view(hidden=(view != 'proyek')) + cv_view(hidden=(view != 'cv')) + '</main>'
            + footer_html())
    return '\n'.join([
        head(lang, view, title, desc, pair, cur_path),
        '<body>',
        '<a class="skip" href="#main">%s</a>' % L('Lewati ke isi', 'Skip to content'),
        '<div class="page" id="page">',
        body,
        '</div>',
        overlays_html(),
        '<script type="application/json" id="jdata">%s</script>' % jdata(),
        '<script type="application/json" id="pdata">%s</script>' % pdata(),
        '<script type="application/json" id="mdata">%s</script>' % json.dumps(META, ensure_ascii=False).replace('</', '<\\/'),
        '</body>',
        '</html>',
        '',
    ])


def edial_svg():
    """Dial berhenti untuk halaman error: pusat (230,230), case r 200."""
    g = []
    g.append('<defs>'
             '<radialGradient id="dialGrad" cx="50%" cy="42%" r="62%"><stop offset="0" stop-color="#17171D"/><stop offset=".6" stop-color="#0C0C10"/><stop offset="1" stop-color="#060609"/></radialGradient>'
             '<linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8C7442"/><stop offset=".34" stop-color="#D4BC8B"/><stop offset=".6" stop-color="#F0E0B6"/><stop offset="1" stop-color="#9C8350"/></linearGradient>'
             '<pattern id="guil" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(18)"><path d="M0 5 L5 0 L10 5 L5 10 Z" fill="none" stroke="#D4BC8B" stroke-opacity=".3" stroke-width=".55"/></pattern>'
             '<clipPath id="eHeart"><circle cx="230" cy="358" r="28"/></clipPath>'
             '</defs>')
    g.append('<g id="eShake">')
    g.append('<circle cx="230" cy="230" r="200" fill="#0B0B0E"/>')
    g.append('<circle class="case" cx="230" cy="230" r="200"/>')
    g.append('<circle class="bezel" cx="230" cy="230" r="193"/>')
    g.append('<circle class="face" cx="230" cy="230" r="190"/>')
    g.append('<circle cx="230" cy="230" r="187" fill="url(#guil)"/>')
    g.append('<circle cx="230" cy="230" r="106" fill="#0C0C10"/>')
    g.append('<circle class="ringline" cx="230" cy="230" r="106"/>')
    g.append('<circle class="ringline" cx="230" cy="230" r="187"/>')
    tk = []
    for i in range(60):
        a = i * 6
        if i % 5 == 0:
            tk.append('<line class="mtick m5" x1="230" y1="40" x2="230" y2="55" transform="rotate(%d 230 230)"/>' % a)
        else:
            tk.append('<line class="mtick" x1="230" y1="42" x2="230" y2="50" transform="rotate(%d 230 230)"/>' % a)
    g.append(''.join(tk))
    idx = []
    for h in range(12):
        if h in (3, 6, 9):
            continue
        if h == 0:
            idx.append('<rect class="idx" x="219" y="64" width="5.5" height="26" rx="1" transform="rotate(0 230 230)"/>')
            idx.append('<rect class="idx" x="235.5" y="64" width="5.5" height="26" rx="1" transform="rotate(0 230 230)"/>')
        else:
            idx.append('<rect class="idx" x="226.5" y="64" width="6.5" height="26" rx="1" transform="rotate(%d 230 230)"/>' % (h * 30))
    g.append(''.join(idx))
    g.append('<text class="sig" x="230" y="164" text-anchor="middle">DASRIL</text>')
    g.append('<text class="sig2" x="230" y="179" text-anchor="middle">CAL. DSR-01</text>')
    g.append('<text class="sig2" x="230" y="310" text-anchor="middle">28 800 A/h</text>')
    g.append('<rect class="apl" x="324" y="217" width="64" height="26" rx="2"/>')
    g.append('<text class="apt" id="eApt" x="356" y="234">ERR 404</text>')
    g.append('<rect class="apl" x="72" y="217" width="64" height="26" rx="2"/>')
    g.append('<text class="apt" x="104" y="234">STOP</text>')
    g.append('<circle cx="230" cy="358" r="32" fill="#060609"/>')
    g.append('<circle cx="230" cy="358" r="32" fill="none" stroke="#5A5340" stroke-width="1"/>')
    g.append('<g clip-path="url(#eHeart)">')
    g.append('<g id="eEsc"><path class="esc-s" d="%s"/><circle cx="230" cy="358" r="12" fill="none" stroke="#8A7448" stroke-width=".8"/><circle cx="230" cy="358" r="4.5" fill="none" stroke="#8A7448" stroke-width=".8"/></g>'
             % gear(230, 358, 23, 17.5, 15))
    g.append('<circle cx="230" cy="358" r="2.6" fill="#B4253B"/>')
    g.append('<g id="eFork" transform="rotate(-8 230 334)"><path class="fork" d="M230 328 L238 336 L233 341 L233 346 L227 346 L227 341 L222 336 Z"/></g>')
    g.append('</g>')
    g.append('<circle id="eJam" class="jam" cx="230" cy="358" r="37" opacity="1"/>')
    g.append('<g id="eHr" transform="rotate(0 230 230)"><path class="hand" d="M225.6 244 L228.3 154 L230 145 L231.7 154 L234.4 244 L230 250 Z"/></g>')
    g.append('<g id="eMin" transform="rotate(0 230 230)"><path class="hand" d="M226.6 248 L228.8 122 L230 110 L231.2 122 L233.4 248 L230 254 Z"/></g>')
    g.append('<g id="eSec" transform="rotate(0 230 230)"><line class="sec-h" x1="230" y1="264" x2="230" y2="74"/><circle class="sec-r" cx="230" cy="264" r="5.5"/><circle class="sec-r" cx="230" cy="90" r="3.5"/></g>')
    g.append('<circle class="cap1" cx="230" cy="230" r="8"/><circle class="cap2" cx="230" cy="230" r="3"/>')
    g.append('<g id="eCrown" transform="rotate(0 451 230)"><rect x="426" y="216" width="14" height="28" rx="2" fill="url(#gold)" stroke="#5A5340" stroke-width=".5"/><rect x="438" y="202" width="18" height="56" rx="5.5" fill="url(#gold)" stroke="#5A5340" stroke-width=".5"/><path d="M444 207 V253 M449 207 V253 M454 207 V253" fill="none" stroke="#5A5340" stroke-width="1.1"/></g>')
    g.append('</g>')
    return '<svg id="eDial" viewBox="0 0 520 460" aria-hidden="true">%s</svg>' % ''.join(g)


def by_code(code):
    for c in ERR_CODES:
        if c['code'] == code:
            return c
    return ERR_CODES[0]


def error_doc(code):
    c0 = by_code(code)
    title = '%s \u2014 %s \u00b7 Muhammad Dasril Asdar' % (code, c0['ti'])
    desc = 'Halaman error %s \u2014 Muhammad Dasril Asdar.' % code
    codes_chip = ''.join(
        f'<button class="ecode" type="button" data-code="{c["code"]}" aria-pressed="{"true" if c["code"] == code else "false"}">{c["code"]}</button>'
        for c in ERR_CODES)
    data = json.dumps([dict(code=c['code'], t={'id': c['ti'], 'en': c['te']}, p={'id': c['pi'], 'en': c['pe']},
                            s={'id': c['si'], 'en': c['se']}, beat=c['beat'], secDeg=c['secDeg'],
                            escDeg=c['escDeg'], forkDeg=c['forkDeg']) for c in ERR_CODES],
                      ensure_ascii=False).replace('</', '<\\/')
    head_lines = [
        '<!doctype html>',
        '<html lang="id" data-code="%s">' % code,
        '<head>',
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<title>%s</title>' % t(title),
        '<meta name="description" content="%s">' % a(desc),
        '<meta name="robots" content="noindex">',
        '<meta name="color-scheme" content="dark">',
        '<meta name="theme-color" content="#0A0A0C">',
        '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">',
    ]
    for f in FONT_PRELOAD:
        head_lines.append('<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin>' % f)
    head_lines += [
        "<script>document.documentElement.className+=' js';</script>",
        '<link rel="stylesheet" href="%s">' % asset("assets/css/kaliber.css"),
        '<script src="%s" defer></script>' % asset("assets/js/kaliber-err.js"),
        '</head>',
    ]
    body = [
        '<body>',
        '<a class="skip" href="#main">%s</a>' % L('Lewati ke isi', 'Skip to content'),
        '<div class="page" id="page">',
        '  <header class="hdr" id="hdr">',
        '    <div class="hdr-in">',
        '      <a class="brand" href="/">',
        '        %s' % brandmark(),
        '        <span class="brand-t"><b>DASRIL</b><i>CAL. DSR-01</i></span>',
        '      </a>',
        '      <span class="hdr-sig" aria-hidden="true">SHEET 00 &middot; CALIBRE NOT FOUND</span>',
        '      <div class="tools" style="margin-left:auto">',
        '        <div class="seg" role="group" aria-label="Bahasa / Language">',
        '          <button class="langbtn" type="button" data-lang="id" aria-pressed="true">ID</button>',
        '          <button class="langbtn" type="button" data-lang="en" aria-pressed="false">EN</button>',
        '        </div>',
        '      </div>',
        '    </div>',
        '  </header>',
        '  <main id="main">',
        '    <div class="er-grid">',
        '      <div>',
        '        <p class="er-plate">CALIBRE NOT FOUND</p>',
        '        <p class="er-code tnum" id="erCode">%s</p>' % code,
        '        <h1 class="er-t" id="erT">%s</h1>' % c0['ti'],
        '        <p class="er-p" id="erP">%s</p>' % c0['pi'],
        '        <div class="er-codes" role="group" aria-label="Kode jawaban HTTP / HTTP response codes">%s</div>' % codes_chip,
        '        <p class="er-read" role="status" aria-live="polite" id="erState"></p>',
        '        <div class="er-cta">',
        '          <a class="btn btn-pri" href="/" data-l="id">Kembali ke beranda <span class="arr" aria-hidden="true">&rarr;</span></a>',
        '          <a class="btn btn-pri" href="/en/" data-l="en">Back to home <span class="arr" aria-hidden="true">&rarr;</span></a>',
        '          <button class="btn" type="button" id="replay">%s%s</button>' % (ic('replay'), L('Putar ulang mesin', 'Rewind the movement')),
        '        </div>',
        '      </div>',
        '      <div class="er-side">',
        '        %s' % edial_svg(),
        '        <p class="er-cap">%s</p>' % L('MESIN BERHENTI &middot; GIGI MACET', 'MOVEMENT STOPPED &middot; GEARS JAMMED'),
        '        <p class="er-note">%s</p>' % L('Satu templat untuk 403, 404, 410, 500, 502, 503 &mdash; pilih kodenya di atas atau pakai ?code=404.', 'One template for 403, 404, 410, 500, 502, 503 &mdash; pick a code above or use ?code=404.'),
        '      </div>',
        '    </div>',
        '  </main>',
        '  <footer class="ftr">',
        '    <div class="ftr-in">',
        '      <span><b>SHEET 00</b> &middot; %s</span>' % L('GALAT KALIBER', 'CALIBRE FAULT'),
        '      <span>&copy; 2026 Muhammad Dasril Asdar</span>',
        '      <span>dasril.my.id</span>',
        '      <span class="sp">%s</span>' % L('KALIBER FIKTIF &mdash; BAGIAN DARI KONSEP DESAIN', 'FICTIONAL CALIBRE &mdash; PART OF THE DESIGN CONCEPT'),
        '    </div>',
        '  </footer>',
        '</div>',
        '<script type="application/json" id="erdata">%s</script>' % data,
        '</body>',
        '</html>',
        '',
    ]
    return '\n'.join(head_lines + body)


def main():
    for path, lang, view, title, desc, pair, cur in PAGES:
        out = ROOT / path
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page_doc(path, lang, view, title, desc, pair, cur), encoding='utf-8')
        print('tulis', path)
    for c in ERR_CODES:
        out = ROOT / ('%s.html' % c['code'])
        out.write_text(error_doc(c['code']), encoding='utf-8')
        print('tulis', out.name)


if __name__ == '__main__':
    main()
