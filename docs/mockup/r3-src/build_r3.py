#!/usr/bin/env python3
"""Bangun 3 kandidat r3 (3D-first, Three.js) + halaman error dari r3-src.

Jalankan: python3 build_r3.py [out_dir]
Menulis: r3-1.html r3-2.html r3-3.html r3-1-error.html r3-2-error.html r3-3-error.html
Halaman mandiri: CSS (font base64), JS modul (core + scene + shell), SVG fallback semua inline.
Three.js r169 diambil dari CDN lewat import map.
"""
import base64
import html
import json
import pathlib
import re
import sys

SRC = pathlib.Path(__file__).resolve().parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else SRC.parent / 'out'
OUT.mkdir(exist_ok=True, parents=True)

THREE_VER = '0.169.0'
CDN = f'https://cdn.jsdelivr.net/npm/three@{THREE_VER}'
CV_PDF = 'https://dasril.my.id/assets/cv/cv-dasril-2026-12.pdf'
MAIL = 'dasril.hasdar27@gmail.com'

ERRDATA = json.loads((SRC / 'error-data.json').read_text(encoding='utf-8'))


def esc(s):
    return html.escape(s, quote=False)


def font_css():
    sg = base64.b64encode((SRC / 'fonts' / 'space-grotesk-var.woff2').read_bytes()).decode()
    ibm = base64.b64encode((SRC / 'fonts' / 'ibm-plex-mono-500.woff2').read_bytes()).decode()
    return (
        "@font-face{font-family:'Space Grotesk';src:url(data:font/woff2;base64," + sg + ") format('woff2');"
        "font-weight:300 700;font-style:normal;font-display:swap}\n"
        "@font-face{font-family:'IBM Plex Mono';src:url(data:font/woff2;base64," + ibm + ") format('woff2');"
        "font-weight:500;font-style:normal;font-display:swap}\n"
    )


CSS = font_css() + (SRC / 'base.css').read_text(encoding='utf-8')


def js_bundle(scene_name):
    """Gabung core + scene + shell jadi satu modul. Three.js di-import dinamis lewat
    loadThree() supaya fallback (reduced-motion / layar kecil) tidak mengunduh Three sama sekali."""
    core = (SRC / 'core.js').read_text(encoding='utf-8')
    scene = (SRC / f'{scene_name}.js').read_text(encoding='utf-8')
    shell = (SRC / 'shell.js').read_text(encoding='utf-8')
    addons = []  # (module_path, [names])

    def prep(src):
        out = []
        for line in src.splitlines():
            m = re.match(r"^import \{ ([^}]+) \} from '(three/addons/[^']+)';$", line)
            if m:
                names = [n.strip() for n in m.group(1).split(',')]
                addons.append((m.group(2), names))
                continue
            if re.match(r"^import .* from '(?:three|\./core\.js)';$", line):
                continue
            if line.strip() == 'export { THREE };':
                continue
            line = re.sub(r'^export (?=(?:const|function|class|let|var) )', '', line)
            out.append(line)
        return '\n'.join(out)

    core_js = prep(core)
    scene_js = prep(scene)

    # dedupe addon paths, merge names
    merged = {}
    for path_, names in addons:
        merged.setdefault(path_, [])
        for n in names:
            if n not in merged[path_]:
                merged[path_].append(n)
    addon_list = list(merged.items())
    all_names = [n for _, names in addon_list for n in names]

    mods = ["import('three')"] + [f"import('{p}')" for p, _ in addon_list]
    assigns = ["THREE = m[0];"]
    for i, (_, names) in enumerate(addon_list, 1):
        for n in names:
            assigns.append(f"{n} = m[{i}].{n};")
    loader = (
        "let THREE;\n" + ''.join(f"let {n};\n" for n in all_names) +
        "async function loadThree() {\n"
        "  if (THREE) return;\n"
        f"  const m = await Promise.all([{', '.join(mods)}]);\n"
        "  " + "\n  ".join(assigns) + "\n"
        "}\n"
    )
    bundle = loader + core_js + '\n' + scene_js + '\n' + shell
    assert '</script' not in bundle.lower(), 'bundle memuat </script'
    return bundle


def parse_dev(scene_name):
    s = (SRC / f'{scene_name}.js').read_text(encoding='utf-8')
    i = s.index('const DEV = {')
    j = s.index('\n};', i)
    blk = s[i:j]
    items = []
    for m in re.finditer(r"\n  (\w+): \{\n    id: '(\w+)', k: '(\d+)',", blk):
        key, did, k = m.groups()
        rest = blk[m.end():m.end() + 1600]
        tm = re.search(r"t: \{ id: '([^']*)', en: '([^']*)' \}", rest)
        mm = re.search(r"m: \{ id: '([^']*)', en: '([^']*)' \}", rest)
        assert tm and mm, key
        items.append(dict(key=key, k=k, t=tm.group(1), t_en=tm.group(2), m=mm.group(1), m_en=mm.group(2)))
    return items


def bi(id_html, en_html):
    return f'<div data-l="id">{id_html}</div><div data-l="en">{en_html}</div>'


def art(name):
    s = (SRC / f'{name}.svg').read_text(encoding='utf-8').strip()
    return s


# ------------------------------------------------------------------ konten nyata

STATS = {
    'id': '<div class="stats"><div class="stat"><b>100+</b><span>kamera CCTV</span></div>'
          '<div class="stat"><b>20-40</b><span>kasus perbaikan PC</span></div>'
          '<div class="stat"><b>MTCNA</b><span>sertifikasi aktif</span></div>'
          '<div class="stat"><b>3.61</b><span>IPK S1 Informatika</span></div></div>',
    'en': '<div class="stats"><div class="stat"><b>100+</b><span>CCTV cameras</span></div>'
          '<div class="stat"><b>20-40</b><span>PC repair cases</span></div>'
          '<div class="stat"><b>MTCNA</b><span>active certification</span></div>'
          '<div class="stat"><b>3.61</b><span>Informatics GPA</span></div></div>',
}

