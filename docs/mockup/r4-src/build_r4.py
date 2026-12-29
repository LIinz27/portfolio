#!/usr/bin/env python3
"""Bangun r4 (KONSOL SHIFT) + halaman error dari r4-src.

Jalankan: python3 build_r4.py [out_dir]
Menulis: r4.html, r4-error.html
Satu berkas mandiri: CSS (font base64), GSAP 3.13.0 (vendor, inline), JS app, data JSON.
"""
import base64
import html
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


def L(i, e):
    return f'<span data-l="id">{i}</span><span data-l="en">{e}</span>'


def font_css():
    sg = base64.b64encode((SRC / 'fonts' / 'space-grotesk-var.woff2').read_bytes()).decode()
    ibm = base64.b64encode((SRC / 'fonts' / 'ibm-plex-mono-500.woff2').read_bytes()).decode()
    return (
        "@font-face{font-family:'Space Grotesk';src:url(data:font/woff2;base64," + sg + ") format('woff2');"
        "font-weight:300 700;font-style:normal;font-display:swap}\n"
        "@font-face{font-family:'IBM Plex Mono';src:url(data:font/woff2;base64," + ibm + ") format('woff2');"
        "font-weight:500;font-style:normal;font-display:swap}\n"
    )


CSS = font_css() + (SRC / 'r4.css').read_text(encoding='utf-8')
GSAP = (SRC / 'vendor' / 'gsap.min.js').read_text(encoding='utf-8')
APP_JS = (SRC / 'r4.js').read_text(encoding='utf-8')
ERR_JS = (SRC / 'r4-error.js').read_text(encoding='utf-8')

# ------------------------------------------------------------------ konten nyata

