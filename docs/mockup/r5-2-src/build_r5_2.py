#!/usr/bin/env python3
"""Bangun r5-2 (PETA PELAYARAN) + halaman error 403-503 dari r5-2-src.

Jalankan: python3 build_r5_2.py [out_dir]
Menulis: r5-2.html, r5-2-error.html
Satu berkas mandiri: CSS (font base64) + SVG + JS di-inline. Tanpa library JS.
"""
import base64
import json
import pathlib
import sys

SRC = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else SRC.parent
OUT.mkdir(exist_ok=True, parents=True)

CV_PDF = 'https://dasril.my.id/assets/cv/cv-dasril-2026-12.pdf'
MAIL = 'dasril.hasdar27@gmail.com'
GH = 'https://github.com/LIinz27'
PDF = '../../assets/sertifikat/'


def L(ii, ee):
    return f'<span data-l="id">{ii}</span><span data-l="en">{ee}</span>'


def font_css():
    faces = [
        ('Marcellus', 'marcellus-400.woff2', '400'),
        ('Barlow Semi Condensed', 'barlow-sc-400.woff2', '400'),
        ('Barlow Semi Condensed', 'barlow-sc-500.woff2', '500'),
        ('DM Mono', 'dm-mono-400.woff2', '400'),
        ('DM Mono', 'dm-mono-500.woff2', '500'),
    ]
    out = []
    for fam, fn, wt in faces:
        b = base64.b64encode((SRC / 'fonts' / fn).read_bytes()).decode()
        out.append("@font-face{font-family:'%s';src:url(data:font/woff2;base64,%s) format('woff2');font-weight:%s;font-style:normal;font-display:swap}" % (fam, b, wt))
    return '\n'.join(out) + '\n'


CSS = ''
for _p in ('r5a.css', 'r5b.css', 'r5c.css'):
    CSS += (SRC / _p).read_text(encoding='utf-8') + '\n'
CSS = font_css() + CSS
JS = (SRC / 'r5.js').read_text(encoding='utf-8')
ERR_JS = (SRC / 'r5-err.js').read_text(encoding='utf-8')

# ------------------------------------------------------------------ konten nyata