ABOUT = {
    'id': '<div class="sec-h"><h2 class="h2">Topologi yang saya pasang dan rawat.</h2></div>'
          '<p class="lead">Teknisi IT Support &amp; Jaringan bersertifikat MTCNA: 100+ titik CCTV dan 20-40 kasus '
          'perbaikan PC di puluhan klien perusahaan dan retail. Terbiasa instalasi LAN/WLAN, troubleshooting hardware '
          '&amp; software Windows, serta on-call support mandiri. Menjalankan homelab sendiri (Proxmox VE, Linux server, '
          'nginx, Cloudflare Tunnel) dan mengembangkan aplikasi web serta Android. S1 Informatika (IPK 3.61).</p>'
          '<dl class="facts">'
          '<div><dt>lokasi</dt><dd>Makassar, Indonesia</dd></div>'
          '<div><dt>sertifikasi</dt><dd>MTCNA 2602NA6309</dd></div>'
          '<div><dt>pendidikan</dt><dd>Universitas Muhammadiyah Makassar / Sarjana Teknik (S1), Teknik Informatika</dd></div>'
          '<div><dt>bahasa</dt><dd>Indonesia, Inggris (C1 Advanced)</dd></div>'
          '<div><dt>fokus</dt><dd>CCTV, LAN/WLAN, server</dd></div>'
          '<div><dt>kode</dt><dd>Web, Laravel, Rust</dd></div></dl>',
    'en': '<div class="sec-h"><h2 class="h2">The topology I install and maintain.</h2></div>'
          '<p class="lead">MTCNA-certified IT support &amp; network technician: 100+ CCTV endpoints and 20-40 PC repair '
          'cases for dozens of corporate and retail clients. Experienced in LAN/WLAN installation, Windows hardware '
          '&amp; software troubleshooting, and independent on-call support. Runs a personal homelab (Proxmox VE, Linux '
          'servers, nginx, Cloudflare Tunnel) and builds web and Android applications. Bachelor of Informatics (GPA 3.61).</p>'
          '<dl class="facts">'
          '<div><dt>location</dt><dd>Makassar, Indonesia</dd></div>'
          '<div><dt>certification</dt><dd>MTCNA 2602NA6309</dd></div>'
          '<div><dt>education</dt><dd>Universitas Muhammadiyah Makassar / Bachelor of Engineering (S1), Informatics</dd></div>'
          '<div><dt>languages</dt><dd>Indonesian, English (C1 Advanced)</dd></div>'
          '<div><dt>focus</dt><dd>CCTV, LAN/WLAN, servers</dd></div>'
          '<div><dt>code</dt><dd>Web, Laravel, Rust</dd></div></dl>',
}

SKILLS = {
    'id': [
        ('IT Support &amp; Infrastruktur', ['CCTV/NVR (100+ titik)', 'Jaringan LAN/WLAN &amp; penarikan kabel', 'Router MikroTik',
                                            'Troubleshooting hardware &amp; perakitan PC', 'Instalasi Windows', 'On-call support']),
        ('Server &amp; Jaringan', ['Proxmox VE (VM)', 'Linux server (Ubuntu/Debian)', 'Homelab (self-hosting)', 'AI (LLM &amp; agent workflow)']),
        ('Pemrograman &amp; Web', ['JavaScript', 'Python', 'PHP (Laravel)', 'Rust', 'HTML5 &amp; CSS3 (Tailwind CSS)', 'Alpine.js']),
        ('Database &amp; Tools', ['MySQL', 'SQLite', 'Git/GitHub']),
    ],
    'en': [
        ('IT support &amp; infrastructure', ['CCTV/NVR (100+ endpoints)', 'LAN/WLAN networking &amp; cabling', 'MikroTik routers',
                                             'Hardware troubleshooting &amp; PC assembly', 'Windows installation', 'On-call support']),
        ('Servers &amp; networking', ['Proxmox VE (VMs)', 'Linux servers (Ubuntu/Debian)', 'Homelab (self-hosting)', 'AI (LLM &amp; agent workflow)']),
        ('Programming &amp; web', ['JavaScript', 'Python', 'PHP (Laravel)', 'Rust', 'HTML5 &amp; CSS3 (Tailwind CSS)', 'Alpine.js']),
        ('Databases &amp; tools', ['MySQL', 'SQLite', 'Git/GitHub']),
    ],
}


def skills_block(lang):
    groups = []
    for gi, (title, items) in enumerate(SKILLS[lang], 1):
        lis = ''.join(f'<li><span class="mono">{gi}.{ii:02d}</span><span>{it}</span></li>' for ii, it in enumerate(items, 1))
        groups.append(f'<div class="skill"><span class="skill-no">{gi:02d}</span><h3>{title}</h3><ul>{lis}</ul></div>')
    sub = '4 grup' if lang == 'id' else '4 groups'
    return (f'<div class="sec-h"><h2 class="h2">{"Keahlian" if lang == "id" else "Skills"}</h2>'
            f'<span class="mono">{sub}</span></div><div class="skills">{"".join(groups)}</div>')


JOBS = {
    'id': [
        ('Prima Karya', 'sejak Desember 2025, Makassar', 'Teknisi IT Support &amp; Jaringan', [
            'Memasang dan mengonfigurasi lebih dari 100 titik CCTV (kamera, NVR, jalur jaringan) untuk puluhan klien perusahaan dan retail.',
            'Menyelesaikan 20-40 kasus perbaikan PC di lokasi klien (hardware, software, konektivitas).',
            'Membangun jaringan LAN/WLAN klien, instalasi Windows, dan pembaruan aplikasi pendukung.',
        ]),
        ('PT Sinar Galesong Pratama', 'Oktober 2024 sampai Desember 2024, Makassar', 'Web Developer &amp; IT Support Intern', [
            'Mengembangkan website portofolio berbasis PHP Laravel untuk operasional tim sales.',
            'Menangani IT support harian karyawan (hardware &amp; software) serta mengelola kode dengan Git/GitHub.',
        ]),
    ],
    'en': [
        ('Prima Karya', 'since December 2025, Makassar', 'IT support &amp; network technician', [
            'Installed and configured 100+ CCTV endpoints (cameras, NVR, network cabling) for dozens of corporate and retail clients.',
            'Resolved 20-40 PC repair cases at client sites (hardware, software, connectivity).',
            'Built client LAN/WLAN networks, installed Windows, and updated supporting applications.',
        ]),
        ('PT Sinar Galesong Pratama', 'October 2024 to December 2024, Makassar', 'Web developer &amp; IT support intern', [
            'Developed a PHP Laravel portfolio website for the sales team operations.',
            'Handled daily employee IT support (hardware &amp; software) and managed code with Git/GitHub.',
        ]),
    ],
}


def jobs_block(lang):
    rows = []
    for org, when, role, bullets in JOBS[lang]:
        lis = ''.join(f'<li>{b}</li>' for b in bullets)
        rows.append(f'<div class="job"><div><h3>{org}</h3><span class="mono">{when}</span></div>'
                    f'<div><p class="job-role">{role}</p><ul>{lis}</ul></div></div>')
    sub = '2 tempat' if lang == 'id' else '2 places'
    return (f'<div class="sec-h"><h2 class="h2">{"Pengalaman kerja" if lang == "id" else "Work experience"}</h2>'
            f'<span class="mono">{sub}</span></div><div class="jobs">{"".join(rows)}</div>')