STATS = [
    dict(k='S-01', jump='s-log',
         num='<b class="stat-n tnum" data-count="100" data-suf="+">100+</b>',
         li='kamera CCTV terpasang', le='CCTV cameras installed',
         mi='→ pengalaman kerja', me='→ work experience'),
    dict(k='S-02', jump='s-log',
         num='<b class="stat-n tnum"><span data-count="20" data-dec="0">20</span>–<span data-count="40" data-dec="0">40</span></b>',
         li='kasus perbaikan PC', le='PC repair cases',
         mi='→ pengalaman kerja', me='→ work experience'),
    dict(k='S-03', jump='s-sertifikat',
         num='<b class="stat-n sm">MTCNA</b>',
         li='sertifikasi aktif · 2602NA6309', le='active certification · 2602NA6309',
         mi='→ sertifikat', me='→ certificate'),
    dict(k='S-04', jump='s-pendidikan',
         num='<b class="stat-n tnum" data-count="3.61" data-dec="2">3.61</b>',
         li='IPK S1 Informatika', le='Informatics GPA',
         mi='→ pendidikan', me='→ education'),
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


def skill_count(key, lang):
    m = SKILL_MAP.get(key, {'p': [], 'j': []})
    np_, nj_ = len(m['p']), len(m['j'])
    if lang == 'id':
        return f'{np_} proyek' if np_ else (f'{nj_} kerja' if nj_ else '—')
    return f'{np_} proj' if np_ else (f'{nj_} job' if nj_ else '—')


JOBS = [
    dict(org='Prima Karya', when_i='sejak Des 2025', when_e='since Dec 2025', where_i='Makassar', where_e='Makassar',
         role_i='Teknisi IT Support &amp; Jaringan', role_e='IT support &amp; network technician',
         tag_i='aktif', tag_e='active', dot='sig',
         bullets=[
             ('Memasang dan mengonfigurasi lebih dari 100 titik CCTV (kamera, NVR, jalur jaringan) untuk puluhan klien perusahaan dan retail.',
              'Installed and configured 100+ CCTV endpoints (cameras, NVR, network cabling) for dozens of corporate and retail clients.'),
             ('Menyelesaikan 20–40 kasus perbaikan PC di lokasi klien (hardware, software, konektivitas).',
              'Resolved 20–40 PC repair cases at client sites (hardware, software, connectivity).'),
             ('Membangun jaringan LAN/WLAN klien, instalasi Windows, dan pembaruan aplikasi pendukung.',
              'Built client LAN/WLAN networks, installed Windows, and updated supporting applications.'),
         ]),
    dict(org='PT Sinar Galesong Pratama', when_i='Okt–Des 2024', when_e='Oct–Dec 2024', where_i='Makassar', where_e='Makassar',
         role_i='Web Developer &amp; IT Support Intern', role_e='Web developer &amp; IT support intern',
         tag_i='selesai', tag_e='closed', dot='',
         bullets=[
             ('Mengembangkan website portofolio berbasis PHP Laravel untuk operasional tim sales.',
              'Developed a PHP Laravel portfolio website for the sales team operations.'),
             ('Menangani IT support harian karyawan (hardware &amp; software) serta mengelola kode dengan Git/GitHub.',
              'Handled daily employee IT support (hardware &amp; software) and managed code with Git/GitHub.'),
         ]),
]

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
         li='Dashboard telemetri F1 real-time: data balapan langsung dengan tata letak yang terbaca sekilas. Arsitektur client/server terpisah: tampilan dan pengumpul data bisa berjalan di mesin berbeda. Mendukung F1 2023, 2024, dan 2025; berdasarkan proyek Pits n’ Giggles (kredit di README).',
         le='Real-time F1 telemetry dashboard: live race data in a layout readable at a glance. Separate client/server architecture: display and data collector can run on different machines. Supports F1 2023, 2024, and 2025; based on the Pits n’ Giggles project (credited in the README).',
         repo='https://github.com/LIinz27/race-engineer', labi='repo race-engineer', labe='race-engineer repo',
         stack='Python'),
    dict(no='T-05', slug='code-turnitin', cats=['web', 'python'], year='2025–2026',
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

FILTERS = [('all', 'Semua', 'All'), ('web', 'Web', 'Web'), ('python', 'Python', 'Python'),
           ('android', 'Android', 'Android'), ('infra', 'Infrastruktur', 'Infrastructure')]

CERTS = [
    dict(k='C-01', t='MTCNA',
         pi='MikroTik Certified Network Associate. No. 2602NA6309 (Februari 2026 – Februari 2029).',
         pe='MikroTik Certified Network Associate. No. 2602NA6309 (February 2026 – February 2029).',
         links=[(PDF + 'mtcna.pdf', 'Lihat PDF', 'View PDF', 'MTCNA')]),
    dict(k='C-02', t='EF SET Certificate',
         pi='English C1 Advanced, skor 66/100 (2022).', pe='English C1 Advanced, score 66/100 (2022).',
         links=[(PDF + 'ef-set-c1-advanced.pdf', 'Lihat PDF', 'View PDF', 'EF SET')]),
    dict(k='C-03', t='Oracle Academy',
         pi='Java Foundations (2022) dan Database Programming with SQL (2023).',
         pe='Java Foundations (2022) and Database Programming with SQL (2023).',
         links=[(PDF + 'oracle-java-foundations.pdf', 'Java Foundations', 'Java Foundations', 'Java Foundations'),
                (PDF + 'oracle-database-sql.pdf', 'Database SQL', 'Database SQL', 'Database SQL')]),
    dict(k='C-04', t='Digitalent VSGA',
         pi='Junior Web Administrator, Kominfo/BBP3SDM Makassar (2024, 24 jam pelatihan).',
         pe='Junior Web Administrator, Kominfo/BBP3SDM Makassar (2024, 24 training hours).',
         links=[(PDF + 'vsga-junior-web-administrator.pdf', 'Lihat PDF', 'View PDF', 'VSGA')]),
    dict(k='C-05', t='Prokerna',
         pi='Pelatihan Pemrograman Python Tingkat Dasar (2023, predikat Sangat Baik).',
         pe='Python Programming Basics training (2023, grade Excellent).',
         links=[(PDF + 'prokerna-python-dasar.pdf', 'Lihat PDF', 'View PDF', 'Prokerna Python')]),
]

CV_SUM = ('Teknisi IT Support &amp; Jaringan bersertifikat MTCNA: 100+ titik CCTV dan 20–40 kasus perbaikan PC di puluhan '
          'klien perusahaan dan retail. Terbiasa instalasi LAN/WLAN, troubleshooting hardware &amp; software Windows, serta '
          'on-call support mandiri. Menjalankan homelab sendiri (Proxmox VE, Linux server, nginx, Cloudflare Tunnel) dan '
          'mengembangkan aplikasi web serta Android. S1 Informatika (IPK 3.61).')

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
         ni='Menguji pada 97 repositori (Java, JavaScript, Python), di bawah 10 ms per komparasi.',
         ne='Tested on 97 repositories (Java, JavaScript, Python), under 10 ms per comparison.',
         url='https://github.com/LIinz27/Code-Turnitin', lab='github/LIinz27/Code-Turnitin'),
    dict(ti='Situs Portofolio &amp; Hosting Homelab (dasril.my.id)', te='Portfolio site &amp; homelab hosting (dasril.my.id)',
         ri='Developer &amp; Infrastruktur', re_='Developer &amp; infrastructure',
         pi='Membangun situs statis dwibahasa ID/EN bertema gelap dengan animasi GSAP/Lenis dan topologi 3D WebGL Three.js (library di-vendor lokal, build esbuild), serta hosting sendiri: VM Linux (Ubuntu) + nginx + Cloudflare Tunnel, DNS apex/www di Cloudflare, unit systemd.',
         pe='Built a dark-only bilingual ID/EN static site with GSAP/Lenis animation and a 3D WebGL topology (Three.js), libraries vendored locally with an esbuild build step, and self-hosted it: Linux VM (Ubuntu) + nginx + Cloudflare Tunnel, apex/www DNS on Cloudflare, systemd units.',
         ni='', ne='', url='https://github.com/LIinz27/portfolio', lab='github/LIinz27/portfolio'),
    dict(ti='Race Engineer: Telemetri F1', te='Race Engineer: F1 telemetry',
         ri='Tool Python, Proyek Pribadi', re_='Python tool, personal project',
         pi='Dashboard telemetri F1 real-time, arsitektur client/server terpisah; mendukung F1 2023–2025, berdasarkan proyek Pits n’ Giggles (kredit di README).',
         pe='Real-time F1 telemetry dashboard with a separate client/server architecture; supports F1 2023–2025, based on the Pits n’ Giggles project (credited in the README).',
         ni='', ne='', url='https://github.com/LIinz27/race-engineer', lab='github/LIinz27/race-engineer'),
]

TOPO = [
    dict(no='01', key='anda', ti='Anda', te='You', si='peramban · pengunjung', se='browser · visitor'),
    dict(no='02', key='edge', ti='Edge', te='Edge', si='Cloudflare Tunnel', se='Cloudflare Tunnel'),
    dict(no='03', key='situs', ti='Situs', te='Site', si='nginx · berkas statis', se='nginx · static files'),
    dict(no='04', key='vm', ti='3 VM', te='3 VMs', si='Proxmox VE', se='Proxmox VE'),
    dict(no='05', key='pantau', ti='Pantau', te='Monitor', si='pemantauan internal', se='internal monitoring'),
    dict(no='06', key='lapangan', ti='Lapangan', te='Field', si='Prima Karya · Makassar', se='Prima Karya · Makassar'),
    dict(no='07', key='router', ti='Router', te='Router', si='MikroTik · MTCNA', se='MikroTik · MTCNA'),
    dict(no='08', key='cctv', ti='CCTV/NVR', te='CCTV/NVR', si='100+ titik · LAN/WLAN', se='100+ endpoints · LAN/WLAN'),
]