STATS = [
    dict(k='S-01', jump='#s-log', unit=('titik', 'endpoints'),
         num='<b class="snd-n tnum" data-cnt="100" data-suf="+">100+</b>',
         li='kamera CCTV terpasang di puluhan klien', le='CCTV cameras installed across dozens of clients',
         mi='ke pengalaman', me='to experience'),
    dict(k='S-02', jump='#s-log', unit=('kasus', 'cases'),
         num='<b class="snd-n tnum"><span data-cnt="20">20</span>&ndash;<span data-cnt="40">40</span></b>',
         li='perbaikan PC di lokasi klien', le='PC repair cases at client sites',
         mi='ke pengalaman', me='to experience'),
    dict(k='S-03', jump='#s-piagam', unit=('NO. 2602NA6309', 'NO. 2602NA6309'),
         num='<b class="snd-n sm tnum">MTCNA</b>',
         li='aktif Feb 2026 &ndash; Feb 2029', le='valid Feb 2026 &ndash; Feb 2029',
         mi='ke piagam', me='to certificates'),
    dict(k='S-04', jump='#s-nota', unit=('/ 4.00', '/ 4.00'),
         num='<b class="snd-n tnum" data-cnt="3.61" data-dec="2">3.61</b>',
         li='IPK S1 Informatika', le='Informatics GPA',
         mi='ke nota', me='to notes'),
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

# waypoint peta (peta skematik; hanya koordinat Makassar yang nyata)
WPS = [
    dict(x=196, y=260, dx=16, dy=-10),
    dict(x=300, y=316, dx=16, dy=22),
    dict(x=392, y=214, dx=16, dy=-10),
    dict(x=500, y=286, dx=16, dy=22),
    dict(x=590, y=175, dx=16, dy=-10),
    dict(x=700, y=228, dx=16, dy=8),
]
ORIG = (96, 316)

PROJECTS = [
    dict(no='T-01', slug='kedaiin', cats=['web'], year='2026',
         ti='Kedaiin POS', te='Kedaiin POS', ri='Pembuat produk POS', re_='POS product maker',
         si='Aplikasi kasir (point of sale); repositori publik Kedaiin-release memuat feed pembaruan rilis, kode aplikasi bersifat privat.',
         se='Point-of-sale app; the public Kedaiin-release repository carries the release update feed, the application code stays private.',
         li='Aplikasi kasir (point of sale) untuk resto: aplikasi tablet pelayan dan PC kasir/pelayan, plus server di PC resto. Pembaruan lewat feed publik update.json (versi, sha256, URL paket); resto tetap jalan penuh tanpa internet. Kode aplikasi tidak dipublikasikan; repo Kedaiin-release hanya memuat feed dan paket rilis.',
         le='Point-of-sale app for restaurants: a waiter tablet app and a cashier/waiter PC app, plus a server on the restaurant PC. Updates through the public update.json feed (version, sha256, package URL); the restaurant keeps running fully offline. Application code is not published; the Kedaiin-release repo only carries the feed and release packages.',
         repo='https://github.com/LIinz27/Kedaiin-release', labi='repo Kedaiin-release', labe='Kedaiin-release repo',
         stack='POS / feed rilis'),
    dict(no='T-02', slug='pc-monitor', cats=['web', 'infra'], year='2026',
         ti='PC Monitor', te='PC Monitor', ri='Pemantau PC &amp; server', re_='PC &amp; server monitor',
         si='Alat pemantauan kondisi PC dan server, ditulis dalam TypeScript dengan Next.js.',
         se='PC and server condition monitoring tool, written in TypeScript with Next.js.',
         li='Alat pemantauan kondisi PC dan server, ditulis dalam TypeScript dengan Next.js.',
         le='PC and server condition monitoring tool, written in TypeScript with Next.js.',
         repo='https://github.com/LIinz27/pc-monitor', labi='repo pc-monitor', labe='pc-monitor repo',
         stack='TypeScript / Next.js'),
    dict(no='T-03', slug='sceatt', cats=['android'], year='2026',
         ti='Sceatt', te='Sceatt', ri='Aplikasi keuangan pribadi, Android', re_='Personal finance app, Android',
         si='Aplikasi Android pencatatan keuangan pribadi: inti Rust dengan antarmuka WebView.',
         se='Personal finance tracking Android app: Rust core with a WebView interface.',
         li='Aplikasi Android pencatatan keuangan pribadi: dompet harian, kepemilikan emas UBS, dan simpanan berbunga. Offline-first: data tinggal di SQLite HP; koneksi keluar hanya untuk mengambil harga emas. Inti Rust (JNI) dengan antarmuka WebView; dibangun tanpa Gradle.',
         le='Personal finance Android app: daily wallets, UBS gold holdings, and interest-bearing savings. Offline-first: data stays on-device SQLite; the only outbound connection fetches gold prices. Rust core (JNI) with a WebView interface; built without Gradle.',
         repo='https://github.com/LIinz27/sceatt', labi='repo sceatt', labe='sceatt repo',
         stack='Rust / WebView / SQLite'),
    dict(no='T-04', slug='race-engineer', cats=['python'], year='2026',
         ti='Race Engineer', te='Race Engineer', ri='Tool Python', re_='Python tool',
         si='Dashboard telemetri F1 real-time untuk balapan.',
         se='Real-time F1 telemetry dashboard for races.',
         li='Dashboard telemetri F1 real-time: data balapan langsung dengan tata letak yang terbaca sekilas. Arsitektur client/server terpisah: tampilan dan pengumpul data bisa berjalan di mesin berbeda. Mendukung F1 2023, 2024, dan 2025; berdasarkan proyek Pits n\u2019 Giggles (kredit di README).',
         le='Real-time F1 telemetry dashboard: live race data in a layout readable at a glance. Separate client/server architecture: display and data collector can run on different machines. Supports F1 2023, 2024, and 2025; based on the Pits n\u2019 Giggles project (credited in the README).',
         repo='https://github.com/LIinz27/race-engineer', labi='repo race-engineer', labe='race-engineer repo',
         stack='Python'),
    dict(no='T-05', slug='code-turnitin', cats=['web', 'python'], year='2025\u20132026',
         ti='Code-Turnitin', te='Code-Turnitin', ri='Fullstack Developer, skripsi', re_='Fullstack developer, thesis',
         si='Sistem deteksi kemiripan source code (Winnowing + Jaccard Similarity): backend Python/Flask dengan rolling hash Rabin-Karp, antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js).',
         se='Source-code similarity detection system (Winnowing + Jaccard similarity): Python/Flask backend with Rabin-Karp rolling hash, two-column comparison interface (Tailwind CSS, Alpine.js).',
         li='Sistem deteksi kemiripan source code dengan algoritma Winnowing dan Jaccard Similarity. Backend Python/Flask dengan rolling hash Rabin-Karp; antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js). Diuji pada 97 repositori (Java, JavaScript, Python), di bawah 10 ms per komparasi.',
         le='Source-code similarity detection system using Winnowing and Jaccard similarity. Python/Flask backend with Rabin-Karp rolling hash; two-column comparison interface (Tailwind CSS, Alpine.js). Tested on 97 repositories (Java, JavaScript, Python), under 10 ms per comparison.',
         repo='https://github.com/LIinz27/Code-Turnitin', labi='repo Code-Turnitin', labe='Code-Turnitin repo',
         stack='Python / Flask / Tailwind / Alpine'),
    dict(no='T-06', slug='portfolio', cats=['web', 'infra'], year='2026',
         ti='Situs Portofolio (dasril.my.id)', te='Portfolio site (dasril.my.id)', ri='Developer &amp; Infrastruktur', re_='Developer &amp; infrastructure',
         si='Situs statis dwibahasa ID/EN, di-host sendiri: nginx di VM Proxmox VE + Cloudflare Tunnel.',
         se='Bilingual ID/EN static site, self-hosted: nginx on a Proxmox VE VM + Cloudflare Tunnel.',
         li='Situs statis dwibahasa ID/EN, tema gelap: GSAP, Lenis, dan Three.js (topologi 3D WebGL) di-vendor lokal dan dibundel dengan esbuild. Di-host sendiri: nginx di VM Proxmox VE, diekspos lewat Cloudflare Tunnel (DNS apex/www di Cloudflare), unit systemd. Tanpa port forward router; PDF CV dan sertifikat disajikan sebagai aset statis. Konten tetap terbaca penuh tanpa JS dan di bawah 980 px (SVG topologi statis).',
         le='Bilingual ID/EN static site, dark theme only: GSAP, Lenis, and Three.js (3D WebGL topology) vendored locally and bundled with esbuild. Self-hosted: nginx on a Proxmox VE VM, exposed through Cloudflare Tunnel (apex/www DNS on Cloudflare), systemd units. No router port forwarding; the CV PDF and certificates are served as static assets. Content stays fully readable without JS and below 980px (static topology SVG).',
         repo='https://github.com/LIinz27/portfolio', labi='repo portfolio', labe='portfolio repo',
         stack='HTML / CSS / JS / nginx / Cloudflare Tunnel'),
]

FILTERS = [('all', 'Semua', 'All', 6), ('web', 'Web', 'Web', 4), ('python', 'Python', 'Python', 2),
           ('android', 'Android', 'Android', 1), ('infra', 'Infrastruktur', 'Infrastructure', 2)]

CERTS = [
    dict(k='C-01', t='MTCNA',
         pi='MikroTik Certified Network Associate. No. 2602NA6309 (Februari 2026 &ndash; Februari 2029).',
         pe='MikroTik Certified Network Associate. No. 2602NA6309 (February 2026 &ndash; February 2029).',
         links=[('mtcna.pdf', 'Lihat PDF', 'View PDF')]),
    dict(k='C-02', t='EF SET Certificate',
         pi='English C1 Advanced, skor 66/100 (2022).', pe='English C1 Advanced, score 66/100 (2022).',
         links=[('ef-set-c1-advanced.pdf', 'Lihat PDF', 'View PDF')]),
    dict(k='C-03', t='Oracle Academy',
         pi='Java Foundations (2022) dan Database Programming with SQL (2023).',
         pe='Java Foundations (2022) and Database Programming with SQL (2023).',
         links=[('oracle-java-foundations.pdf', 'Java Foundations', 'Java Foundations'),
                ('oracle-database-sql.pdf', 'Database SQL', 'Database SQL')]),
    dict(k='C-04', t='Digitalent VSGA',
         pi='Junior Web Administrator, Kominfo/BBP3SDM Makassar (2024, 24 jam pelatihan).',
         pe='Junior Web Administrator, Kominfo/BBP3SDM Makassar (2024, 24 training hours).',
         links=[('vsga-junior-web-administrator.pdf', 'Lihat PDF', 'View PDF')]),
    dict(k='C-05', t='Prokerna',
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
    dict(idx=0, org='Prima Karya', wi='sejak Des 2025', we='since Dec 2025', where_i='Makassar', where_e='Makassar',
         ri='Teknisi IT Support &amp; Jaringan', re_='IT support &amp; network technician',
         tag_i='aktif', tag_e='active',
         bi=[
             ('Memasang dan mengonfigurasi lebih dari 100 titik CCTV (kamera, NVR, jalur jaringan) untuk puluhan klien perusahaan dan retail.',
              'Installed and configured 100+ CCTV endpoints (cameras, NVR, network cabling) for dozens of corporate and retail clients.'),
             ('Menyelesaikan 20&ndash;40 kasus perbaikan PC di lokasi klien (hardware, software, konektivitas).',
              'Resolved 20&ndash;40 PC repair cases at client sites (hardware, software, connectivity).'),
             ('Membangun jaringan LAN/WLAN klien, instalasi Windows, dan pembaruan aplikasi pendukung.',
              'Built client LAN/WLAN networks, installed Windows, and updated supporting applications.'),
         ]),
    dict(idx=1, org='PT Sinar Galesong Pratama', wi='Okt&ndash;Des 2024', we='Oct&ndash;Dec 2024', where_i='Makassar', where_e='Makassar',
         ri='Web Developer &amp; IT Support Intern', re_='Web developer &amp; IT support intern',
         tag_i='selesai', tag_e='closed',
         bi=[
             ('Mengembangkan website portofolio berbasis PHP Laravel untuk operasional tim sales.',
              'Developed a PHP Laravel portfolio website for the sales team operations.'),
             ('Menangani IT support harian karyawan (hardware &amp; software) serta mengelola kode dengan Git/GitHub.',
              'Handled daily employee IT support (hardware &amp; software) and managed code with Git/GitHub.'),
         ]),
]

# rute log pelayaran: 6 waypoint
LEGS = [
    dict(yr='2020', ti='SMK Muhammadiyah 2 Bontoala', te='SMK Muhammadiyah 2 Bontoala',
         ri='Makassar &middot; lulus 2020', re_='Makassar &middot; graduated 2020', job=None, tag=None, bs=None,
         pi='Pendidikan menengah di Makassar, jalur awal ke jaringan dan komputer.', pe='Secondary school in Makassar, the first leg into networks and computers.'),
    dict(yr='2022', ti='EF SET Certificate', te='EF SET Certificate',
         ri='English C1 Advanced &middot; 66/100', re_='English C1 Advanced &middot; 66/100', job=None, tag=None, bs=None,
         pi='Sertifikasi bahasa Inggris tingkat C1 (Advanced).', pe='English language certification at C1 (Advanced).'),
    dict(yr='2024', ti='PT Sinar Galesong Pratama', te='PT Sinar Galesong Pratama',
         ri='', re_='', job=1, tag=None, bs='job', pi='', pe=''),
    dict(yr='2025', ti='Prima Karya', te='Prima Karya',
         ri='', re_='', job=0, tag=('aktif', 'aktif'), bs='job', pi='', pe=''),
    dict(yr='2026', ti='Universitas Muhammadiyah Makassar', te='Universitas Muhammadiyah Makassar',
         ri='S1 Informatika &middot; lulus Jan 2026 &middot; IPK 3.61', re_='Bachelor of Informatics &middot; graduated Jan 2026 &middot; GPA 3.61',
         job=None, tag=None, bs=None, pi='Skripsi: Code-Turnitin &mdash; detektor kemiripan source code.', pe='Thesis: Code-Turnitin &mdash; source-code similarity detector.'),
    dict(yr='kini', ti='Rute berlanjut', te='The route continues',
         ri='On-call &middot; 6 proyek publik &middot; github/LIinz27', re_='On-call &middot; 6 public projects &middot; github/LIinz27',
         job=None, tag=None, bs=None, pi='Terbuka untuk pekerjaan IT support, jaringan, dan pengembangan web di Makassar dan sekitarnya.', pe='Open to IT support, networking, and web development work in and around Makassar.'),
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
         pi='Membangun situs statis dwibahasa ID/EN bertema gelap dengan animasi GSAP/Lenis dan topologi 3D WebGL Three.js (library di-vendor lokal, build esbuild), serta hosting sendiri: VM Linux (Ubuntu) + nginx + Cloudflare Tunnel, DNS apex/www di Cloudflare, unit systemd.',
         pe='Built a dark-only bilingual ID/EN static site with GSAP/Lenis animation and a 3D WebGL topology (Three.js), libraries vendored locally with an esbuild build step, and self-hosted it: Linux VM (Ubuntu) + nginx + Cloudflare Tunnel, apex/www DNS on Cloudflare, systemd units.',
         ni='', ne='', url='https://github.com/LIinz27/portfolio', lab='github/LIinz27/portfolio'),
    dict(ti='Race Engineer: Telemetri F1', te='Race Engineer: F1 telemetry',
         ri='Tool Python, Proyek Pribadi', re_='Python tool, personal project',
         pi='Dashboard telemetri F1 real-time, arsitektur client/server terpisah; mendukung F1 2023&ndash;2025, berdasarkan proyek Pits n\u2019 Giggles (kredit di README).',
         pe='Real-time F1 telemetry dashboard with a separate client/server architecture; supports F1 2023&ndash;2025, based on the Pits n\u2019 Giggles project (credited in the README).',
         ni='', ne='', url='https://github.com/LIinz27/race-engineer', lab='github/LIinz27/race-engineer'),
]

ERR_CODES = [
    dict(code='404', ti='Belum dipetakan.', te='Uncharted.',
         pi='Alamat yang kamu buka belum pernah dipetakan di sini. Rute berhenti sebelum halaman terakhir.',
         pe='The address you opened was never charted here. The route stops before the final page.',
         ei='berhenti sebelum halaman', ee='stops before the page', stop=4),
    dict(code='403', ti='Area terlarang.', te='Restricted anchorage.',
         pi='Alamat ini ada di peta, tetapi berlabuh di sini tidak diizinkan untukmu.',
         pe='This address is on the chart, but anchoring here is not permitted for you.',
         ei='ditahan di gerbang', ee='held at the gate', stop=2),
    dict(code='410', ti='Dihapus dari peta.', te='Struck from the chart.',
         pi='Halaman ini pernah ada, lalu dicoret lewat Notice to Mariners dan tidak diterbitkan lagi.',
         pe='This page once existed, then was struck by a Notice to Mariners and is no longer published.',
         ei='dicoret dari peta', ee='struck from the chart', stop=4),
    dict(code='500', ti='Suara kedalaman gagal.', te='The sounding failed.',
         pi='Permintaanmu sampai di situs, tetapi pengukuran di dalam gagal diselesaikan.',
         pe='Your request reached the site, but the sounding could not be completed.',
         ei='gagal di hop 3', ee='failed at hop 3', stop=3),
    dict(code='502', ti='Stasiun pasang diam.', te='The tide station is silent.',
         pi='Situs menerima permintaan, tetapi tidak ada jawaban dari bagian di belakangnya.',
         pe='The site received the request, but nothing answered from behind it.',
         ei='tidak ada jawaban di hop 3', ee='no answer at hop 3', stop=3),
    dict(code='503', ti='Pelabuhan tutup.', te='Harbour closed.',
         pi='Situs sedang dirawat atau kelebihan muatan. Coba lagi beberapa menit lagi.',
         pe='The site is under maintenance or overloaded. Try again in a few minutes.',
         ei='menunggu di hop 3', ee='waiting at hop 3', stop=3),
]

ERR_NODES = [
    ('01', 'ANDA', 'YOU', 'peramban', 'browser'),
    ('02', 'GERBANG', 'GATE', 'Cloudflare Tunnel', 'Cloudflare Tunnel'),
    ('03', 'SITUS', 'SITE', 'nginx', 'nginx'),
    ('04', 'HALAMAN', 'PAGE', 'berkas halaman', 'page file'),
]


def jdata():
    d = dict(
        projects=[dict(slug=p['slug'], no=p['no'], year=p['year'], cats=p['cats'], stack=p['stack'], repo=p['repo'],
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
    for vid, ti, te in (('home', 'Beranda', 'Home'), ('proyek', 'Proyek', 'Projects'), ('cv', 'Lembar CV', 'CV sheet')):
        items.append(dict(k='view', id=vid, t={'id': ti, 'en': te}, sb={'id': 'tampilan', 'en': 'view'}, ic='V'))
    secs = [('top', 'Peta utama (atas)', 'Main chart (top)'),
            ('s-sounding', 'Sounding — 4 angka ukur', 'Soundings — 4 figures'),
            ('s-log', 'Log pelayaran — pengalaman', 'Voyage log — experience'),
            ('s-lapisan', 'Lapisan peta — keahlian', 'Chart layers — skills'),
            ('s-pelabuhan', 'Pelabuhan — proyek', 'Harbours — projects'),
            ('s-piagam', 'Piagam — sertifikat', 'Certificates — charters'),
            ('s-nota', 'Nota — pendidikan, bahasa', 'Notes — education, languages'),
            ('s-sinyal', 'Sinyal & manifes — kontak', 'Signal & manifest — contact')]
    for sid, ti, te in secs:
        items.append(dict(k='sec', id=sid, t={'id': ti, 'en': te}, sb={'id': 'bagian', 'en': 'section'}, ic='&#167;'))
    for p in PROJECTS:
        items.append(dict(k='proj', id=p['slug'], t={'id': p['ti'], 'en': p['te']},
                          sb={'id': p['no'] + ' · ' + p['year'], 'en': p['no'] + ' · ' + p['year']}, ic='T'))
    for _g, _ge, items_ in SKILLS:
        for key, si, se in items_:
            items.append(dict(k='skill', id=key, t={'id': si, 'en': se}, sb={'id': 'keahlian', 'en': 'skill'}, ic='K'))
    for i, c in enumerate(CERTS):
        items.append(dict(k='cert', id=str(i), i=i, t={'id': c['t'], 'en': c['t']},
                          sb={'id': c['k'] + ' · PDF', 'en': c['k'] + ' · PDF'}, ic='C'))
    for it in items:
        tt = it['t']['id'] + ' ' + it['t']['en']
        it['q'] = tt
    return json.dumps(items, ensure_ascii=False).replace('</', '<\\/')


# ------------------------------------------------------------------ komponen HTML

def logo_svg(cls='brand-m'):
    return ('<svg class="%s" viewBox="0 0 32 32" aria-hidden="true" fill="none">'
            '<circle cx="16" cy="16" r="14.3" stroke="currentColor" stroke-width="1.15"/>'
            '<circle cx="16" cy="16" r="10.8" stroke="currentColor" stroke-width=".7" stroke-dasharray="1.2 2.4" opacity=".7"/>'
            '<path d="M16 4.6 L17.7 14.3 L27.4 16 L17.7 17.7 L16 27.4 L14.3 17.7 L4.6 16 L14.3 14.3 Z" fill="currentColor"/>'
            '<circle cx="16" cy="16" r="2.1" fill="var(--paper)"/>'
            '</svg>') % cls


def icon(name):
    s = ('<svg viewBox="0 0 24 24" aria-hidden="true" stroke-linecap="round" stroke-linejoin="round">')
    if name == 'search':
        return '<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="M16 16 L20.5 20.5"/></svg>'
    if name == 'plus':
        return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>'
    if name == 'minus':
        return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14"/></svg>'
    if name == 'reset':
        return '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="4.5" y="4.5" width="15" height="15" rx="1.5"/><path d="M9 12h6M12 9v6"/></svg>'
    if name == 'dl':
        return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7.5 11.5 12 16l4.5-4.5M5 19.5h14"/></svg>'
    if name == 'copy':
        return '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="9" y="9" width="11" height="11" rx="1.6"/><path d="M15 6.5V5.6A1.6 1.6 0 0 0 13.4 4H5.6A1.6 1.6 0 0 0 4 5.6v7.8A1.6 1.6 0 0 0 5.6 15h.9"/></svg>'
    if name == 'pdf':
        return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.5 3.5h7l4 4v13h-11z"/><path d="M13.5 3.5v4h4"/><path d="M9 14h6M9 17h4"/></svg>'
    if name == 'x':
        return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>'
    if name == 'arr':
        return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h13M12.5 6l6 6-6 6"/></svg>'
    return s


def seal():
    ticks = ''.join('<line x1="23" y1="%s" x2="23" y2="%s"/>' % (2.6, 6.2) for _ in range(24))
    # sebar 24 tick di sekeliling, dibungkus rotate
    g = ''.join('<line x1="23" y1="3" x2="23" y2="6" transform="rotate(%d 23 23)"/>' % (i * 15) for i in range(24))
    return ('<svg class="seal" viewBox="0 0 46 46" aria-hidden="true" fill="none" stroke="currentColor">'
            '<circle cx="23" cy="23" r="20.5" stroke-width="1.3"/>'
            '<circle cx="23" cy="23" r="16" stroke-width=".8" stroke-dasharray="1.4 2.6" opacity=".8"/>'
            '<g stroke-width=".9">%s</g>'
            '<path d="M23 12.5 L24.7 21.3 L33.5 23 L24.7 24.7 L23 33.5 L21.3 24.7 L12.5 23 L21.3 21.3 Z" fill="currentColor" stroke="none"/>'
            '</svg>') % g


def header_html(pal=False):
    return f'''<header class="hdr" id="hdr">
  <div class="hdr-in">
    <a class="brand" href="#home" id="brand">
      {logo_svg()}
      <span class="brand-t"><b>Muhammad Dasril Asdar</b><i>Teknisi jaringan &amp; infrastruktur &middot; Makassar</i></span>
    </a>
    <span class="coord" aria-hidden="true">5&deg;08&prime;S &middot; 119&deg;25&prime;E</span>
    <nav class="nav" aria-label="Tampilan">
      <a href="#home" data-view="home" aria-current="true">{L('Beranda', 'Home')}</a>
      <a href="#proyek" data-view="proyek">{L('Proyek', 'Projects')}</a>
      <a href="#cv" data-view="cv">CV</a>
    </nav>
    <div class="tools">
      <button class="tbtn" id="palBtn" type="button" data-pal-open aria-keyshortcuts="Control+K" aria-label="Cari di peta (Ctrl+K)">
        {icon('search')}<span>{L('Cari', 'Search')}</span><kbd>Ctrl K</kbd>
      </button>
      <div class="seg" role="group" aria-label="Bahasa / Language">
        <button class="langbtn" type="button" data-lang="id" aria-pressed="true">ID</button>
        <button class="langbtn" type="button" data-lang="en" aria-pressed="false">EN</button>
      </div>
    </div>
  </div>
  <div class="prog" aria-hidden="true"><i id="prog"></i></div>
</header>'''


def chart_svg():
    g = []
    g.append('<g id="world"><rect x="0" y="0" width="1200" height="392" fill="var(--sea)"/>')
    grat = []
    for x in range(120, 1200, 120):
        grat.append('<path d="M%d 0 V392"/>' % x)
    for y in range(78, 392, 78):
        grat.append('<path d="M0 %d H1200"/>' % y)
    g.append('<g class="grat" aria-hidden="true">' + ''.join(grat) + '</g>')
    iso = ('<path class="iso" d="M470 -10 C520 68 600 110 620 187 C636 255 580 323 560 400"/>'
           '<path class="iso" d="M650 -10 C700 76 760 136 772 212 C780 280 730 348 720 400"/>'
           '<path class="iso" d="M820 -10 C846 68 890 127 902 204 C912 272 880 357 870 400"/>'
           '<path class="iso" d="M-10 127 C80 121 150 82 196 -10"/>')
    g.append('<g aria-hidden="true">' + iso + '</g>')
    g.append('<g aria-hidden="true" class="iso-t lod"><text x="548" y="256">10</text><text x="726" y="256">20</text><text x="872" y="256">30</text></g>')
    snd = ''.join('<text class="snd-t" x="%d" y="%d">%s</text>' % (x, y, t) for x, y, t in
                  [(430, 96, '18'), (522, 66, '12'), (688, 56, '24'), (762, 350, '9'), (176, 92, '7'), (858, 288, '31'), (330, 126, '22')])
    g.append('<g aria-hidden="true">' + snd + '</g>')
    g.append('<path class="land" d="M1200 26 C1118 37 1062 88 1026 146 C996 194 1022 248 1088 275 C1146 299 1172 338 1200 364 Z" aria-hidden="true"/>')
    g.append('<path class="land" d="M996 82 C1012 73 1038 75 1048 88 C1056 102 1040 112 1018 110 C998 109 984 93 996 82 Z" aria-hidden="true"/>')
    pts = [(ORIG[0], ORIG[1])] + [(w['x'], w['y']) for w in WPS]
    dpath = 'M' + ' L'.join('%d %d' % p for p in pts)
    g.append('<path class="route-gh" d="%s" aria-hidden="true"/>' % dpath)
    g.append('<path class="route" id="route" d="%s" aria-hidden="true"/>' % dpath)
    g.append(f'<g id="orig" data-x="{ORIG[0]}" data-y="{ORIG[1]}" aria-hidden="true">'
             f'<circle class="orig-c" cx="{ORIG[0]}" cy="{ORIG[1]}" r="9"/><circle class="orig-d" cx="{ORIG[0]}" cy="{ORIG[1]}" r="2.6"/>'
             f'<text class="orig-t" x="{ORIG[0]}" y="{ORIG[1]+24}" text-anchor="middle">MAKASSAR</text>'
             f'<text class="orig-t" x="{ORIG[0]}" y="{ORIG[1]+39}" text-anchor="middle" opacity=".75">5&deg;08&prime;S 119&deg;25&prime;E</text></g>')
    for i, (p, w) in enumerate(zip(PROJECTS, WPS)):
        nm = p['ti'].replace('(dasril.my.id)', '')
        g.append(f'''<g class="wp" data-x="{w['x']}" data-y="{w['y']}" transform="translate({w['x']} {w['y']})">
      <circle class="wp-hit" r="26"/>
      <circle class="wp-c" r="11"/>
      <circle class="wp-d" r="2.8"/>
      <text class="wp-n" x="{w['dx']}" y="{w['dy']}">{i+1:02d}</text>
      <text class="wp-t" x="{w['dx']+30}" y="{w['dy']}">{nm}</text>
    </g>''')
    g.append('</g>')
    ticks = ''.join('<line class="cmp-tick%s" x1="0" y1="%d" x2="0" y2="%d" transform="rotate(%d)"/>' % (' maj' if i % 45 == 0 else '', -42, -37 if i % 45 == 0 else -39, i) for i in range(0, 360, 15))
    g.append(f'''<g id="compass" transform="translate(1000 316)" aria-hidden="true">
      <circle class="cmp-ring" r="42"/>
      {ticks}
      <text class="cmp-l" x="0" y="-49" text-anchor="middle">N</text>
      <text class="cmp-l" x="50" y="4.5" text-anchor="middle">E</text>
      <text class="cmp-l" x="0" y="59" text-anchor="middle">S</text>
      <text class="cmp-l" x="-50" y="4.5" text-anchor="middle">W</text>
      <g id="needle"><path class="cmp-needle" d="M0 -30 L6 0 L0 5 L-6 0 Z"/><path class="cmp-needle-b" d="M0 26 L5 0 L0 -3.4 L-5 0 Z"/></g>
      <circle class="cmp-dot" r="3.2"/>
    </g>''')
    return ('<svg id="mapSvg" viewBox="0 0 1200 392" role="img" aria-label="Peta skematik: rute dari Makassar melalui enam pelabuhan proyek '
            '&mdash; 01 Kedaiin POS, 02 PC Monitor, 03 Sceatt, 04 Race Engineer, 05 Code-Turnitin, 06 Situs Portofolio. Bukan untuk navigasi.">'
            + ''.join(g) + '</svg>')


def hero_html():
    ports = ''.join(f'''      <button class="port" id="port-{i}" type="button" data-slug="{p['slug']}">
        <span class="port-n">{i+1:02d} &middot; {p['year']}</span>
        <span class="port-t">{p['ti'].replace(' (dasril.my.id)', '')}</span>
      </button>
''' for i, p in enumerate(PROJECTS))
    return f'''  <div class="wrap">
    <div class="hero">
      <div class="hero-top rv">
        <div class="ht-l">
          <p class="kicker"><i class="dot" aria-hidden="true"></i>{L('LEMBAR 01/06 &middot; PETA PELAYARAN', 'SHEET 01/06 &middot; NAUTICAL CHART')}</p>
          <h1 class="h1 split">{L('Menjaga jalur tetap terbuka', 'Keeping the routes open')}</h1>
          <p class="tb-meta"><span>{L('TERBIT 12&middot;2026', 'EDITION 12&middot;2026')}</span><span>{L('DATUM WGS 84', 'DATUM WGS 84')}</span><span>{L('SKALA SKEMATIS', 'SCHEMATIC SCALE')}</span><span>{L('6 PELABUHAN', '6 HARBOURS')}</span></p>
        </div>
        <div class="ht-r">
          <p class="lede">{L('Teknisi IT support &amp; jaringan di Makassar yang juga menulis kode: 100+ titik CCTV, 20&ndash;40 kasus PC, jaringan LAN/WLAN, dan homelab sendiri. Peta ini menunjukkan jalurnya &mdash; dari lapangan sampai repo publik.',
                              'IT support &amp; network technician in Makassar who also writes code: 100+ CCTV endpoints, 20&ndash;40 PC repair cases, LAN/WLAN networks, and a self-hosted homelab. This chart shows the route &mdash; from the field to public repos.')}</p>
          <div class="cta">
            <a class="btn btn-pri" href="#proyek" data-goto="proyek">{L('Buka peta proyek', 'Open the project chart')} <span class="arr" aria-hidden="true">&rarr;</span></a>
            <a class="btn" href="#cv" data-goto="cv">{L('Lembar CV', 'CV sheet')}</a>
          </div>
        </div>
      </div>

      <div class="chart-wrap rv">
        <div class="chart-bar">
          <span class="cb-t">{L('PETA JALUR', 'ROUTE CHART')} <i>&middot; 6 {L('PELABUHAN', 'HARBOURS')}</i></span>
          <span class="cb-brg">BRG <b id="brgv">000&deg;</b> <span id="brgl">leg 01</span></span>
          <div class="chart-tools">
            <div class="zctl" role="group" aria-label="Zoom peta">
              <button type="button" id="zout" aria-label="Perkecil peta / Zoom out">{icon('minus')}</button>
              <button type="button" id="zin" aria-label="Perbesar peta / Zoom in">{icon('plus')}</button>
              <button type="button" id="zres" aria-label="Kembalikan tampilan peta / Reset map view">{icon('reset')}</button>
            </div>
            <span class="zlbl" id="zpct">100%</span>
            <div class="palctl" role="group" aria-label="Tabel warna peta ECDIS / Chart colour table">
              <span class="lbl">{L('WARNA', 'COLOUR')}</span>
              <div class="seg">
                <button type="button" data-pal="day" aria-pressed="true">TERANG</button>
                <button type="button" data-pal="dusk" aria-pressed="false">SENJA</button>
                <button type="button" data-pal="night" aria-pressed="false">MALAM</button>
              </div>
            </div>
          </div>
        </div>
        <div class="chart" id="chart" tabindex="0" role="group"
             data-ai="Peta jalur interaktif. Seret untuk menggeser, tombol tambah dan kurang untuk zoom, panah untuk menggeser saat zoom."
             data-ae="Interactive route chart. Drag to pan, plus and minus to zoom, arrow keys to pan while zoomed.">
          {chart_svg()}
        </div>
        <p class="chart-note"><span>{L('PETA SKEMATIK &middot; BUKAN UNTUK NAVIGASI', 'SCHEMATIC CHART &middot; NOT FOR NAVIGATION')}</span><span>{L('Seret untuk menggeser &middot; + &minus; zoom &middot; pilih pelabuhan untuk membuka rute', 'Drag to pan &middot; + &minus; zoom &middot; pick a harbour to open its route')}</span></p>
        <div class="ports" role="group" aria-label="Pelabuhan proyek / Project harbours">
{ports}        </div>
      </div>
    </div>
  </div>
'''

SECTION_META = {}


def shead(no, ii, ee, ni, ne):
    return f'''  <header class="shead rv"><span class="sh-no">&sect; {no}</span><h2 class="h2 split">{L(ii, ee)}</h2><p class="sh-note">{L(ni, ne)}</p></header>
  <div class="rule" aria-hidden="true"></div>'''


def sounding_html():
    cards = ''
    for s in STATS:
        cards += f'''      <a class="snd rv" href="{s['jump']}" data-jump>
        <span class="snd-k"><span>{s['k']}</span><span>{L(s['unit'][0], s['unit'][1])}</span></span>
        {s['num']}
        <span class="snd-l">{L(s['li'], s['le'])}</span>
        <span class="snd-go">{L(s['mi'], s['me'])} <span class="arr" aria-hidden="true">&rarr;</span></span>
      </a>
'''
    return f'''  <section class="sec" id="s-sounding">
{shead('01', 'Sounding', 'Soundings', '4 angka ukur dari CV', '4 measured figures from the CV')}
    <div class="snd-grid rv-g">
{cards}    </div>
  </section>
'''


def log_svg():
    nodes = [(42, 24), (42, 138), (42, 250), (42, 362), (42, 474), (42, 596)]
    d = ('M42 24 C76 68 8 96 42 138 C76 180 8 208 42 250 C76 292 8 320 42 362 '
         'C76 404 8 432 42 474 C76 516 8 552 42 596')
    c = ''.join('<circle class="lg-node" cx="%d" cy="%d" r="5.5"/>' % n for n in nodes)
    t = ''.join('<text class="lg-num" x="58" y="%d">%02d</text>' % (n[1] + 4, i + 1) for i, n in enumerate(nodes))
    return ('<svg class="log-svg" id="logSvg" aria-hidden="true">'
            '<path class="lg-rail" id="logRail" d="%s"/><path class="lg-path" id="logPath" d="%s"/>%s%s</svg>') % (d, d, c, t)


def log_html():
    out = ''
    for lg in LEGS:
        d = lg['yr']
        ti = L(lg['ti'], lg['te'])
        if lg['bs'] == 'job':
            job = JOBS[lg['job']]
            tag = ''
            if lg['tag']:
                tag = f'<span class="tag"><i class="dot" aria-hidden="true"></i>{L(lg["tag"][0], lg["tag"][1])}</span>'
            bl = ''.join('<li>%s</li>' % L(a, b) for a, b in job['bi'])
            out += f'''      <article class="leg rv" data-job="{lg['job']}">
        <div class="leg-h"><span class="leg-d">{d}</span><h3 class="leg-t">{ti}</h3>{tag}</div>
        <p class="leg-r">{L(job['ri'], job['re_'])} &middot; {L(job['wi'], job['we'])} &middot; {L(job['where_i'], job['where_e'])}</p>
        <ul class="leg-b">{bl}</ul>
      </article>
'''
        else:
            out += f'''      <article class="leg rv">
        <div class="leg-h"><span class="leg-d">{d}</span><h3 class="leg-t">{ti}</h3></div>
        <p class="leg-r">{L(lg['ri'], lg['re_'])}</p>
        <p class="leg-r" style="margin-top:6px;max-width:62ch">{L(lg['pi'], lg['pe'])}</p>
      </article>
'''
    return f'''  <section class="sec" id="s-log">
{shead('02', 'Log pelayaran', 'Voyage log', '2020 &rarr; kini &middot; 6 waypoint', '2020 &rarr; now &middot; 6 waypoints')}
    <div class="log-grid">
      <div class="log-rail">{log_svg()}</div>
      <div class="log-list rv-g">
{out}      </div>
    </div>
  </section>
'''


def lapisan_html():
    layers = ''
    for gi, (g1, g2, items) in enumerate(SKILLS):
        chips = ''
        for key, si, se in items:
            cn = len(SKILL_MAP.get(key, {}).get('p', []))
            v = min(1.0, cn / 3.0)
            cnt = str(cn) if cn else '&ndash;'
            chips += (f'<button class="chip" type="button" aria-pressed="false" data-skill="{key}">'
                      f'<span>{L(si, se)}</span><i class="chip-c" aria-hidden="true">{cnt}</i></button>')
        layers += f'''      <div class="layer" data-layer="{gi}">
        <button class="layer-h" type="button" aria-pressed="true"><span class="lsw" aria-hidden="true"></span><span class="layer-n">{L(g1, g2)}</span><span class="layer-c">{len(items)}</span></button>
        <div class="layer-b">{chips}</div>
      </div>
'''
    return f'''  <section class="sec" id="s-lapisan">
{shead('03', 'Lapisan peta', 'Chart layers', '19 keahlian &middot; 4 lapisan ENC', '19 skills &middot; 4 ENC layers')}
    <p class="lay-status" id="layStatus" role="status" aria-live="polite"><i class="dot" aria-hidden="true"></i><span>{L('Pilih keahlian untuk menyorot proyek &amp; pekerjaan yang memakainya', 'Pick a skill to highlight the projects &amp; work that use it')}</span></p>
    <div class="lay-grid rv-g">
{layers}    </div>
    <p class="chart-note" style="border:1px solid var(--line);border-radius:2px;margin-top:12px;padding:8px 12px"><span>{L('Kepala lapisan = tampilkan/sembunyikan lapisan ENC', 'Layer header = show/hide the ENC layer')}</span><span>{L('Angka di kanan chip = jumlah proyek yang memakainya (0&ndash;3)', 'Number beside a chip = projects that use it (0&ndash;3)')}</span></p>
  </section>
'''


def filters_html(prefix):
    chips = ''.join(f'<button class="fchip" type="button" data-cat="{k}" aria-pressed="{"true" if k == "all" else "false"}">{L(a, b)} <span class="fchip-c">{n}</span></button>' for k, a, b, n in FILTERS)
    return f'<div class="flt" role="group" aria-label="Saring pelabuhan menurut kategori / Filter harbours by category">{chips}<span class="flt-status" role="status" aria-live="polite">{L("6 proyek ditampilkan &middot; filter Semua", "6 projects shown &middot; filter All")}</span></div>'


def glyph():
    return ('<svg class="glyph" viewBox="0 0 44 22" aria-hidden="true"><path class="gl" d="M2 18 L14 8 L26 16 L42 4"/>'
            '<circle class="gd" cx="42" cy="4" r="2.2"/></svg>')


def projects_html():
    cards = ''
    for p in PROJECTS:
        nm = p['ti'].replace(' (dasril.my.id)', '')
        cards += f'''      <article class="pcard rv" data-slug="{p['slug']}" data-cats="{','.join(p['cats'])}">
        <div class="pcard-top"><span class="pno">{p['no']}</span><span class="pyr">{p['year']}</span></div>
        <button class="pcard-t" type="button" data-slug="{p['slug']}">{nm} <span class="arr" aria-hidden="true">&rarr;</span></button>
        <p class="pcard-r">{L(p['ri'], p['re_'])}</p>
        <p class="pcard-s">{L(p['si'], p['se'])}</p>
        <div class="pcard-f"><span class="pcard-st">{p['stack']}</span>
          <a class="pcard-repo" href="{p['repo']}" target="_blank" rel="noopener">{L('repo', 'repo')} <span aria-hidden="true">&#8599;</span></a></div>
      </article>
'''
    return f'''  <section class="sec" id="s-pelabuhan">
{shead('04', 'Pelabuhan', 'Harbours', '6 proyek &middot; 6 tautan repo', '6 projects &middot; 6 repo links')}
    {filters_html('home')}
    <div class="pgrid rv-g">
{cards}    </div>
  </section>
'''


def piagam_html():
    cards = ''
    for i, c in enumerate(CERTS):
        links = ''
        for j, (fn, li, le) in enumerate(c['links']):
            links += f'<a class="plink" href="{PDF}{fn}" data-cert="{i}" data-pdf="{j}">{icon("pdf")}{L(li, le)}</a>'
        cards += f'''      <article class="cert rv">
        <div class="cert-w">{seal()}<div><p class="cert-k">{c['k']}</p><h3 class="cert-t">{c['t']}</h3></div></div>
        <p class="cert-p">{L(c['pi'], c['pe'])}</p>
        <div class="cert-l">{links}</div>
      </article>
'''
    return f'''  <section class="sec" id="s-piagam">
{shead('05', 'Piagam', 'Certificates', '5 sertifikasi &middot; 6 berkas PDF', '5 certificates &middot; 6 PDF files')}
    <div class="cgrid rv-g">
{cards}    </div>
  </section>
'''


def nota_html():
    off = 169.6 * (1 - 3.61 / 4.0)
    return f'''  <section class="sec" id="s-nota">
{shead('06', 'Nota', 'Chart notes', 'pendidikan &middot; bahasa', 'education &middot; languages')}
    <div class="nota-grid rv-g">
      <div class="nota rv">
        <div class="nota-h"><span class="lbl">{L('Pendidikan', 'Education')}</span></div>
        <div class="edu">
          <svg class="ring" viewBox="0 0 62 62" aria-hidden="true"><circle class="rk" cx="31" cy="31" r="27"/>
            <circle class="rv2" cx="31" cy="31" r="27" transform="rotate(-90 31 31)" style="--off:{off:.1f}"/>
            <text class="ring-t" x="31" y="35" text-anchor="middle">3.61</text></svg>
          <div><p class="edu-t">Universitas Muhammadiyah Makassar</p>
            <p class="edu-s">{L('S1 Informatika &middot; lulus Jan 2026', 'Bachelor of Informatics &middot; graduated Jan 2026')}</p>
            <p class="edu-n"><b class="tnum">IPK 3.61</b> / 4.00 &middot; {L('skripsi: Code-Turnitin', 'thesis: Code-Turnitin')}</p></div>
        </div>
        <div class="edu">
          <div><p class="edu-t">SMK Muhammadiyah 2 Bontoala</p>
            <p class="edu-s">{L('Makassar &middot; lulus 2020', 'Makassar &middot; graduated 2020')}</p></div>
        </div>
      </div>
      <div class="nota rv">
        <div class="nota-h"><span class="lbl">{L('Bahasa', 'Languages')}</span></div>
        <div class="lang">
          <div class="lang-h"><span class="lang-n">{L('Indonesia', 'Indonesian')}</span><span class="lang-v">100</span></div>
          <p class="lang-s">{L('Penutur asli', 'Native')}</p>
          <div class="track" role="progressbar" aria-label="Indonesia" aria-valuemin="0" aria-valuemax="100" aria-valuenow="100"><i style="--w:100%"></i></div>
        </div>
        <div class="lang">
          <div class="lang-h"><span class="lang-n">{L('Inggris', 'English')}</span><span class="lang-v">66</span></div>
          <p class="lang-s">EF SET C1 Advanced &middot; 66/100</p>
          <div class="track" role="progressbar" aria-label="English" aria-valuemin="0" aria-valuemax="100" aria-valuenow="66"><i style="--w:66%"></i></div>
        </div>
        <p class="lang-s" style="margin-top:14px">{L('Sertifikat EF SET ada di &sect; 05 &mdash; C-02.', 'The EF SET certificate sits in &sect; 05 &mdash; C-02.')}</p>
      </div>
    </div>
  </section>
'''


def sinyal_html():
    return f'''  <section class="sec" id="s-sinyal">
{shead('07', 'Sinyal &amp; manifes', 'Signal &amp; manifest', 'kontak &middot; CV &middot; GitHub', 'contact &middot; CV &middot; GitHub')}
    <div class="sinyal rv-g">
      <div class="mani rv">
        <p class="mani-h"><i class="dot" id="netDot" aria-hidden="true"></i><span id="netTxt">TAUTAN UP</span><span style="margin-left:auto;letter-spacing:.1em">{L('MANIFES', 'MANIFEST')}</span></p>
        <div class="mani-r"><span class="mani-k">KEPADA</span><span class="mani-v"><a href="mailto:{MAIL}">{MAIL}</a></span></div>
        <div class="mani-r"><span class="mani-k">MUATAN</span><span class="mani-v">{L('CV &middot; PDF, satu lembar', 'CV &middot; PDF, one sheet')}</span></div>
        <div class="mani-r"><span class="mani-k">REPO</span><span class="mani-v"><a href="{GH}" target="_blank" rel="noopener">github.com/LIinz27</a></span></div>
        <div class="mani-r"><span class="mani-k">PANGKALAN</span><span class="mani-v">Makassar &middot; 5&deg;08&prime;S 119&deg;25&prime;E</span></div>
        <div class="manifest-cta">
          <a class="btn btn-pri" href="{CV_PDF}" target="_blank" rel="noopener">{icon('dl')}{L('Unduh CV (PDF)', 'Download CV (PDF)')}</a>
          <button class="copybtn" type="button" data-mail="1" data-copy="{MAIL}" data-copymsg="Email disalin: {MAIL}">{icon('copy')}<span>{L('Salin email', 'Copy email')}</span></button>
        </div>
      </div>
      <div class="sigbox rv">
        <div>
          <svg class="sig-wave" viewBox="0 0 320 76" aria-hidden="true"><path d="M2 44 C34 44 40 20 68 20 C96 20 98 56 128 56 C158 56 160 28 190 28 C220 28 224 50 252 50 C280 50 290 32 318 32"/><path d="M2 62 C34 62 40 44 68 44 C96 44 98 68 128 68 C158 68 160 48 190 48 C220 48 224 62 252 62 C280 62 290 50 318 50" opacity=".45"/></svg>
          <p class="sig-q">{L('Terbuka untuk pekerjaan IT support, jaringan, dan pengembangan web &mdash; Makassar dan sekitarnya.', 'Open to IT support, networking, and web development work &mdash; Makassar and nearby.')}</p>
        </div>
        <p class="sig-n">Muhammad Dasril Asdar &middot; {L('sejak Des 2025 di Prima Karya', 'at Prima Karya since Dec 2025')}</p>
      </div>
    </div>
  </section>
'''


def proyek_view():
    cards = ''
    for i, p in enumerate(PROJECTS):
        nm = p['ti'].replace(' (dasril.my.id)', '')
        cards += f'''      <article class="prow rv" data-slug="{p['slug']}" data-cats="{','.join(p['cats'])}">
        <div class="prow-l"><p class="prow-n">{p['no']} &middot; {p['year']}</p><p class="prow-y">{p['stack']}</p><p class="prow-st">{L(p['labi'], p['labe'])}</p></div>
        <div>
          <h3 class="prow-t">{nm}</h3>
          <p class="prow-r">{L(p['ri'], p['re_'])}</p>
          <p class="prow-p">{L(p['li'], p['le'])}</p>
          <div class="prow-cta">
            <button class="btn btn-pri popen" type="button" data-slug="{p['slug']}">{L('Buka rute', 'Open route')} <span class="arr" aria-hidden="true">&rarr;</span></button>
            <a class="btn" href="{p['repo']}" target="_blank" rel="noopener">{L('Repo publik', 'Public repo')} <span class="arr" aria-hidden="true">&#8599;</span></a>
          </div>
        </div>
      </article>
'''
    # strip svg
    xs = [60 + i * 196 for i in range(6)]
    g = ['<line class="sl" x1="30" y1="88" x2="1070" y2="88"/>']
    g.append('<path class="sl-d" d="M%d 88 L%d 88"/>' % (xs[0], xs[-1]))
    ticks = ''.join('<line class="sl" x1="%d" y1="82" x2="%d" y2="94" opacity=".35"/>' % (x, x) for x in range(60, 1060, 28))
    g.append(ticks)
    for i, p in enumerate(PROJECTS):
        nm = p['ti'].replace(' (dasril.my.id)', '')
        g.append(f'''<g class="stripnode" tabindex="0" role="button" data-slug="{p['slug']}" data-cats="{','.join(p['cats'])}" aria-label="{p['no']} {nm}">
        <circle class="sn-hit" cx="{xs[i]}" cy="88" r="24"/><circle class="sn-c" cx="{xs[i]}" cy="88" r="11"/><circle class="sn-d" cx="{xs[i]}" cy="88" r="2.8"/>
        <text class="sn-n" x="{xs[i]}" y="60" text-anchor="middle">{i+1:02d}</text>
        <text class="sn-t" x="{xs[i]}" y="122" text-anchor="middle">{nm}</text>
        <text class="sn-y" x="{xs[i]}" y="142" text-anchor="middle">{p['year']}</text>
      </g>''')
    strip = '<svg viewBox="0 0 1100 170" role="img" aria-label="Garis rute dengan enam pelabuhan proyek / Route line with six project harbours">%s</svg>' % (''.join(g),)
    return f'''<section class="view" id="v-proyek" data-view="proyek" hidden>
  <div class="wrap">
    <header class="vhead">
      <p class="kicker"><i class="dot" aria-hidden="true"></i>{L('LEMBAR 02/06 &middot; PETA BESAR', 'SHEET 02/06 &middot; LARGE CHART')}</p>
      <h1 class="h1 split">{L('Enam pelabuhan, enam rute', 'Six harbours, six routes')}</h1>
      <p class="vlede">{L('Setiap proyek adalah pelabuhan di rute yang sama: nomor T-01 sampai T-06, tautan repo publiknya, dan uraian panjangnya. Saring menurut kategori peta, atau pilih pelabuhan di garis rute.', 'Each project is a harbour on the same route: number T-01 to T-06, its public repo link, and its full description. Filter by chart category, or pick a harbour on the route line.')}</p>
    </header>
    <div class="strip rv">{strip}</div>
    {filters_html('proyek')}
    <div class="rv-g">
{cards}    </div>
  </div>
</section>
'''


def cv_view():
    rows_jobs = ''
    for job in JOBS:
        bl = ''.join('<li>%s</li>' % L(a, b) for a, b in job['bi'])
        rows_jobs += f'''        <div class="cv-row"><p class="cv-d">{L(job['wi'], job['we'])}</p>
          <div><p class="cv-t">{job['org']}</p><p class="cv-r">{L(job['ri'], job['re_'])} &middot; {L(job['where_i'], job['where_e'])}</p>
          <ul class="cv-list" style="margin-top:8px">{bl}</ul></div></div>
'''
    rows_proj = ''
    for cp in CV_PROJ:
        ni = ''
        if cp['ni'] or cp['ne']:
            ni = '<p class="cv-p">%s</p>' % L(cp['ni'], cp['ne'])
        rows_proj += f'''        <div class="cv-row"><p class="cv-d">{L(cp['ri'], cp['re_'])}</p>
          <div><p class="cv-t">{L(cp['ti'], cp['te'])}</p><p class="cv-p">{L(cp['pi'], cp['pe'])}</p>{ni}<p class="cv-p cv-u">{cp['lab']}</p></div></div>
'''
    rows_cert = ''
    for c in CERTS:
        rows_cert += f'<li><b>{c["t"]}</b> &mdash; {L(c["pi"], c["pe"])}</li>'
    return f'''<section class="view" id="v-cv" data-view="cv" hidden>
  <div class="wrap">
    <header class="vhead">
      <p class="kicker"><i class="dot" aria-hidden="true"></i>{L('LEMBAR 03/06 &middot; LEMBAR RUTE (SAILING DIRECTIONS)', 'SHEET 03/06 &middot; SAILING DIRECTIONS')}</p>
      <h1 class="h1 split">{L('Lembar rute lengkap', 'The full sailing directions')}</h1>
    </header>
    <article class="sheet rv">
      <header class="sheet-h">
        <div><p class="sheet-n">Muhammad Dasril Asdar</p>
          <p class="sheet-r">{L('Teknisi IT Support &amp; Jaringan &middot; Web &amp; Android Developer &middot; Makassar', 'IT support &amp; network technician &middot; Web &amp; Android developer &middot; Makassar')}</p></div>
        <p class="sheet-c">{MAIL}<br>{GH.replace('https://', '')}<br>dasril.my.id &middot; 5&deg;08&prime;S 119&deg;25&prime;E</p>
      </header>
      <section class="sheet-s"><h3>{L('Ringkasan', 'Summary')}</h3><p class="cv-p">{L(CV_SUM, CV_SUM_EN)}</p></section>
      <section class="sheet-s"><h3>{L('Pengalaman', 'Experience')}</h3>
{rows_jobs}      </section>
      <section class="sheet-s"><h3>{L('Proyek', 'Projects')}</h3>
{rows_proj}      </section>
      <section class="sheet-s"><h3>{L('Sertifikat', 'Certificates')}</h3><ul class="cv-list">{rows_cert}</ul></section>
      <section class="sheet-s"><h3>{L('Pendidikan &amp; bahasa', 'Education &amp; languages')}</h3>
        <div class="cv-cols">
          <div class="cv-row"><p class="cv-d">2022&ndash;2026</p><div><p class="cv-t">Universitas Muhammadiyah Makassar</p><p class="cv-r">S1 Informatika &middot; IPK 3.61 &middot; lulus Jan 2026</p></div></div>
          <div class="cv-row"><p class="cv-d">2020</p><div><p class="cv-t">SMK Muhammadiyah 2 Bontoala</p><p class="cv-r">Makassar</p></div></div>
        </div>
        <ul class="cv-list" style="margin-top:10px"><li><b>{L('Indonesia', 'Indonesian')}</b> &mdash; 100 ({L('penutur asli', 'native')})</li><li><b>{L('Inggris', 'English')}</b> &mdash; 66/100, EF SET C1 Advanced (2022)</li></ul>
      </section>
      <section class="sheet-s"><h3>{L('Kontak', 'Contact')}</h3>
        <p class="cv-p"><a href="mailto:{MAIL}">{MAIL}</a> &middot; <a href="{CV_PDF}" target="_blank" rel="noopener">{L('CV PDF', 'CV PDF')}</a> &middot; <a href="{GH}" target="_blank" rel="noopener">github.com/LIinz27</a></p>
      </section>
    </article>
  </div>
</section>
'''


def footer_html():
    return f'''<footer class="ftr">
  <div class="ftr-in">
    <span><b>{L('PERBAIKAN TERAKHIR', 'LAST CORRECTION')}</b> &middot; {L('EDISI 12&middot;2026', 'EDITION 12&middot;2026')}</span>
    <span>&copy; 2026 Muhammad Dasril Asdar</span>
    <span>dasril.my.id</span>
    <span class="sp">{L('PETA SKEMATIK &middot; BUKAN UNTUK NAVIGASI', 'SCHEMATIC CHART &middot; NOT FOR NAVIGATION')}</span>
  </div>
</footer>'''


def overlays_html():
    return f'''<div class="peek" id="peek" aria-hidden="true"></div>
<div class="ovl" id="ovl" hidden>
  <div class="ovl-bd" data-close></div>
  <div class="dlg" role="dialog" aria-modal="true" aria-labelledby="dlg-t" tabindex="-1">
    <button class="dlg-x" type="button" data-close aria-label="Tutup / Close">{icon('x')}</button>
    <div id="dlg-body"></div>
  </div>
</div>
<div class="pal" id="pal" hidden>
  <div class="ovl-bd"></div>
  <div class="pal-box" role="dialog" aria-modal="true" aria-label="Indeks peta / Chart index">
    <div class="pal-in">
      {icon('search')}
      <input id="palIn" type="text" role="combobox" aria-expanded="true" aria-controls="palList" aria-autocomplete="list"
             aria-label="Cari di peta" data-ai="Cari di peta" data-ae="Search the chart"
             placeholder="Cari bagian, proyek, keahlian, sertifikat…" data-pi="Cari bagian, proyek, keahlian, sertifikat…" data-pe="Search sections, projects, skills, certificates…"
             autocomplete="off" spellcheck="false">
      <kbd>Esc</kbd>
    </div>
    <div class="pal-list" id="palList" role="listbox" aria-label="Hasil / Results"></div>
    <p class="pal-foot"><span>&uarr;&darr; {L('pilih', 'select')}</span><span>Enter {L('buka', 'open')}</span><span>Esc {L('tutup', 'close')}</span><span style="margin-left:auto" id="palCount"></span></p>
  </div>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<div id="veil" aria-hidden="true"><b id="veilT">MEMUAT</b></div>'''


# ------------------------------------------------------------------ halaman

def page_main():
    body = (header_html() + '<main id="main"><section class="view" id="v-home" data-view="home">' + hero_html()
            + '<div class="wrap">' + sounding_html() + log_html() + lapisan_html()
            + projects_html() + piagam_html() + nota_html() + sinyal_html() + '</div></section>'
            + proyek_view() + cv_view() + '</main>' + footer_html())
    head = f'''<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Muhammad Dasril Asdar &mdash; Peta Pelayaran</title>
<meta name="description" content="Peta pelayaran portofolio Muhammad Dasril Asdar: teknisi IT support &amp; jaringan, Makassar. 6 proyek, 5 sertifikasi, 19 keahlian.">
<meta name="theme-color" content="#F3EAD6">
<link rel="icon" href="../../assets/favicon.svg">
<style>
{CSS}</style>
</head>
<body>
<a class="skip" href="#main">{L('Lewati ke isi', 'Skip to content')}</a>
<div class="page">
{body}
</div>
{overlays_html()}
<script type="application/json" id="jdata">{jdata()}</script>
<script type="application/json" id="pdata">{pdata()}</script>
<script>
{JS}</script>
</body>
</html>
'''
    return head


def err_svg():
    nodes = [(70, 268), (196, 232), (318, 262), (438, 196)]
    d = 'M' + ' L'.join('%d %d' % p for p in nodes)
    g = ['<rect x="0" y="0" width="560" height="330" fill="var(--sea)"/>']
    grat = ''.join('<path d="M%d 0 V330"/>' % x for x in range(56, 560, 56)) + ''.join('<path d="M0 %d H560"/>' % y for y in range(55, 330, 55))
    g.append('<g class="grat" aria-hidden="true">' + grat + '</g>')
    # unknown / unsurveyed area
    g.append('<path class="hatch" d="M392 34 L548 30 L552 196 L452 226 L386 146 Z" stroke="var(--ink)" stroke-opacity=".5" stroke-width="1.3" stroke-dasharray="5 4" fill="url(#hatchP)"/>')
    g.append('<text class="xr-unk" x="470" y="112" text-anchor="middle">TERRA</text>')
    g.append('<text class="xr-unk" x="470" y="138" text-anchor="middle">INCOGNITA</text>')
    g.append('<text class="xr-unk2" x="470" y="162" text-anchor="middle">belum dipetakan</text>')
    # route (dashed = full), drawn part set by JS via dasharray
    g.append('<path class="xr-dash" d="%s"/>' % d)
    g.append('<path class="xr-gh" d="%s"/>' % d)
    g.append('<path class="xr-line" id="erLine" d="%s"/>' % d)
    for i, (x, y) in enumerate(nodes):
        g.append(f'<circle class="xr-node" id="erN{i}" cx="{x}" cy="{y}" r="9"/>')
    for i, (_n0, nm, ne, _s0, _s1) in enumerate(ERR_NODES):
        x, y = nodes[i]
        g.append(f'<text class="xr-n" x="{x}" y="{y+30}" text-anchor="middle">{nm}</text>')
        g.append(f'<text class="xr-n2" x="{x}" y="{y+46}" text-anchor="middle">{ne}</text>')
    # stop X marker (positioned by JS)
    g.append('<g id="erStop" transform="translate(0 0)" opacity="0"><path class="xr-x" d="M-11 -11 L11 11 M11 -11 L-11 11"/><circle class="xr-node is-stop" r="15" fill="none"/></g>')
    g.append('<defs><pattern id="hatchP" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><line x1="0" y1="0" x2="0" y2="7" stroke="var(--ink)" stroke-opacity=".2" stroke-width="1.4"/></pattern></defs>')
    return ('<svg id="erSvg" viewBox="0 0 560 330" role="img" aria-label="%s">%s</svg>' % (
        'Rute putus: garis dari ANDA ke GERBANG ke SITUS berhenti, sisanya area belum dipetakan (terra incognita).',
        ''.join(g)))


def page_error():
    codes = ''.join(f'<button class="ecode" type="button" data-code="{c["code"]}" aria-pressed="{"true" if i == 0 else "false"}">{c["code"]}</button>' for i, c in enumerate(ERR_CODES))
    data = json.dumps([dict(code=c['code'], t={'id': c['ti'], 'en': c['te']}, p={'id': c['pi'], 'en': c['pe']},
                            e={'id': c['ei'], 'en': c['ee']}, stop=c['stop']) for c in ERR_CODES], ensure_ascii=False).replace('</', '<\\/')
    return f'''<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>404 &mdash; Terra Incognita &middot; Muhammad Dasril Asdar</title>
<meta name="theme-color" content="#F3EAD6">
<link rel="icon" href="../../assets/favicon.svg">
<style>
{CSS}</style>
</head>
<body>
<a class="skip" href="#main">{L('Lewati ke isi', 'Skip to content')}</a>
<div class="page">
  <header class="hdr" id="hdr">
    <div class="hdr-in">
      <a class="brand" href="r5-2.html">
        {logo_svg()}
        <span class="brand-t"><b>Muhammad Dasril Asdar</b><i>Lembar 00 &middot; Terra Incognita</i></span>
      </a>
      <span class="coord" aria-hidden="true">5&deg;08&prime;S &middot; 119&deg;25&prime;E</span>
      <div class="tools" style="margin-left:auto">
        <div class="palctl" role="group" aria-label="Tabel warna peta ECDIS / Chart colour table">
          <span class="lbl">{L('WARNA', 'COLOUR')}</span>
          <div class="seg">
            <button type="button" data-pal="day" aria-pressed="true">TERANG</button>
            <button type="button" data-pal="dusk" aria-pressed="false">SENJA</button>
            <button type="button" data-pal="night" aria-pressed="false">MALAM</button>
          </div>
        </div>
        <div class="seg" role="group" aria-label="Bahasa / Language">
          <button class="langbtn" type="button" data-lang="id" aria-pressed="true">ID</button>
          <button class="langbtn" type="button" data-lang="en" aria-pressed="false">EN</button>
        </div>
      </div>
    </div>
  </header>
  <main class="er-wrap" id="main">
    <div class="er-top">
      <span class="sh-no">&sect; 00</span>
      <span class="lbl" style="color:var(--brass)">TERRA INCOGNITA &middot; RUTE PUTUS</span>
      <span class="lbl" style="margin-left:auto" id="erHop">HOP 4/4</span>
    </div>
    <div class="er-body">
      <div>
        <p class="er-code tnum" id="erCode">404</p>
        <h1 class="er-t" id="erT">Belum dipetakan.</h1>
        <p class="er-p" id="erP">Alamat yang kamu buka belum pernah dipetakan di sini. Rute berhenti sebelum halaman terakhir.</p>
        <div class="er-codes" role="group" aria-label="Kode jawaban HTTP / HTTP response codes">{codes}</div>
        <p class="er-read" role="status" aria-live="polite" id="erRead"><b>hop 04/04</b> &middot; berhenti sebelum halaman</p>
      </div>
      <div>
        <div class="er-map">
          {err_svg()}
          <p class="er-note"><span>{L('PETA SKEMATIK &middot; BUKAN UNTUK NAVIGASI', 'SCHEMATIC CHART &middot; NOT FOR NAVIGATION')}</span><span id="erZone">ZONA TIDAK DIKENAL</span></p>
        </div>
        <div class="er-cta">
          <a class="btn btn-pri" href="r5-2.html">{L('Kembali ke peta', 'Back to the chart')} <span class="arr" aria-hidden="true">&rarr;</span></a>
          <button class="btn" type="button" id="replay">{L('Putar ulang rute', 'Replay route')}</button>
        </div>
        <p class="chart-note" style="border:0;padding:12px 0 0;background:transparent"><span>{L('Satu templat untuk 403, 404, 410, 500, 502, 503 &mdash; pilih kodenya di atas atau pakai ?code=404.', 'One template for 403, 404, 410, 500, 502, 503 &mdash; pick a code above or use ?code=404.')}</span></p>
      </div>
    </div>
  </main>
  <footer class="ftr">
    <div class="ftr-in">
      <span><b>{L('LEMBAR 00', 'SHEET 00')}</b> &middot; {L('GALAT PETA', 'CHART ERROR')}</span>
      <span>&copy; 2026 Muhammad Dasril Asdar</span>
      <span>dasril.my.id</span>
      <span class="sp">{L('EDISI 12&middot;2026', 'EDITION 12&middot;2026')}</span>
    </div>
  </footer>
</div>
<script type="application/json" id="erdata">{data}</script>
<script>
{ERR_JS}</script>
</body>
</html>
'''


if __name__ == '__main__':
    (OUT / 'r5-2.html').write_text(page_main(), encoding='utf-8')
    (OUT / 'r5-2-error.html').write_text(page_error(), encoding='utf-8')
    for fn in ('r5-2.html', 'r5-2-error.html'):
        p = OUT / fn
        print(fn, p.stat().st_size, 'bytes')