PROJECTS = [
    dict(no='01', slug='kedaiin', year='2026',
         title_i='Kedaiin POS', title_e='Kedaiin POS',
         role_i='Pembuat produk POS', role_e='POS product maker',
         short_i='Aplikasi kasir (point of sale); repositori publik Kedaiin-release memuat feed pembaruan rilis, kode aplikasi bersifat privat.',
         short_e='Point-of-sale app; the public Kedaiin-release repository carries the release update feed, the application code stays private.',
         long_i='Aplikasi kasir (point of sale) untuk resto: aplikasi tablet pelayan dan PC kasir/pelayan, plus server di PC resto. Pembaruan lewat feed publik update.json (versi, sha256, URL paket); resto tetap jalan penuh tanpa internet. Kode aplikasi tidak dipublikasikan; repo Kedaiin-release hanya memuat feed dan paket rilis.',
         long_e='Point-of-sale app for restaurants: a waiter tablet app and a cashier/waiter PC app, plus a server on the restaurant PC. Updates through the public update.json feed (version, sha256, package URL); the restaurant keeps running fully offline. Application code is not published; the Kedaiin-release repo only carries the feed and release packages.',
         repo='https://github.com/LIinz27/Kedaiin-release', lab_i='feed rilis Kedaiin-release', lab_e='Kedaiin-release feed',
         stack='POS / Kedaiin-release'),
    dict(no='02', slug='pc-monitor', year='2026',
         title_i='PC Monitor', title_e='PC Monitor',
         role_i='Pemantau PC &amp; server', role_e='PC &amp; server monitor',
         short_i='Alat pemantauan kondisi PC dan server, ditulis dalam TypeScript.',
         short_e='PC and server condition monitoring tool, written in TypeScript.',
         long_i='Ditulis dalam TypeScript dengan Next.js.',
         long_e='Written in TypeScript with Next.js.',
         repo='https://github.com/LIinz27/pc-monitor', lab_i='repo pc-monitor', lab_e='pc-monitor repo',
         stack='TypeScript'),
    dict(no='03', slug='sceatt', year='2026',
         title_i='Sceatt', title_e='Sceatt',
         role_i='Aplikasi keuangan pribadi, Android', role_e='Personal finance app, Android',
         short_i='Aplikasi Android pencatatan keuangan pribadi: inti Rust dengan antarmuka WebView.',
         short_e='Personal finance tracking Android app: Rust core with a WebView interface.',
         long_i='Aplikasi Android pencatatan keuangan pribadi: dompet harian, kepemilikan emas UBS, dan simpanan berbunga. Offline-first: data tinggal di SQLite HP; koneksi keluar hanya untuk mengambil harga emas. Inti Rust (JNI) dengan antarmuka WebView; dibangun tanpa Gradle.',
         long_e='Personal finance Android app: daily wallets, UBS gold holdings, and interest-bearing savings. Offline-first: data stays in on-device SQLite; the only outbound connection fetches gold prices. Rust core (JNI) with a WebView interface; built without Gradle.',
         repo='https://github.com/LIinz27/sceatt', lab_i='repo sceatt', lab_e='sceatt repo',
         stack='Rust / WebView'),
    dict(no='04', slug='race-engineer', year='',
         title_i='Race Engineer', title_e='Race Engineer',
         role_i='Tool Python', role_e='Python tool',
         short_i='Dashboard telemetri F1 real-time untuk balapan.',
         short_e='Real-time F1 telemetry dashboard for races.',
         long_i='Dashboard telemetri F1 real-time: data balapan langsung dengan tata letak yang terbaca sekilas. Arsitektur client/server terpisah: tampilan dan pengumpul data bisa berjalan di mesin berbeda. Mendukung F1 2023, 2024, dan 2025; berdasarkan proyek Pits n’ Giggles (kredit di README).',
         long_e='Real-time F1 telemetry dashboard: live race data in a layout readable at a glance. Separate client/server architecture: display and data collector can run on different machines. Supports F1 2023, 2024, and 2025; based on the Pits n’ Giggles project (credited in the README).',
         repo='https://github.com/LIinz27/race-engineer', lab_i='repo race-engineer', lab_e='race-engineer repo',
         stack='Python'),
    dict(no='05', slug='code-turnitin', year='2025-2026',
         title_i='Code-Turnitin', title_e='Code-Turnitin',
         role_i='Fullstack Developer, skripsi', role_e='Fullstack Developer, thesis',
         short_i='Sistem deteksi kemiripan source code (Winnowing + Jaccard Similarity): backend Python/Flask dengan rolling hash Rabin-Karp, antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js).',
         short_e='Source-code similarity detection system (Winnowing + Jaccard similarity): Python/Flask backend with Rabin-Karp rolling hash, two-column comparison interface (Tailwind CSS, Alpine.js).',
         long_i='Sistem deteksi kemiripan source code dengan algoritma Winnowing dan Jaccard Similarity. Backend Python/Flask dengan rolling hash Rabin-Karp; antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js). Diuji pada 97 repositori (Java, JavaScript, Python), di bawah 10 ms per komparasi.',
         long_e='Source-code similarity detection system using Winnowing and Jaccard similarity. Python/Flask backend with Rabin-Karp rolling hash; two-column comparison interface (Tailwind CSS, Alpine.js). Tested on 97 repositories (Java, JavaScript, Python), under 10 ms per comparison.',
         repo='https://github.com/LIinz27/Code-Turnitin', lab_i='repo Code-Turnitin', lab_e='Code-Turnitin repo',
         stack='Python / Flask / Tailwind CSS / Alpine.js'),
    dict(no='06', slug='portfolio', year='2026',
         title_i='Situs Portofolio (dasril.my.id)', title_e='Portfolio Site (dasril.my.id)',
         role_i='Developer &amp; Infrastruktur', role_e='Developer &amp; Infrastructure',
         short_i='Situs statis dwibahasa ID/EN bertema gelap dengan animasi GSAP/Lenis dan topologi 3D WebGL (Three.js); library di-vendor lokal, dibundel esbuild. Di-host sendiri: nginx di VM Proxmox VE + Cloudflare Tunnel.',
         short_e='Dark-only bilingual ID/EN static site with GSAP/Lenis animation and a 3D WebGL topology (Three.js); libraries vendored locally and bundled with esbuild. Self-hosted: nginx on a Proxmox VE VM + Cloudflare Tunnel.',
         long_i='Situs statis dwibahasa ID/EN, tema gelap saja: GSAP, Lenis, dan Three.js (topologi 3D WebGL) di-vendor lokal di repo dan dibundel dengan esbuild (tools/build-vendor.sh). Di-host sendiri: nginx di VM Proxmox VE, diekspos lewat Cloudflare Tunnel (DNS apex/www di Cloudflare), unit systemd. Tanpa port forward router; PDF CV dan sertifikat disajikan sebagai aset statis. Konten tetap terbaca penuh tanpa JS dan di bawah 980 px (SVG topologi statis).',
         long_e='Bilingual ID/EN static site, dark theme only: GSAP, Lenis, and Three.js (3D WebGL topology) vendored locally in the repo and bundled with esbuild (tools/build-vendor.sh). Self-hosted: nginx on a Proxmox VE VM, exposed through Cloudflare Tunnel (apex/www DNS on Cloudflare), systemd units. No router port forwarding; the CV PDF and certificates are served as static assets. Content stays fully readable without JS and below 980 px (static topology SVG).',
         repo='https://github.com/LIinz27/portfolio', lab_i='repo portfolio', lab_e='portfolio repo',
         stack='HTML / CSS / JS / GSAP / Three.js / esbuild / nginx / Cloudflare Tunnel'),
]