LOG_LINES = [
    ('info', '2020  SMK Muhammadiyah 2 Bontoala, Makassar', '2020  SMK Muhammadiyah 2 Bontoala, Makassar'),
    ('info', '2022  EF SET C1 Advanced · 66/100', '2022  EF SET C1 Advanced · 66/100'),
    ('info', '2024  intern · PT Sinar Galesong Pratama', '2024  intern · PT Sinar Galesong Pratama'),
    ('info', '2025  Prima Karya · IT support &amp; jaringan', '2025  Prima Karya · IT support &amp; networking'),
    ('ok', '100+ titik CCTV terpasang · puluhan klien', '100+ CCTV endpoints installed · dozens of clients'),
    ('ok', '20–40 kasus perbaikan PC selesai', '20–40 PC repair cases resolved'),
    ('info', '2026  S1 Informatika · IPK 3.61', '2026  Bachelor of Informatics · GPA 3.61'),
    ('ok', 'MTCNA 2602NA6309 · aktif s.d. Feb 2029', 'MTCNA 2602NA6309 · valid until Feb 2029'),
    ('info', 'homelab: Proxmox VE · nginx · Cloudflare Tunnel', 'homelab: Proxmox VE · nginx · Cloudflare Tunnel'),
    ('ok', '6 proyek publik · github/LIinz27', '6 public projects · github/LIinz27'),
    ('warn', 'on-call · shift berikutnya menerima tiket', 'on-call · next shift takes tickets'),
]

ERR_CODES = [
    dict(code='404', en='Not Found', ti='Tidak ada rute ke alamat ini.', te='There is no route to this address.',
         pi='Alamat yang kamu buka tidak ada di situs ini. Rute berhenti di hop keempat, tanpa balasan.',
         pe='The address you opened does not exist on this site. The route stops at hop four, with no reply.',
         ei='berhenti di hop 4', ee='stops at hop 4', stop=4),
    dict(code='403', en='Forbidden', ti='Firewall menolak permintaan ini.', te='The firewall refused this request.',
         pi='Alamat ini ada, tetapi akses ke sana ditutup untukmu.', pe='This address exists, but access to it is closed to you.',
         ei='ditahan di gerbang', ee='held at the gate', stop=2),
    dict(code='410', en='Gone', ti='Alamat ini sudah dihapus.', te='This address has been removed.',
         pi='Halaman pernah ada di sini dan sudah tidak dipakai lagi.', pe='A page once lived here and is no longer served.',
         ei='node dimatikan', ee='node decommissioned', stop=4),
    dict(code='500', en='Internal Server Error', ti='Proses gagal di server.', te='The process failed on the server.',
         pi='Permintaanmu sampai, tetapi server gagal menyelesaikannya.', pe='Your request arrived, but the server failed to complete it.',
         ei='proses gagal di hop 3', ee='process failed at hop 3', stop=3),
    dict(code='502', en='Bad Gateway', ti='Gateway tidak mendapat jawaban dari hulu.', te='The gateway got no answer from upstream.',
         pi='Server di depan sana tidak mendapat balasan dari server di belakangnya.',
         pe='The server in front received no reply from the server behind it.',
         ei='hulu diam di hop 3', ee='upstream silent at hop 3', stop=3),
    dict(code='503', en='Service Unavailable', ti='Layanan sedang tidak tersedia.', te='The service is unavailable right now.',
         pi='Situs sedang dirawat atau kelebihan beban. Coba lagi sebentar lagi.',
         pe='The site is under maintenance or overloaded. Try again shortly.',
         ei='menunggu maintenance di hop 4', ee='waiting for maintenance at hop 4', stop=4),
]

HOPS = [
    ('01', 'ANDA', 'YOU', 'peramban', 'browser'),
    ('02', 'EDGE', 'EDGE', 'Cloudflare Tunnel', 'Cloudflare Tunnel'),
    ('03', 'SITUS', 'SITE', 'nginx', 'nginx'),
    ('04', 'RUTE', 'ROUTE', 'tabel rute situs', 'site route table'),
    ('05', 'BALASAN', 'REPLY', 'halaman', 'page'),
]


def num_js():
    """Data JSON untuk JS (label dwibahasa, proyek, node)."""
    data = dict(
        projects=[dict(slug=p['slug'], no=p['no'], year=p['year'], cats=p['cats'],
                       t={'id': p['ti'], 'en': p['te']}, r={'id': p['ri'], 'en': p['re_']},
                       s={'id': p['si'], 'en': p['se']}, l={'id': p['li'], 'en': p['le']},
                       stack=p['stack'], repo=p['repo'], lab={'id': p['labi'], 'en': p['labe']})
                  for p in PROJECTS],
        nodes=[dict(no=n['no'], t={'id': n['ti'], 'en': n['te']}, s={'id': n['si'], 'en': n['se']}) for n in TOPO],
        mail=MAIL,
        skillmap=SKILL_MAP,
        err=[dict(code=e['code'], en=e['en'], t={'id': e['ti'], 'en': e['te']}, p={'id': e['pi'], 'en': e['pe']},
                  end={'id': e['ei'], 'en': e['ee']}, stop=e['stop']) for e in ERR_CODES],
        hops=[dict(no=h[0], t={'id': h[1], 'en': h[2]}, s={'id': h[3], 'en': h[4]}) for h in HOPS],
    )
    return json.dumps(data, ensure_ascii=False).replace('</', '<\\/')


# ------------------------------------------------------------------ komponen HTML

def phead(pid, hi, he, mi, me):
    return (f'<div class="phead"><span class="pid">{pid}</span>'
            f'<h2 class="h2" data-split>{L(hi, he)}</h2>'
            f'<span class="pmeta">{L(mi, me)}</span>'
            f'<i class="pline" aria-hidden="true"></i></div>')


def telemetry():
    return '''<div class="tele" role="status" aria-label="Telemetri konsol">
  <div class="wrap tele-in">
    <span class="tele-i"><i class="dot dot-sig dot-live" id="dotLink" aria-hidden="true"></i><span id="linkTxt"><span data-l="id">TAUTAN</span><span data-l="en">LINK</span> <em>UP</em></span></span>
    <span class="tele-i">UTC <b id="clkUtc" class="tnum">00:00:00</b></span>
    <span class="tele-i">SHIFT <b id="clkShift" class="tnum">00:00:00</b></span>
    <span class="tele-i">TTFB <b id="clkTtfb" class="tnum">— ms</b></span>
    <span class="tele-i"><span data-l="id">BACA</span><span data-l="en">READ</span> <b id="clkRead" class="tnum">0%</b></span>
    <span class="tele-i tele-panel"><b id="telePanel">PANEL 00/08 · BERANDA</b></span>
  </div>
</div>'''


def topbar(with_cari=True):
    cari = ('<button type="button" class="cbtn" id="btnCari" aria-haspopup="dialog" aria-controls="palOvl" '
            'aria-keyshortcuts="Control+K Meta+K">'
            '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" '
            'stroke-linejoin="round" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>'
            '<span class="cari-t"><span data-l="id">Cari</span><span data-l="en">Search</span></span><kbd>Ctrl K</kbd></button>'
            ) if with_cari else ''
    return f'''<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="#top" data-v="home" aria-label="Muhammad Dasril Asdar — beranda">
      <span class="brand-m" aria-hidden="true">MDA</span>
      <span class="brand-t"><b>Dasril Asdar</b><small><span data-l="id">konsol shift · makassar</span><span data-l="en">shift console · makassar</span></small></span>
    </a>
    <nav class="nav" aria-label="Navigasi utama / Main navigation">
      <a class="nav-a" href="#home" data-v="home"><span data-l="id">Beranda</span><span data-l="en">Home</span></a>
      <a class="nav-a" href="#proyek" data-v="proyek"><span data-l="id">Proyek</span><span data-l="en">Projects</span></a>
      <a class="nav-a" href="#cv" data-v="cv">CV</a>
    </nav>
    <div class="top-r">{cari}
      <div class="lang" role="group" aria-label="Bahasa / Language">
        <button type="button" data-lang="id" aria-pressed="true" lang="id">ID</button>
        <button type="button" data-lang="en" aria-pressed="false" lang="en">EN</button>
      </div>
    </div>
  </div>
</header>'''


def hero():
    lines = ''.join(
        f'<div class="lg {lv}"><span class="lg-t">14:02:{i:02d}</span><span class="lg-lv {lv}">{lv.upper()}</span>'
        f'<span class="lg-x">{L(txt_i, txt_e)}</span></div>'
        for i, (lv, txt_i, txt_e) in enumerate(LOG_LINES))
    return f'''<section class="hero wrap" id="s-hero" data-panel="00" data-pn-i="Beranda" data-pn-e="Overview">
  <div class="hero-l">
    <p class="kick"><i class="dot dot-sig dot-live" aria-hidden="true"></i>OPERATOR 01 · MAKASSAR · MTCNA 2602NA6309</p>
    <h1 class="h1" data-split>Muhammad<br>Dasril Asdar</h1>
    <p class="role"><span class="pr" aria-hidden="true">$</span> <span data-l="id">teknisi jaringan &amp; infrastruktur yang juga menulis kode</span><span data-l="en">network &amp; infrastructure technician who also writes code</span></p>
    <div class="acts">
      <a class="btn" href="{CV_PDF}"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11"/><path d="M7.5 11L12 15.5 16.5 11"/><path d="M5 20h14"/></svg><span data-l="id">Unduh CV (PDF)</span><span data-l="en">Download CV (PDF)</span></a>
      <a class="btn btn-ghost" href="#proyek" data-v="proyek"><span data-l="id">Lihat proyek</span><span data-l="en">View projects</span></a>
      <a class="lnk" href="#cv" data-v="cv"><span data-l="id">Baca CV lengkap</span><span data-l="en">Read full CV</span><span class="ar" aria-hidden="true">→</span></a>
    </div>
  </div>
  <aside class="logwrap" aria-label="Log shift">
    <div class="logbar"><span class="lg-tag">tty0</span><span class="lg-title">shift.log</span><span class="lg-right"><i class="dot dot-sig dot-live" aria-hidden="true"></i>tail -f</span></div>
    <div class="logbody" id="logBody" aria-live="off">{lines}</div>
    <div class="logfoot"><span>SHIFT 1/1</span><b aria-hidden="true">·</b><span id="logClock">UTC 00:00:00</span><span class="lf-r">MTCNA 2602NA6309</span></div>
  </aside>
</section>'''


def stats_section():
    cards = ''.join(
        f'<a class="stat rv" href="#{d["jump"]}" data-jump="{d["jump"]}">'
        f'<span class="stat-k">{d["k"]}</span>{d["num"]}'
        f'<span class="stat-l">{L(d["li"], d["le"])}</span>'
        f'<span class="stat-m">{L(d["mi"], d["me"])}</span></a>'
        for d in STATS)
    return (f'<section class="sec wrap" id="s-ringkas" data-panel="01" data-pn-i="Ringkas" data-pn-e="Summary">'
            f'{phead("P-01", "Ringkas", "Summary", "4 metrik · telusuri bukti", "4 metrics · follow the evidence")}'
            f'<div class="stats">{cards}</div></section>')


def topo_section():
    chips = ''.join(
        f'<button type="button" class="nchip" data-node="{i}" aria-pressed="false">'
        f'<span class="n-n">{n["no"]}</span>{L(n["ti"], n["te"])}</button>'
        for i, n in enumerate(TOPO))
    return (f'<section class="sec wrap" id="s-topologi" data-panel="02" data-pn-i="Topologi" data-pn-e="Topology">'
            f'{phead("P-02", "Topologi", "Topology", "8 node · 8 tautan · gulir membangun jaringan", "8 nodes · 8 links · scroll builds the network")}'
            f'<div class="topo">'
            f'<div class="topo-c"><canvas id="topo" aria-hidden="true"></canvas></div>'
            f'<div class="topo-foot">'
            f'<p class="topo-read" id="topoRead" role="status" aria-live="polite">'
            f'{L("node 01–08 · arahkan kursor atau fokus ke chip", "node 01–08 · hover or focus a chip")}</p>'
            f'<p class="topo-hint">{L("seret menggeser · klik menandai", "drag to pan · click to pin")}</p>'
            f'</div></div>'
            f'<div class="nodechips" role="group" aria-label="Node topologi / Topology nodes">{chips}</div>'
            f'</section>')