def project_rows(lang, kind):
    s = 'i' if lang == 'id' else 'e'
    out = []
    for p in PROJECTS:
        desc = p[f'long_{s}'] if kind == 'full' else p[f'short_{s}']
        year = f'<span class="tag">{p["year"]}</span>' if p['year'] else ''
        out.append(
            f'<article class="prj"><span class="prj-no">{p["no"]}</span><div>'
            f'<h3>{p[f"title_{s}"]}</h3><p class="prj-role">{p[f"role_{s}"]}</p>'
            f'<p class="desc">{desc}</p>'
            f'<div class="prj-meta">{year}<span class="tag">{p["stack"]}</span>'
            f'<a class="prj-link" href="{p["repo"]}" rel="noopener">{p[f"lab_{s}"]}</a></div>'
            f'</div></article>')
    return ''.join(out)


def projects_block(lang, kind):
    if lang == 'id':
        t = 'Proyek' if kind == 'home' else 'Proyek'
        sub = '6 proyek · tiap tautan ke repositori publik' if kind == 'home' else 'Enam proyek dari CV dan repositori publik LIinz27. Tiap tautan mengarah ke repositori publik; semua angka yang disebut ada di CV.'
        more = '' if kind == 'full' else '<a class="lnk" href="#proyek" data-v="proyek">Halaman Proyek lengkap</a>'
    else:
        t = 'Projects'
        sub = '6 projects · each link goes to the public repository' if kind == 'home' else 'Six projects from the CV and LIinz27’s public repositories. Each link points to the project’s public repository; every number mentioned comes from the CV.'
        more = '' if kind == 'full' else '<a class="lnk" href="#proyek" data-v="proyek">Full Projects page</a>'
    head = '' if kind == 'full' else f'<div class="sec-h"><h2 class="h2">{t}</h2><span class="mono">{sub}</span></div>'
    return f'{head}<div class="prjs">{project_rows(lang, kind)}</div>{more}'


CERTS = [
    dict(t='MTCNA', p_i='MikroTik Certified Network Associate. No. 2602NA6309 (Februari 2026 sampai Februari 2029).',
         p_e='MikroTik Certified Network Associate. No. 2602NA6309 (February 2026 to February 2029).',
         links=[('../../assets/sertifikat/mtcna.pdf', 'Lihat sertifikat (PDF)', 'View certificate (PDF)')]),
    dict(t='EF SET Certificate', p_i='English C1 Advanced, skor 66/100 (2022).', p_e='English C1 Advanced, score 66/100 (2022).',
         links=[('../../assets/sertifikat/ef-set-c1-advanced.pdf', 'Lihat sertifikat (PDF)', 'View certificate (PDF)')]),
    dict(t='Oracle Academy', p_i='Java Foundations (2022) dan Database Programming with SQL (2023).',
         p_e='Java Foundations (2022) and Database Programming with SQL (2023).',
         links=[('../../assets/sertifikat/oracle-java-foundations.pdf', 'Lihat: Java Foundations', 'View: Java Foundations'),
                ('../../assets/sertifikat/oracle-database-sql.pdf', 'Lihat: Database SQL', 'View: Database SQL')]),
    dict(t='Digitalent VSGA', p_i='Junior Web Administrator, Kominfo/BBP3SDM Makassar (2024, 24 jam pelatihan).',
         p_e='Junior Web Administrator, Kominfo/BBP3SDM Makassar (2024, 24 training hours).',
         links=[('../../assets/sertifikat/vsga-junior-web-administrator.pdf', 'Lihat sertifikat (PDF)', 'View certificate (PDF)')]),
    dict(t='Prokerna', p_i='Pelatihan Pemrograman Python Tingkat Dasar (2023, predikat Sangat Baik).',
         p_e='Python Programming Basics training (2023, grade Excellent).',
         links=[('../../assets/sertifikat/prokerna-python-dasar.pdf', 'Lihat sertifikat (PDF)', 'View certificate (PDF)')]),
]


def certs_block(lang):
    s = 'i' if lang == 'id' else 'e'
    cards = []
    for c in CERTS:
        links = ''.join(f'<a class="lnk" href="{href}" rel="noopener">{lab}</a>' for href, li, le in c['links'] for lab in [li if s == 'i' else le])
        cards.append(f'<div class="cert"><h3>{c["t"]}</h3><p>{c[f"p_{s}"]}</p><div class="cert-links">{links}</div></div>')
    return (f'<div class="sec-h"><h2 class="h2">{"Sertifikasi &amp; pendidikan" if s == "i" else "Certifications &amp; education"}</h2>'
            f'<span class="mono">6 PDF</span></div><div class="certs">{"".join(cards)}</div>')


EDU = {
    'id': ('<div><div class="sec-h"><h2 class="h2">pendidikan</h2></div>'
           '<div class="edu-row"><h3>Universitas Muhammadiyah Makassar</h3><p>Sarjana Teknik (S1), Teknik Informatika IPK 3.61, lulus Januari 2026.</p></div>'
           '<div class="edu-row"><h3>SMK Muhammadiyah 2 Bontoala, Makassar</h3><p>2020.</p></div></div>'
           '<div><div class="sec-h"><h2 class="h2">bahasa</h2></div>'
           '<div class="edu-row"><h3>Indonesia</h3><p>penutur asli</p></div>'
           '<div class="edu-row"><h3>Inggris</h3><p>C1 Advanced (EF SET 66/100, sertifikat 2022)</p></div></div>'),
    'en': ('<div><div class="sec-h"><h2 class="h2">education</h2></div>'
           '<div class="edu-row"><h3>Universitas Muhammadiyah Makassar</h3><p>Bachelor of Engineering (S1), Informatics GPA 3.61, graduated January 2026.</p></div>'
           '<div class="edu-row"><h3>SMK Muhammadiyah 2 Bontoala, Makassar</h3><p>2020.</p></div></div>'
           '<div><div class="sec-h"><h2 class="h2">languages</h2></div>'
           '<div class="edu-row"><h3>Indonesian</h3><p>native speaker</p></div>'
           '<div class="edu-row"><h3>English</h3><p>C1 Advanced (EF SET 66/100, certificate 2022)</p></div></div>'),
}


def edu_block(lang):
    return f'<div class="two">{EDU[lang]}</div>'


def contact_block(lang):
    if lang == 'id':
        return (f'<div class="cbox"><div><h2 class="h2">Mari bicara.</h2>'
                f'<a class="mail" href="mailto:{MAIL}">{MAIL}</a></div>'
                f'<div class="cbox-acts">'
                f'<button type="button" class="btn btn-ghost copy" data-copy="{MAIL}" data-msg="Email disalin: {MAIL}">Salin email</button>'
                f'<a class="btn" href="{CV_PDF}">Unduh CV (PDF)</a>'
                f'<a class="lnk" href="https://github.com/LIinz27" rel="noopener">github · LIinz27</a>'
                f'</div></div>')
    return (f'<div class="cbox"><div><h2 class="h2">Let’s talk.</h2>'
            f'<a class="mail" href="mailto:{MAIL}">{MAIL}</a></div>'
            f'<div class="cbox-acts">'
            f'<button type="button" class="btn btn-ghost copy" data-copy="{MAIL}" data-msg="Email copied: {MAIL}">Copy email</button>'
            f'<a class="btn" href="{CV_PDF}">Download CV (PDF)</a>'
            f'<a class="lnk" href="https://github.com/LIinz27" rel="noopener">github · LIinz27</a>'
            f'</div></div>')