def skills_section():
    out = []
    for gi, (ti, te, items) in enumerate(SKILLS, 1):
        lis = []
        for ii, (key, li, le) in enumerate(items, 1):
            m = SKILL_MAP.get(key, {'p': [], 'j': []})
            v = min(1.0, (len(m['p']) + len(m['j'])) / 3.0)
            lis.append(
                f'<li><button type="button" class="chip" data-skill="{key}" aria-pressed="false">'
                f'<span class="c-n">{gi}.{ii:02d}</span><span class="c-t">{L(li, le)}</span>'
                f'<span class="c-c">{L(skill_count(key, "id"), skill_count(key, "en"))}</span>'
                f'<i class="c-bar" aria-hidden="true"><i style="--v:{v:.2f}" data-grow="{v:.2f}"></i></i></button></li>')
        out.append(f'<div class="skill rv"><div class="skill-h"><span class="skill-no">{gi:02d}</span>'
                   f'<h3>{L(ti, te)}</h3></div><ul>{"".join(lis)}</ul></div>')
    return (f'<section class="sec wrap" id="s-keahlian" data-panel="03" data-pn-i="Keahlian" data-pn-e="Skills">'
            f'{phead("P-03", "Keahlian", "Skills", "19 chip · pilih untuk menyorot tiket &amp; log", "19 chips · pick to cross-highlight tickets &amp; log")}'
            f'<p class="skill-status" role="status" aria-live="polite">{L("4 grup · pilih chip untuk menyorot proyek dan pekerjaan terkait", "4 groups · pick a chip to highlight related projects and jobs")}</p>'
            f'<div class="skills">{"".join(out)}</div></section>')


def jobs_block():
    rows = []
    for ji, j in enumerate(JOBS):
        lis = ''.join(f'<li>{L(b[0], b[1])}</li>' for b in j['bullets'])
        rows.append(
            f'<div class="job rv" data-job="{ji}"><div class="job-h">'
            f'<span class="job-when">{L(j["when_i"] + " · " + j["where_i"], j["when_e"] + " · " + j["where_e"])}</span>'
            f'<h3>{j["org"]}</h3>'
            f'<span class="job-role">{L(j["role_i"], j["role_e"])}</span>'
            f'<span class="job-tag"><i class="dot {("dot-sig dot-live" if j["dot"] else "")}" aria-hidden="true"></i>{L(j["tag_i"], j["tag_e"])}</span>'
            f'</div><ul class="job-l">{lis}</ul></div>')
    return f'<div class="jobs"><i class="tl" aria-hidden="true"></i>{"".join(rows)}</div>'


def logshift_section():
    return (f'<section class="sec wrap" id="s-log" data-panel="04" data-pn-i="Log shift" data-pn-e="Shift log">'
            f'{phead("P-04", "Log shift", "Shift log", "2 pos · riwayat kerja", "2 posts · work history")}'
            f'{jobs_block()}</section>')


def ticket_row(p, full=False):
    year = f'<i>{p["year"]}</i>' if p['year'] else ''
    tags = ''.join(f'<i>{c}</i>' for c in p['cats'])
    long_ = f'<div class="tkt-long"><p>{L(p["li"], p["le"])}</p></div>' if full else ''
    return (f'<article class="tkt rv{" tkt-full" if full else ""}" data-slug="{p["slug"]}" data-cats="{" ".join(p["cats"])}">'
            f'<button type="button" class="tkt-b" data-open="{p["slug"]}" aria-haspopup="dialog">'
            f'<span class="tkt-no">{p["no"]}</span>'
            f'<span class="tkt-t"><b>{L(p["ti"], p["te"])}</b><em>{L(p["ri"], p["re_"])}</em></span>'
            f'<span class="tkt-meta">{tags}{year}</span>'
            f'<span class="tkt-ar" aria-hidden="true">→</span></button>'
            f'<a class="tkt-repo" href="{p["repo"]}" target="_blank" rel="noopener" aria-label="repo {p["slug"]}">↗</a>'
            f'{long_}</article>')


def filters_block():
    btns = []
    for key, li, le in FILTERS:
        n = len(PROJECTS) if key == 'all' else sum(1 for p in PROJECTS if key in p['cats'])
        btns.append(f'<button type="button" class="fchip" data-filter="{key}" aria-pressed="{str(key == "all").lower()}">'
                    f'{L(li, le)} <b>{n}</b></button>')
    return (f'<div class="filters" role="group" aria-label="Filter proyek / Filter projects">{"".join(btns)}</div>'
            f'<p class="filter-status" role="status" aria-live="polite">{L("6 proyek ditampilkan", "6 projects shown")}</p>')


def tickets_section():
    rows = ''.join(ticket_row(p) for p in PROJECTS)
    return (f'<section class="sec wrap" id="s-tiket" data-panel="05" data-pn-i="Tiket" data-pn-e="Tickets">'
            f'{phead("P-05", "Tiket proyek", "Project tickets", "6 tiket · tiap tautan ke repo publik", "6 tickets · each links to a public repo")}'
            f'{filters_block()}<div class="tickets">{rows}</div>'
            f'<p style="margin:18px 0 0"><a class="lnk" href="#proyek" data-v="proyek">'
            f'{L("Halaman proyek lengkap", "Full projects page")}<span class="ar" aria-hidden="true">→</span></a></p>'
            f'</section>')


def certs_block():
    cards = []
    for ci, c in enumerate(CERTS):
        links = ''.join(
            f'<a class="cert-pdf" href="{href}" data-pdf="{href}" data-cert="{ci}" data-tab="{ti}" data-label="{short}" '
            f'rel="noopener"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true"><path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4"/><path d="M10 13h5"/><path d="M10 17h5"/></svg>'
            f'{L(li, le)}</a>'
            for ti, (href, li, le, short) in enumerate(c['links']))
        cards.append(
            f'<article class="cert rv"><span class="cert-k">{c["k"]}</span><h3>{c["t"]}</h3>'
            f'<p>{L(c["pi"], c["pe"])}</p><div class="cert-l">{links}</div></article>')
    return f'<div class="certs">{"".join(cards)}</div>'