CV_SUM = {
    'id': '<div class="sec-h"><h2 class="h2">Ringkasan profil</h2></div><p class="lead" style="max-width:60ch">'
          'Teknisi IT Support &amp; Jaringan bersertifikat MTCNA: 100+ titik CCTV dan 20-40 kasus perbaikan PC di puluhan '
          'klien perusahaan dan retail. Terbiasa instalasi LAN/WLAN, troubleshooting hardware &amp; software Windows, serta '
          'on-call support mandiri. Menjalankan homelab sendiri (Proxmox VE, Linux server, nginx, Cloudflare Tunnel) dan '
          'mengembangkan aplikasi web serta Android. S1 Informatika (IPK 3.61).</p>',
    'en': '<div class="sec-h"><h2 class="h2">Profile summary</h2></div><p class="lead" style="max-width:60ch">'
          'MTCNA-certified IT support &amp; network technician: 100+ CCTV endpoints and 20-40 PC repair cases for dozens of '
          'corporate and retail clients. Experienced in LAN/WLAN installation, Windows hardware &amp; software '
          'troubleshooting, and independent on-call support. Runs a personal homelab (Proxmox VE, Linux servers, nginx, '
          'Cloudflare Tunnel) and builds web and Android applications. Bachelor of Informatics (GPA 3.61).</p>',
}

CV_PROJ = [
    dict(t_i='Kedaiin: POS F&amp;B Offline (PWA)', t_e='Kedaiin: Offline F&amp;B POS (PWA)',
         r_i='Fullstack Developer, Proyek Pribadi', r_e='Fullstack Developer, Personal Project',
         p_i='Mengembangkan POS kafe/rumah makan offline-first (PWA): server lokal Node.js/Fastify + SQLite, React 19 + Vite; peran kasir/pelayan/admin, split bill, struk &amp; KOT ESC/POS, stok/HPP, laporan + CSV.',
         p_e='Built an offline-first cafe/restaurant POS (PWA): local Node.js/Fastify + SQLite server, React 19 + Vite; cashier/waiter/admin roles, split bill, ESC/POS receipts &amp; KOT, stock/COGS, reports + CSV.',
         n_i='Terverifikasi 1.354 test server lulus; rilis terakhir 1.3.2.', n_e='Verified 1,354 server tests passing; latest release 1.3.2.',
         url='https://github.com/LIinz27/Kedaiin-release', lab='github/LIinz27/Kedaiin-release'),
    dict(t_i='Sceatt: Aplikasi Keuangan Android', t_e='Sceatt: Android Finance App',
         r_i='Android Developer, Proyek Pribadi', r_e='Android Developer, Personal Project',
         p_i='Membangun aplikasi keuangan pribadi offline-first (SQLite): dompet multi-akun, kepemilikan emas, simpanan berbunga, anggaran, dan usulan transaksi dari notifikasi mutasi bank/e-wallet.',
         p_e='Built an offline-first personal finance app (SQLite): multi-account wallets, gold holdings, interest-bearing savings, budgets, and transaction suggestions from bank/e-wallet mutation notifications.',
         n_i='Core Rust (JNI) + UI WebView (HTML/CSS/JS) + shell Java; 111 test Rust, 1.048 test UI lulus; APK 2,5 MB.',
         n_e='Rust core (JNI) + WebView UI (HTML/CSS/JS) + Java shell; 111 Rust tests, 1,048 UI tests passing; 2.5 MB APK.',
         url='https://github.com/LIinz27/sceatt', lab='github/LIinz27/sceatt'),
    dict(t_i='Code-Turnitin: Detektor Kemiripan Kode', t_e='Code-Turnitin: Code Similarity Detector',
         r_i='Fullstack Developer, Skripsi', r_e='Fullstack Developer, Thesis',
         p_i='Membangun sistem deteksi kemiripan source code (Winnowing + Jaccard Similarity): backend Python dengan rolling hash Rabin-Karp, antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js).',
         p_e='Built a source-code similarity detection system (Winnowing + Jaccard similarity): Python backend with Rabin-Karp rolling hash, two-column comparison interface (Tailwind CSS, Alpine.js).',
         n_i='Menguji pada 97 repositori (Java, JavaScript, Python), di bawah 10 ms per komparasi.',
         n_e='Tested on 97 repositories (Java, JavaScript, Python), under 10 ms per comparison.',
         url='https://github.com/LIinz27/Code-Turnitin', lab='github/LIinz27/Code-Turnitin'),
    dict(t_i='Situs Portofolio &amp; Hosting Homelab (dasril.my.id)', t_e='Portfolio Site &amp; Homelab Hosting (dasril.my.id)',
         r_i='Developer &amp; Infrastruktur', r_e='Developer &amp; Infrastructure',
         p_i='Membangun situs statis dwibahasa ID/EN bertema gelap dengan animasi GSAP/Lenis dan topologi 3D WebGL Three.js (library di-vendor lokal, build esbuild), serta hosting sendiri: VM Linux (Ubuntu) + nginx + Cloudflare Tunnel, DNS apex/www di Cloudflare, unit systemd.',
         p_e='Built a dark-only bilingual ID/EN static site with GSAP/Lenis animation and a 3D WebGL topology (Three.js), libraries vendored locally with an esbuild build step, and self-hosted it: Linux VM (Ubuntu) + nginx + Cloudflare Tunnel, apex/www DNS on Cloudflare, systemd units.',
         n_i='', n_e='', url='https://github.com/LIinz27/portfolio', lab='github/LIinz27/portfolio'),
]


def cv_proj_block(lang):
    s = 'i' if lang == 'id' else 'e'
    cards = []
    for p in CV_PROJ:
        num = f'<p class="num">{p[f"n_{s}"]}</p>' if p[f'n_{s}'] else ''
        cards.append(f'<article class="cvcard"><h3>{p[f"t_{s}"]}</h3><p class="role">{p[f"r_{s}"]}</p>'
                     f'<p>{p[f"p_{s}"]}</p>{num}<p class="num"><a href="{p["url"]}" rel="noopener">{p["lab"]}</a></p></article>')
    return (f'<div class="sec-h"><h2 class="h2">Proyek</h2></div><div class="certs">{"".join(cards)}</div>')


def idx_section(items, title_i, title_e, sub_i, sub_e, aria):
    rows = []
    for it in items:
        rows.append(
            f'<button type="button" class="idx-item" data-dev="{it["key"]}" aria-pressed="false">'
            f'<span class="mono">{it["k"]}</span>'
            f'<b data-l="id">{esc(it["t"])}</b><b data-l="en">{esc(it["t_en"])}</b>'
            f'<i><span data-l="id">{esc(it["m"])}</span><span data-l="en">{esc(it["m_en"])}</span></i></button>')
    return (f'<section class="sec" data-sec="objek">'
            f'<div class="sec-h"><h2 class="h2"><span data-l="id">{title_i}</span><span data-l="en">{title_e}</span></h2>'
            f'<span class="mono"><span data-l="id">{sub_i}</span><span data-l="en">{sub_e}</span></span></div>'
            f'<div class="idx" role="group" aria-label="{aria}">{"".join(rows)}</div></section>')


# ------------------------------------------------------------------ konfigurasi kandidat

CANDS = [
    dict(
        n=1, cls='c1', scene='scene1', slug='RAK', dark=False,
        title='Muhammad Dasril Asdar · r3-1 RAK · kandidat 3D-first (mockup lokal)',
        desc='Kandidat r3-1 RAK: rak server 12U prosedural Three.js r169 (gading hangat, studio). Orbit drag, raycast hover/klik, scroll menurunkan kamera. Fallback SVG statis untuk reduced-motion dan layar kecil.',
        kicker_i='<i></i>RAK 12U · MAKASSAR · MTCNA 2602NA6309',
        kicker_e='<i></i>12U RACK · MAKASSAR · MTCNA 2602NA6309',
        info_k='3D · RAK 12U',
        info_t_i='Rak server yang bisa diputar.', info_t_e='A server rack you can turn.',
        info_b_i='Seret memutar · arahkan kursor ke unit lalu klik untuk membaca perannya · gulir menurunkan kamera.',
        info_b_e='Drag to orbit · hover a unit and click to read its role · scroll lowers the camera.',
        info_m='6 unit · 12U · Three.js r169',
        hint_i='Seret memutar · kursor untuk hover · klik memilih unit · gulir menurunkan kamera',
        hint_e='Drag to orbit · hover to inspect · click to select · scroll lowers the camera',
        fb_label='Gambar statis rak server 12U: PDU, NVR, Proxmox VE, switch, patch panel, router / Static drawing of a 12U server rack',
        idx_title_i='Perangkat di rak', idx_title_e='Devices in the rack',
        idx_sub_i='6 unit · klik untuk menyorot di 3D', idx_sub_e='6 units · click to highlight in 3D',
        idx_aria='Daftar perangkat di rak / Rack devices',
        art='art1',
    ),
    dict(
        n=2, cls='c2', scene='scene2', slug='TITIK', dark=True,
        title='Muhammad Dasril Asdar · r3-2 TITIK · kandidat 3D-first (mockup lokal)',
        desc='Kandidat r3-2 TITIK: topologi ruang gelap Three.js r169 dengan paket berjalan, label node yang diproyeksikan, orbit drag, raycast hover/klik, scroll mengikuti alur paket. Fallback SVG statis.',
        kicker_i='<i></i>TITIK · NOC DASRIL.MY.ID · MTCNA 2602NA6309',
        kicker_e='<i></i>NODES · DASRIL.MY.ID NOC · MTCNA 2602NA6309',
        info_k='3D · TOPOLOGI',
        info_t_i='Satu permintaan melintasi topologi.', info_t_e='One request crossing the topology.',
        info_b_i='Klik node atau labelnya untuk mengikuti jalur paket · seret memutar · gulir mengikuti alur paket.',
        info_b_e='Click a node or its label to follow the packet path · drag to orbit · scroll follows the packet.',
        info_m='7 titik · paket berjalan · Three.js r169',
        hint_i='Seret memutar · klik node atau label · gulir mengikuti alur paket',
        hint_e='Drag to orbit · click a node or label · scroll follows the packet route',
        fb_label='Gambar statis topologi: pengunjung, edge Cloudflare, VM101 nginx, VM102 monitoring, VM100 AI, host Proxmox, lapangan Prima Karya / Static topology drawing',
        idx_title_i='Titik di topologi', idx_title_e='Nodes in the topology',
        idx_sub_i='7 titik · klik untuk menyorot', idx_sub_e='7 nodes · click to highlight',
        idx_aria='Daftar titik topologi / Topology nodes',
        art='art2',
    ),
    dict(
        n=3, cls='c3', scene='scene3', slug='CETAK BIRU', dark=False,
        title='Muhammad Dasril Asdar · r3-3 CETAK BIRU · kandidat 3D-first (mockup lokal)',
        desc='Kandidat r3-3 CETAK BIRU: tumpukan homelab explodable aksonometrik Three.js r169 (kertas gambar); scroll merakit tumpukan, klik mengisolasi lapisan. Fallback SVG statis untuk reduced-motion dan layar kecil.',
        kicker_i='<i></i>CETAK BIRU · HOMELAB · MTCNA 2602NA6309',
        kicker_e='<i></i>BLUEPRINT · HOMELAB · MTCNA 2602NA6309',
        info_k='3D · TUMPUKAN',
        info_t_i='Tumpukan homelab, lapisan demi lapisan.', info_t_e='The homelab stack, layer by layer.',
        info_b_i='Gulir untuk merapatkan tumpukan; klik lapisan untuk mengisolasi dan membaca isinya.',
        info_b_e='Scroll to collapse the stack; click a layer to isolate it and read what is inside.',
        info_m='4 lapisan · exploded view · Three.js r169',
        hint_i='Seret memutar · klik lapisan untuk mengisolasi · gulir merapatkan tumpukan',
        hint_e='Drag to orbit · click a layer to isolate · scroll collapses the stack',
        fb_label='Gambar statis tumpukan homelab: L0 host Proxmox, L1 tiga VM, L2 layanan, L3 edge Cloudflare / Static exploded drawing of the homelab stack',
        idx_title_i='Lapisan tumpukan', idx_title_e='Stack layers',
        idx_sub_i='4 lapisan · klik untuk mengisolasi', idx_sub_e='4 layers · click to isolate',
        idx_aria='Daftar lapisan tumpukan / Stack layers',
        art='art3',
    ),
]

ROLE = {
    'id': 'Teknisi jaringan &amp; infrastruktur yang juga menulis kode.',
    'en': 'Network &amp; infrastructure technician who also writes code.',
}

HERO_ACTS = {
    'id': (f'<div class="acts"><a class="btn" href="{CV_PDF}">Unduh CV (PDF)</a>'
           f'<a class="btn btn-ghost" href="#proyek" data-v="proyek">Lihat proyek</a>'
           f'<a class="lnk" href="#cv" data-v="cv">Baca CV lengkap</a></div>'),
    'en': (f'<div class="acts"><a class="btn" href="{CV_PDF}">Download CV (PDF)</a>'
           f'<a class="btn btn-ghost" href="#proyek" data-v="proyek">View projects</a>'
           f'<a class="lnk" href="#cv" data-v="cv">Read full CV</a></div>'),
}


def head(c, lang_title):
    scheme = 'dark' if c['dark'] else 'light'
    return f'''<!doctype html>
<html lang="id" data-view="home" data-lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{lang_title}</title>
<meta name="description" content="{c['desc']}">
<meta name="robots" content="noindex">
<meta name="color-scheme" content="{scheme}">
<link rel="icon" href="../../assets/favicon.svg">
<script>document.documentElement.classList.add('js')</script>
<script type="importmap">{{"imports":{{"three":"{CDN}/build/three.module.min.js","three/addons/":"{CDN}/examples/jsm/"}}}}</script>
<style>
{CSS}
</style>
</head>'''