def certs_section():
    return (f'<section class="sec wrap" id="s-sertifikat" data-panel="06" data-pn-i="Sertifikat" data-pn-e="Certificates">'
            f'{phead("P-06", "Sertifikat", "Certificates", "5 sertifikat · 6 PDF", "5 certificates · 6 PDFs")}'
            f'{certs_block()}</section>')


def edu_block():
    return f'''<div class="edu">
  <div>
    <div class="edu-h"><h3>{L("pendidikan", "education")}</h3><span>{L("IPK 3.61 / 4.00", "GPA 3.61 / 4.00")}</span></div>
    <div class="edu-row">
      <h4>Universitas Muhammadiyah Makassar</h4>
      <p>{L("Sarjana Teknik (S1), Teknik Informatika, lulus Januari 2026.", "Bachelor of Engineering (S1), Informatics, graduated January 2026.")}</p>
      <div class="ipk" data-ipk data-grow=".9025" style="--v:0">
        <svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><circle class="ipk-bg" cx="32" cy="32" r="27"/><circle class="ipk-fg" cx="32" cy="32" r="27"/></svg>
        <div class="ipk-t"><b class="tnum" data-count="3.61" data-dec="2">3.61</b><span>{L("IPK · skala 4.00", "GPA · 4.00 scale")}</span></div>
      </div>
    </div>
    <div class="edu-row"><h4>SMK Muhammadiyah 2 Bontoala, Makassar</h4><p>2020</p></div>
  </div>
  <div>
    <div class="edu-h"><h3>{L("bahasa", "languages")}</h3><span>{L("2 bahasa", "2 languages")}</span></div>
    <div class="edu-row">
      <h4>{L("Indonesia", "Indonesian")}</h4><p>{L("penutur asli", "native speaker")}</p>
      <div class="bar" role="progressbar" aria-label="Indonesia" aria-valuemin="0" aria-valuemax="100" aria-valuenow="100"><i style="--v:0" data-grow="1"></i></div>
      <div class="bar-lab"><span>{L("skor", "score")}</span><span>100</span></div>
    </div>
    <div class="edu-row">
      <h4>{L("Inggris", "English")}</h4><p>{L("C1 Advanced (EF SET 66/100, sertifikat 2022)", "C1 Advanced (EF SET 66/100, certificate 2022)")}</p>
      <div class="bar" role="progressbar" aria-label="English — EF SET" aria-valuemin="0" aria-valuemax="100" aria-valuenow="66"><i style="--v:0" data-grow=".66"></i></div>
      <div class="bar-lab"><span>EF SET C1</span><span>66 / 100</span></div>
    </div>
  </div>
</div>'''


def edu_section():
    return (f'<section class="sec wrap" id="s-pendidikan" data-panel="07" data-pn-i="Pendidikan" data-pn-e="Education">'
            f'{phead("P-07", "Pendidikan &amp; bahasa", "Education &amp; languages", "2 institusi · 2 bahasa", "2 institutions · 2 languages")}'
            f'{edu_block()}</section>')


def contact_block():
    return f'''<div class="cbox rv">
  <div>
    <h2>{L("Mari bicara.", "Let’s talk.")}</h2>
    <a class="mail" href="mailto:{MAIL}">{MAIL}</a>
  </div>
  <div class="cbox-acts">
    <button type="button" class="btn btn-ghost copy" data-copy="{MAIL}" data-msg-i="Email disalin: {MAIL}" data-msg-e="Email copied: {MAIL}">{L("Salin email", "Copy email")}</button>
    <a class="btn" href="{CV_PDF}">{L("Unduh CV (PDF)", "Download CV (PDF)")}</a>
    <a class="lnk" href="{GH}" target="_blank" rel="noopener">github · LIinz27<span class="ar" aria-hidden="true">↗</span></a>
  </div>
</div>'''


def contact_section():
    return (f'<section class="sec wrap" id="s-kontak" data-panel="08" data-pn-i="Kontak" data-pn-e="Contact">'
            f'{phead("P-08", "Kontak", "Contact", "dispatch · email · repo", "dispatch · email · repo")}'
            f'{contact_block()}</section>')


def footer():
    return f'''<footer class="foot">
  <div class="wrap foot-in">
    <span><b>KONSOL SHIFT</b> · r4 · {L("mockup lokal — belum live", "local mockup — not live")}</span>
    <span>© 2026 Muhammad Dasril Asdar</span>
    <span class="f-r">
      <a href="{GH}" target="_blank" rel="noopener">github ↗</a>
      <a href="#top" data-top>↑ {L("ke atas", "to top")}</a>
    </span>
  </div>
</footer>'''


def proyek_view():
    rows = ''.join(ticket_row(p, full=True) for p in PROJECTS)
    return f'''<div class="view" id="v-proyek" hidden>
  <div class="wrap vhead">
    <p class="vk"><i class="dot dot-sig dot-live" aria-hidden="true"></i>{L("TIKET · 6 · REPO PUBLIK", "TICKETS · 6 · PUBLIC REPOS")}</p>
    <h1 class="h1" data-split>{L("Proyek", "Projects")}</h1>
    <p class="vlead">{L(
        "Enam tiket yang tercatat di konsol ini: dari kasir resto offline sampai situs yang sedang kamu baca. Setiap tiket mengarah ke repositori publik; semua angka yang disebut ada di CV.",
        "Six tickets on this console: from an offline restaurant till to the site you are reading. Each ticket links to a public repository; every number mentioned comes from the CV.")}</p>
  </div>
  <section class="wrap" style="padding-bottom:clamp(48px,7vh,88px)">
    {filters_block()}
    <div class="tickets">{rows}</div>
  </section>
</div>'''


def cv_view():
    cards = ''.join(
        f'<article class="cvcard rv"><h3>{L(p["ti"], p["te"])}</h3>'
        f'<p class="cv-role">{L(p["ri"], p["re_"])}</p><p>{L(p["pi"], p["pe"])}</p>'
        + (f'<p class="cv-num">{L(p["ni"], p["ne"])}</p>' if p["ni"] or p["ne"] else '')
        + f'<p class="cv-num"><a href="{p["url"]}" target="_blank" rel="noopener">{p["lab"]} ↗</a></p></article>'
        for p in CV_PROJ)
    return f'''<div class="view" id="v-cv" hidden>
  <div class="wrap vhead">
    <p class="vk"><i class="dot dot-sig dot-live" aria-hidden="true"></i>CV · 2026 · MAKASSAR</p>
    <h1 class="h1" data-split>Curriculum Vitae</h1>
    <p class="vlead">{L("Satu lembar, isi sama dengan PDF CV. Versi PDF ada di tombol di bawah.", "One page, same content as the CV PDF. The PDF version is one button below.")}</p>
    <p style="margin-top:14px"><a class="btn" href="{CV_PDF}">{L("Unduh CV (PDF)", "Download CV (PDF)")}</a></p>
  </div>
  <div class="wrap cv">
    <section class="cvsec">
      <h2>{L("Ringkasan profil", "Profile summary")}</h2>
      <p class="cv-lead">{L(CV_SUM, "MTCNA-certified IT support &amp; network technician: 100+ CCTV endpoints and 20–40 PC repair cases for dozens of corporate and retail clients. Experienced in LAN/WLAN installation, Windows hardware &amp; software troubleshooting, and independent on-call support. Runs a personal homelab (Proxmox VE, Linux servers, nginx, Cloudflare Tunnel) and builds web and Android applications. Bachelor of Informatics (GPA 3.61).")}</p>
    </section>
    <section class="cvsec">
      <h2>{L("Pengalaman kerja", "Work experience")}</h2>
      {jobs_block()}
    </section>
    <section class="cvsec">
      <h2>{L("Proyek", "Projects")}</h2>
      <div class="cvproj">{cards}</div>
    </section>
    <section class="cvsec">
      <h2>{L("Sertifikasi", "Certificates")}</h2>
      {certs_block()}
    </section>
    <section class="cvsec">
      <h2>{L("Pendidikan &amp; bahasa", "Education &amp; languages")}</h2>
      {edu_block()}
    </section>
    <section class="cvsec">
      <h2>{L("Kontak", "Contact")}</h2>
      {contact_block()}
    </section>
  </div>
</div>'''


def home_view():
    return (f'<div class="view" id="v-home">'
            f'{hero()}{stats_section()}{topo_section()}{skills_section()}{logshift_section()}'
            f'{tickets_section()}{certs_section()}{edu_section()}{contact_section()}'
            f'</div>')


def overlays():
    return '''<div class="peek" id="peek" aria-hidden="true">
  <div class="peek-bar"><span id="peekNo">T-01</span><span id="peekYr">2026</span><span class="pk-r" id="peekSt">web</span></div>
  <div class="peek-in">
    <b id="peekT"></b>
    <em id="peekR"></em>
    <p id="peekD"></p>
    <span class="peek-f"><i class="dot dot-sig" aria-hidden="true"></i><span id="peekStack"></span></span>
  </div>
</div>
<div class="toast" id="toast" role="status" aria-live="polite"></div>

<div class="ovl" id="palOvl" hidden>
  <div class="pal" role="dialog" aria-modal="true" aria-labelledby="palTitle">
    <div class="pal-top">
      <span class="p-ic" aria-hidden="true">⌘K</span>
      <h2 id="palTitle" style="position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)"><span data-l="id">Cari di konsol</span><span data-l="en">Search the console</span></h2>
      <input id="palIn" type="text" role="combobox" aria-expanded="true" aria-controls="palList" aria-autocomplete="list" aria-activedescendant="" autocomplete="off" spellcheck="false" placeholder="cari bagian, tiket, sertifikat, keahlian…">
      <kbd class="kbd">Esc</kbd>
    </div>
    <ul class="pal-list" id="palList" role="listbox" aria-label="Hasil pencarian"></ul>
    <div class="pal-foot"><span>↑↓ <span data-l="id">pilih</span><span data-l="en">select</span></span><span>↵ <span data-l="id">buka</span><span data-l="en">open</span></span><span>Esc <span data-l="id">tutup</span><span data-l="en">close</span></span></div>
  </div>
</div>

<div class="ovl" id="dlgOvl" hidden>
  <div class="dlg" role="dialog" aria-modal="true" aria-labelledby="dlgTitle">
    <button type="button" class="dlg-x" id="dlgX" aria-label="Tutup / Close">×</button>
    <p class="dlg-k" id="dlgK">TIKET</p>
    <h3 id="dlgTitle"></h3>
    <p class="dlg-role" id="dlgRole"></p>
    <p class="dlg-desc" id="dlgDesc"></p>
    <div class="dlg-tags" id="dlgTags"></div>
    <div class="dlg-acts">
      <a class="btn" id="dlgRepo" href="#" target="_blank" rel="noopener"><span data-l="id">Buka repo</span><span data-l="en">Open repo</span> ↗</a>
      <button type="button" class="btn btn-ghost" id="dlgCopy"><span data-l="id">Salin tautan</span><span data-l="en">Copy link</span></button>
    </div>
  </div>
</div>

<div class="ovl" id="certOvl" hidden>
  <div class="dlg dlg-cert" role="dialog" aria-modal="true" aria-labelledby="certTitle">
    <button type="button" class="dlg-x" id="certX" aria-label="Tutup / Close">×</button>
    <p class="dlg-k">SERTIFIKAT · PDF</p>
    <h3 id="certTitle"></h3>
    <div class="cert-tabs" role="tablist" id="certTabs"></div>
    <iframe class="cert-frame" id="certFrame" title="Pratinjau sertifikat PDF" src="about:blank"></iframe>
    <div class="dlg-acts" style="margin-top:14px">
      <a class="btn" id="certDl" href="#" target="_blank" rel="noopener"><span data-l="id">Unduh PDF</span><span data-l="en">Download PDF</span> ↗</a>
    </div>
  </div>
</div>'''