def topbar(home_href, projek_href, cv_href):
    return f'''<header class="top">
  <div class="top-in">
    <a class="brand" href="{home_href}" data-v="home"><b>MDA</b><span>Dasril Asdar</span></a>
    <nav class="nav" aria-label="Navigasi utama / Main navigation">
      <a class="nav-a" href="{home_href}" data-v="home"><span data-l="id">Beranda</span><span data-l="en">Home</span></a>
      <a class="nav-a" href="{projek_href}" data-v="proyek"><span data-l="id">Proyek</span><span data-l="en">Projects</span></a>
      <a class="nav-a" href="{cv_href}" data-v="cv"><span data-l="id">CV</span><span data-l="en">CV</span></a>
    </nav>
    <div class="lang" role="group" aria-label="Bahasa / Language">
      <button type="button" data-lang="id" aria-pressed="true" lang="id">ID</button>
      <button type="button" data-lang="en" aria-pressed="false" lang="en">EN</button>
    </div>
  </div>
</header>'''


def stage(c, items):
    return f'''<div class="stage-col">
  <div class="stage">
    <canvas id="gl" aria-hidden="true"></canvas>
    <div class="fallback" role="img" aria-label="{c['fb_label']}">
      {art(c['art'])}
    </div>
    <div id="labels" aria-hidden="true"></div>
    <div class="stage-info" id="info">
      <div data-l="id"><p class="mono info-k">{c['info_k']}</p><h3 class="info-t">{c['info_t_i']}</h3><p class="info-b">{c['info_b_i']}</p><p class="mono info-m">{c['info_m']}</p></div>
      <div data-l="en"><p class="mono info-k">{c['info_k']}</p><h3 class="info-t">{c['info_t_e']}</h3><p class="info-b">{c['info_b_e']}</p><p class="mono info-m">{c['info_m']}</p></div>
    </div>
    <p class="stage-hint"><span data-l="id">{c['hint_i']}</span><span data-l="en">{c['hint_e']}</span></p>
    <div class="stage-flag" hidden><span class="flag-msg" role="status"></span><button type="button">Coba 3D</button></div>
  </div>
</div>'''


def home_page(c, items):
    def sec(name, inner):
        return f'<section class="sec" data-sec="{name}">{inner}</section>'

    head_html = bi(
        f'<p class="kicker">{c["kicker_i"]}</p>'
        f'<h1 class="hero-h1">Muhammad<br>Dasril Asdar</h1>'
        f'<p class="role">{ROLE["id"]}</p>{HERO_ACTS["id"]}',
        f'<p class="kicker">{c["kicker_e"]}</p>'
        f'<h1 class="hero-h1">Muhammad<br>Dasril Asdar</h1>'
        f'<p class="role">{ROLE["en"]}</p>{HERO_ACTS["en"]}',
    )
    rest = ''.join([
        sec('ringkas', bi(STATS['id'], STATS['en'])),
        sec('tentang', bi(ABOUT['id'], ABOUT['en'])),
        idx_section(items, c['idx_title_i'], c['idx_title_e'], c['idx_sub_i'], c['idx_sub_e'], c['idx_aria']),
        sec('keahlian', bi(skills_block('id'), skills_block('en'))),
        sec('pengalaman', bi(jobs_block('id'), jobs_block('en'))),
        sec('proyek', bi(projects_block('id', 'home'), projects_block('en', 'home'))),
        sec('sertifikasi', bi(certs_block('id'), certs_block('en'))),
        sec('pendidikan', bi(edu_block('id'), edu_block('en'))),
        sec('kontak', bi(contact_block('id'), contact_block('en'))),
    ])
    return f'''<main id="main">
<div class="page" data-v="home">
<div class="home-grid">
  <div class="copy">
    <div class="hero-head">{head_html}</div>
    <div class="hero-rest">{rest}</div>
  </div>
  {stage(c, items)}
</div>
</div>'''


def proyek_pages():
    out = []
    for lang in ('id', 'en'):
        if lang == 'id':
            inner = (f'<div class="page-head page-in"><h1 class="h1-page">Proyek</h1>'
                     f'<p class="page-lead">Enam proyek dari CV dan repositori publik LIinz27. Tiap tautan mengarah ke repositori publik; semua angka yang disebut ada di CV.</p></div>'
                     f'<div class="page-in page-body">{projects_block("id", "full")}</div>')
        else:
            inner = (f'<div class="page-head page-in"><h1 class="h1-page">Projects</h1>'
                     f'<p class="page-lead">Six projects from the CV and LIinz27’s public repositories. Each link points to the project’s public repository; every number mentioned comes from the CV.</p></div>'
                     f'<div class="page-in page-body">{projects_block("en", "full")}</div>')
        out.append(f'<div class="page" data-v="proyek" data-l="{lang}">{inner}</div>')
    return ''.join(out)


def cv_pages():
    out = []
    for lang in ('id', 'en'):
        if lang == 'id':
            head_cv = (f'<div class="wrap"><div class="cv-head"><div>'
                       f'<h1 class="h1" style="font-size:clamp(2.5rem,6vw,4.6rem)">Muhammad<br>Dasril Asdar</h1>'
                       f'<p class="cv-role">Teknisi IT Support &amp; Jaringan · Web Developer</p></div>'
                       f'<a class="btn" href="{CV_PDF}">Unduh CV (PDF)</a></div></div>')
        else:
            head_cv = (f'<div class="wrap"><div class="cv-head"><div>'
                       f'<h1 class="h1" style="font-size:clamp(2.5rem,6vw,4.6rem)">Muhammad<br>Dasril Asdar</h1>'
                       f'<p class="cv-role">IT Support &amp; Network Technician · Web Developer</p></div>'
                       f'<a class="btn" href="{CV_PDF}">Download CV (PDF)</a></div></div>')
        blocks = [
            head_cv,
            f'<section class="sec wrap" data-sec="cv-sum">{CV_SUM[lang]}</section>',
            f'<section class="sec wrap" data-sec="cv-skill">{skills_block(lang)}</section>',
            f'<section class="sec wrap" data-sec="cv-exp">{jobs_block(lang)}</section>',
            f'<section class="sec wrap" data-sec="cv-proj">{cv_proj_block(lang)}</section>',
            f'<section class="sec wrap" data-sec="cv-cert">{certs_block(lang)}</section>',
            f'<section class="sec wrap" data-sec="cv-edu">{edu_block(lang)}</section>',
            f'<section class="sec wrap" data-sec="cv-kontak">{contact_block(lang)}</section>',
        ]
        out.append(f'<div class="page" data-v="cv" data-l="{lang}">{"".join(blocks)}</div>')
    return ''.join(out)


def footer(c):
    return f'''</main>
<footer class="foot">
  <span>© 2026 Muhammad Dasril Asdar · Makassar, Indonesia</span>
  <span><span data-l="id">Mockup r3-{c["n"]} {c["slug"]} · lokal, belum live</span><span data-l="en">Mockup r3-{c["n"]} {c["slug"]} · local, not live</span></span>
  <span><a href="mailto:{MAIL}">{MAIL}</a> · <a href="https://github.com/LIinz27" rel="noopener">github · LIinz27</a></span>
</footer>'''