def page(title, desc, body, js, extra_body_class=''):
    return f'''<!doctype html>
<html lang="id" data-lang="id" data-view="home">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta name="color-scheme" content="dark">
<link rel="icon" href="../../assets/favicon.svg">
<script>document.documentElement.classList.add('js');</script>
<style>
{CSS}
</style>
</head>
<body id="top"{(' class="' + extra_body_class + '"') if extra_body_class else ''}>
{body}
<script>
{GSAP}
</script>
<script>
window.R4D = {num_js()};
{js}
</script>
</body>
</html>
'''


def build_home():
    body = f'''<a class="skip" href="#main"><span data-l="id">Lewati ke isi</span><span data-l="en">Skip to content</span></a>
{telemetry()}
{topbar(True)}
<div class="veil" id="veil" aria-hidden="true"><span class="veil-in" id="veilTxt"></span></div>
<main id="main">
{home_view()}
{proyek_view()}
{cv_view()}
</main>
{footer()}
{overlays()}'''
    return page('Muhammad Dasril Asdar · KONSOL SHIFT · r4 (mockup lokal)',
                'r4 KONSOL SHIFT: satu konsep konsol operator jaringan untuk seluruh halaman — telemetry strip, log shift, topologi yang membangun sendiri, tiket proyek, sertifikat. Mockup lokal, belum live.',
                body, APP_JS)


def build_error():
    codes = ''.join(
        f'<button type="button" class="codeb" data-code="{c["code"]}" aria-pressed="{str(c["code"] == "404").lower()}">{c["code"]}</button>'
        for c in ERR_CODES)
    hops = ''.join(
        f'<div class="hop" data-hop="{i}"><i class="hop-dot" aria-hidden="true"></i>'
        f'<button type="button" data-hopbtn="{i}" aria-label="hop {h[0]} — {h[1]}">'
        f'<span class="h-n">HOP {h[0]}</span><span class="h-t">{L(h[1], h[2])}</span></button></div>'
        for i, h in enumerate(HOPS, 1))
    body = f'''<a class="skip" href="#main"><span data-l="id">Lewati ke isi</span><span data-l="en">Skip to content</span></a>
<div class="tele" role="status" aria-label="Telemetri konsol">
  <div class="wrap tele-in">
    <span class="tele-i"><i class="dot dot-alarm dot-live" aria-hidden="true"></i>ALARM <em style="color:var(--alarm)" id="teleAlarm">404</em></span>
    <span class="tele-i">UTC <b id="clkUtc" class="tnum">00:00:00</b></span>
    <span class="tele-i">SHIFT <b id="clkShift" class="tnum">00:00:00</b></span>
    <span class="tele-i">TTFB <b id="clkTtfb" class="tnum">— ms</b></span>
    <span class="tele-i"><span data-l="id">HOP</span><span data-l="en">HOPS</span> <b class="tnum" id="clkHop">5</b></span>
    <span class="tele-i tele-panel"><b id="telePanel">ALARM · HOP 4/5</b></span>
  </div>
</div>
{topbar(False)}
<div class="veil" id="veil" aria-hidden="true"><span class="veil-in" id="veilTxt"></span></div>
<main id="main">
  <section class="err wrap">
    <div>
      <p class="kick"><i class="dot dot-alarm dot-live" aria-hidden="true"></i>ALARM · NO ROUTE TO HOST</p>
      <div class="err-code" id="errCode" data-split>404</div>
      <h1 class="err-t" id="errT"></h1>
      <p class="err-p" id="errP"></p>
      <div class="err-acts">
        <a class="btn" href="r4.html"><span data-l="id">← Kembali ke beranda</span><span data-l="en">← Back to home</span></a>
        <a class="btn btn-ghost" href="r4.html#proyek"><span data-l="id">Buka proyek</span><span data-l="en">Open projects</span></a>
        <a class="btn btn-ghost" href="r4.html#cv">CV</a>
      </div>
      <div class="codes" role="group" aria-label="Kode error / Error codes">{codes}</div>
      <p class="filter-status">{L("pilih kode untuk melihat di hop mana permintaan berhenti", "pick a code to see which hop the request stops at")}</p>
    </div>
    <aside class="logwrap" aria-label="Alarm log">
      <div class="logbar"><span class="lg-tag">tty1</span><span class="lg-title">alarm.log</span><span class="lg-right"><i class="dot dot-alarm dot-live" aria-hidden="true"></i>tail -f</span></div>
      <div class="logbody" id="alarmBody"></div>
      <div class="logfoot"><span>ALARM 0x194</span><b aria-hidden="true">·</b><span id="logClock">UTC 00:00:00</span><span class="lf-r">KONSOL SHIFT</span></div>
    </aside>
  </section>
  <section class="wrap" style="padding-bottom:clamp(32px,6vh,64px)">
    <div class="tracebox">
      <div class="trace" id="trace">
        <div class="trace-line"><i id="traceFill"></i></div>
        <span class="pkt" id="pkt"></span>
        {hops}
      </div>
      <p class="trace-read" id="traceRead" role="status" aria-live="polite"></p>
      <p style="margin:14px 0 0;text-align:center"><button type="button" class="btn btn-ghost" id="traceReplay"><span data-l="id">Putar ulang rute</span><span data-l="en">Replay route</span></button></p>
    </div>
  </section>
</main>
{footer()}
<div class="toast" id="toast" role="status" aria-live="polite"></div>'''
    return page('404 · ALARM · KONSOL SHIFT · r4 (mockup lokal)',
                'r4 halaman error: konsol alarm — kode 403/404/410/500/502/503, rute berhenti di hop yang gagal. Mockup lokal, belum live.',
                body, ERR_JS)


if __name__ == '__main__':
    (OUT / 'r4.html').write_text(build_home(), encoding='utf-8')
    (OUT / 'r4-error.html').write_text(build_error(), encoding='utf-8')
    print('r4.html', (OUT / 'r4.html').stat().st_size)
    print('r4-error.html', (OUT / 'r4-error.html').stat().st_size)