def build_candidate(c):
    items = parse_dev(c['scene'])
    js = js_bundle(c['scene'])
    html_doc = (
        head(c, c['title']) + '\n'
        + f'<body class="{c["cls"]}" data-gl="boot">\n'
        + f'<a class="skip" href="#main">Lewati ke konten / Skip to content</a>\n'
        + topbar('#home', '#proyek', '#cv') + '\n'
        + home_page(c, items)
        + proyek_pages()
        + cv_pages()
        + footer(c) + '\n'
        + '<div class="toast" role="status" aria-live="polite"></div>\n'
        + '<script type="module">\n' + js + '\n</script>\n'
        + '</body>\n</html>\n'
    )
    path = OUT / f'r3-{c["n"]}.html'
    path.write_text(html_doc, encoding='utf-8')
    return path


PICKS = ''.join(f'<button type="button" data-code="{code}" aria-pressed="{str(code == "404").lower()}">{code}</button>'
                for code in ('403', '404', '410', '500', '502', '503'))


def err_copy_block(lang, c):
    d = ERRDATA[lang]['codes']
    d404 = [x for x in d if x['code'] == '404'][0]
    if lang == 'id':
        btn = 'Kembali ke beranda'
        extra = (f'<a class="lnk" href="r3-{c["n"]}.html#cv">CV</a>'
                 f'<a class="lnk" href="r3-{c["n"]}.html#proyek">Proyek</a>')
        note = 'Satu templat untuk 403, 404, 410, 500, 502, 503: yang berganti hanya kode, satu baris pesan, dan sorotan pada gambar.'
        aria = 'Kode status (mockup)'
    else:
        btn = 'Back to home'
        extra = (f'<a class="lnk" href="r3-{c["n"]}.html#cv">CV</a>'
                 f'<a class="lnk" href="r3-{c["n"]}.html#proyek">Projects</a>')
        note = 'One template for 403, 404, 410, 500, 502, 503: only the code, one message line, and the highlight in the drawing change.'
        aria = 'Status code (mockup)'
    return f'''<div class="err-copy" data-l="{lang}">
      <p class="err-kicker mono"><span data-f="code">{d404["code"]}</span> · <span data-f="en">{d404["en"]}</span></p>
      <p class="err-code" data-f="codebig">{d404["code"]}</p>
      <h1 class="err-title" data-f="title">{d404["title"]}</h1>
      <p class="err-desc" data-f="p">{d404["p"]}</p>
      <p class="mono err-end" data-f="end">{d404["end"]}</p>
      <div class="err-pick" role="group" aria-label="{aria}">{PICKS}</div>
      <div class="err-acts"><a class="btn" href="r3-{c["n"]}.html#home">{btn}</a>{extra}</div>
      <p class="err-note">{note}</p>
    </div>'''


def build_error(c):
    js = ('''
(function(){
  var DATA = __DATA__;
  var code = '404';
  var root = document.documentElement;
  var svg = document.querySelector('.err-art svg');
  function find(lang, cd){ var a = DATA[lang].codes; for (var i = 0; i < a.length; i++) { if (a[i].code === cd) return a[i]; } return a[0]; }
  function apply(){
    document.querySelectorAll('.err-copy').forEach(function(block){
      var lang = block.dataset.l === 'en' ? 'en' : 'id';
      var d = find(lang, code);
      block.querySelectorAll('[data-f]').forEach(function(el){
        var f = el.dataset.f;
        el.textContent = (f === 'code' || f === 'codebig') ? d.code : d[f];
      });
      block.querySelectorAll('.err-pick button').forEach(function(b){ b.setAttribute('aria-pressed', String(b.dataset.code === code)); });
    });
    if (svg) {
      svg.querySelectorAll('[data-err]').forEach(function(g){
        g.classList.toggle('is-err', (' ' + g.dataset.err + ' ').indexOf(' ' + code + ' ') >= 0);
      });
    }
    var cur = root.dataset.lang === 'en' ? 'en' : 'id';
    document.title = code + ' · ' + find(cur, code).en + ' · Muhammad Dasril Asdar · r3-__N__';
    document.querySelectorAll('.lang button').forEach(function(b){ b.setAttribute('aria-pressed', String(b.dataset.lang === cur)); });
  }
  document.addEventListener('click', function(e){
    var b = e.target.closest('.err-pick button');
    if (b) { code = b.dataset.code; apply(); return; }
    var lb = e.target.closest('.lang button');
    if (lb) { root.dataset.lang = lb.dataset.lang === 'en' ? 'en' : 'id'; document.querySelectorAll('.lang button').forEach(function(x){ x.setAttribute('aria-pressed', String(x.dataset.lang === root.dataset.lang)); }); apply(); }
  });
  apply();
})();''')
    js = js.replace('__DATA__', json.dumps(ERRDATA, ensure_ascii=False)).replace('__N__', str(c['n']))
    assert '</script' not in js.lower()
    title = f'404 · Not Found · Muhammad Dasril Asdar · r3-{c["n"]} {c["slug"]} error (mockup lokal)'
    desc = f'Halaman error kandidat r3-{c["n"]} {c["slug"]}: satu templat untuk 403, 404, 410, 500, 502, 503 dengan ilustrasi SVG statis yang menyorot bagian objek sesuai kode.'
    scheme = 'dark' if c['dark'] else 'light'
    doc = f'''<!doctype html>
<html lang="id" data-lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta name="color-scheme" content="{scheme}">
<link rel="icon" href="../../assets/favicon.svg">
<style>
{CSS}
</style>
</head>
<body class="{c['cls']}" data-gl="boot">
<a class="skip" href="#main">Lewati ke konten / Skip to content</a>
{topbar(f'r3-{c["n"]}.html#home', f'r3-{c["n"]}.html#proyek', f'r3-{c["n"]}.html#cv')}
<main id="main">
  <section class="err">
    <div>
      {err_copy_block('id', c)}
      {err_copy_block('en', c)}
    </div>
    <div class="err-art" role="img" aria-label="{c['fb_label']}">
      {art(c['art'])}
    </div>
  </section>
</main>
<footer class="err-foot">
  <span>© 2026 Muhammad Dasril Asdar · Makassar, Indonesia</span>
  <span><span data-l="id">Mockup r3-{c["n"]} {c["slug"]} · halaman error · lokal, belum live</span><span data-l="en">Mockup r3-{c["n"]} {c["slug"]} · error page · local, not live</span></span>
  <span><a href="r3-{c["n"]}.html#home"><span data-l="id">Kembali ke kandidat</span><span data-l="en">Back to candidate</span></a></span>
</footer>
<script>
{js}
</script>
</body>
</html>
'''
    path = OUT / f'r3-{c["n"]}-error.html'
    path.write_text(doc, encoding='utf-8')
    return path


for c in CANDS:
    p1 = build_candidate(c)
    p2 = build_error(c)
    print(f'{p1.name}: {p1.stat().st_size} B   {p2.name}: {p2.stat().st_size} B')
