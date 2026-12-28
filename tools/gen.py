#!/usr/bin/env python3
"""Generator halaman statis dasril.my.id — KONSTELASI HOP.

Menulis 6 halaman situs (ID+EN) dan 6 halaman error (403 404 410 500 502 503)
sebagai HTML pra-render penuh: konten tetap terbaca tanpa JS.

Jalankan dari root repo:  python3 tools/gen.py
"""
import hashlib
import html
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent


def asset(rel):
    """URL aset + hash isi (?h=xxxxxxxx) supaya cache edge (7 hari) tidak menyajikan versi lama."""
    p = ROOT / rel
    h = hashlib.sha1(p.read_bytes()).hexdigest()[:8] if p.exists() else "00000000"
    return "/%s?h=%s" % (rel, h)

CVPDF = "/assets/cv/cv-dasril-2026-12.pdf"
ORIGIN = "https://dasril.my.id"
GITHUB = "https://github.com/LIinz27"

# Konten ID/EN — sumber: halaman situs yang berjalan (index, proyek, cv).
CONTENT = {
 "id": {
  "docTitle": "Muhammad Dasril Asdar, Teknisi Jaringan & Infrastruktur",
  "brand": {
   "initials": "MDA",
   "name": "Dasril Asdar",
   "full": "Muhammad Dasril Asdar"
  },
  "skip": "Lewati ke konten",
  "nav": [
   "Keahlian",
   "Pengalaman",
   "CV",
   "Proyek",
   "Sertifikasi",
   "Kontak"
  ],
  "hero": {
   "role": "Teknisi jaringan & infrastruktur yang juga menulis kode.",
   "meta": [
    "Makassar, Indonesia",
    "MTCNA 2602NA6309"
   ],
   "cta": {
    "cv": "Unduh CV (PDF)",
    "cvFull": "Baca CV lengkap",
    "projects": "Lihat proyek",
    "contact": "Hubungi saya"
   },
   "hint": "gerakkan kursor · gulir untuk mendekat",
   "hint2": "tarik plug · atau klik jack",
   "hint3": "gulir · paket berjalan bersamamu",
   "plateCap": [
    "homelab & client topology",
    "self-drawing lines"
   ]
  },
  "nodes": [
   {
    "id": "internet",
    "label": "internet",
    "sub": ""
   },
   {
    "id": "router",
    "label": "router",
    "sub": "mikrotik mtcna"
   },
   {
    "id": "switch",
    "label": "switch",
    "sub": ""
   },
   {
    "id": "cctv",
    "label": "cctv",
    "sub": "100+ titik"
   },
   {
    "id": "pc",
    "label": "pc / workstation",
    "sub": "20-40 kasus"
   },
   {
    "id": "server",
    "label": "server homelab",
    "sub": "VM101, VM103"
   }
  ],
  "hopFacts": [
   [
    "internet",
    "MTCNA 2602NA6309 · aktif 2026-2029"
   ],
   [
    "router",
    "Router MikroTik · 100+ titik CCTV dikonfigurasi"
   ],
   [
    "switch",
    "LAN/WLAN & penarikan kabel · puluhan klien"
   ],
   [
    "cctv",
    "100+ titik CCTV/NVR untuk klien perusahaan & retail"
   ],
   [
    "pc",
    "20-40 kasus perbaikan PC di lokasi klien"
   ],
   [
    "server",
    "Homelab: Proxmox VE, Linux, nginx, Cloudflare Tunnel"
   ]
  ],
  "about": {
   "h2": "Topologi yang saya pasang dan rawat.",
   "lead": "Teknisi IT Support & Jaringan bersertifikat MTCNA: 100+ titik CCTV dan 20-40 kasus perbaikan PC di puluhan klien perusahaan dan retail. Terbiasa instalasi LAN/WLAN, troubleshooting hardware & software Windows, serta on-call support mandiri. Menjalankan homelab sendiri (Proxmox VE, Linux server, nginx, Cloudflare Tunnel) dan mengembangkan aplikasi web serta Android. S1 Informatika (IPK 3.61).",
   "plateLeft": "data dari CV",
   "plateRight": "tanpa foto"
  },
  "facts": [
   {
    "k": "lokasi",
    "v": "Makassar, Indonesia"
   },
   {
    "k": "sertifikasi",
    "v": "MTCNA 2602NA6309"
   },
   {
    "k": "pendidikan",
    "v": "Universitas Muhammadiyah Makassar / Sarjana Teknik (S1), Teknik Informatika"
   },
   {
    "k": "bahasa",
    "v": "Indonesia"
   },
   {
    "k": "fokus",
    "v": "CCTV, LAN/WLAN, server"
   },
   {
    "k": "kode",
    "v": "Web, Laravel, Rust"
   }
  ],
  "stats": [
   {
    "n": "100+",
    "l": "kamera CCTV"
   },
   {
    "n": "20-40",
    "l": "kasus perbaikan PC"
   },
   {
    "n": "MTCNA",
    "l": "sertifikasi aktif"
   },
   {
    "n": "3.61",
    "l": "IPK S1 Informatika"
   }
  ],
  "skillsH": "Keahlian",
  "skills": [
   {
    "no": "01",
    "name": "IT Support & Infrastruktur",
    "items": [
     {
      "t": "CCTV/NVR (100+ titik)",
      "k": "01.01"
     },
     {
      "t": "Jaringan LAN/WLAN & penarikan kabel",
      "k": "01.02"
     },
     {
      "t": "Router MikroTik",
      "k": "01.03"
     },
     {
      "t": "Troubleshooting hardware & perakitan PC",
      "k": "01.04"
     },
     {
      "t": "Instalasi Windows",
      "k": "01.05"
     },
     {
      "t": "On-call support",
      "k": "01.06"
     }
    ]
   },
   {
    "no": "02",
    "name": "Server & Jaringan",
    "items": [
     {
      "t": "Proxmox VE (VM)",
      "k": "02.01"
     },
     {
      "t": "Linux server (Ubuntu/Debian)",
      "k": "02.02"
     },
     {
      "t": "Homelab (self-hosting)",
      "k": "02.03"
     },
     {
      "t": "AI (LLM & agent workflow)",
      "k": "02.04"
     }
    ]
   },
   {
    "no": "03",
    "name": "Pemrograman & Web",
    "items": [
     {
      "t": "JavaScript",
      "k": "03.01"
     },
     {
      "t": "Python",
      "k": "03.02"
     },
     {
      "t": "PHP (Laravel)",
      "k": "03.03"
     },
     {
      "t": "Rust",
      "k": "03.04"
     },
     {
      "t": "HTML5 & CSS3 (Tailwind CSS)",
      "k": "03.05"
     },
     {
      "t": "Alpine.js",
      "k": "03.06"
     }
    ]
   },
   {
    "no": "04",
    "name": "Database & Tools",
    "items": [
     {
      "t": "MySQL",
      "k": "04.01"
     },
     {
      "t": "SQLite",
      "k": "04.02"
     },
     {
      "t": "Git/GitHub",
      "k": "04.03"
     }
    ]
   }
  ],
  "expH": "Pengalaman kerja",
  "jobs": [
   {
    "co": "Prima Karya",
    "period": "sejak Desember 2025",
    "place": "Makassar",
    "role": "Teknisi IT Support & Jaringan",
    "bullets": [
     "Memasang dan mengonfigurasi lebih dari 100 titik CCTV (kamera, NVR, jalur jaringan) untuk puluhan klien perusahaan dan retail.",
     "Menyelesaikan 20-40 kasus perbaikan PC di lokasi klien (hardware, software, konektivitas).",
     "Membangun jaringan LAN/WLAN klien, instalasi Windows, dan pembaruan aplikasi pendukung."
    ]
   },
   {
    "co": "PT Sinar Galesong Pratama",
    "period": "Oktober 2024 sampai Desember 2024",
    "place": "Makassar",
    "role": "Web Developer & IT Support Intern",
    "bullets": [
     "Mengembangkan website portofolio berbasis PHP Laravel untuk operasional tim sales.",
     "Menangani IT support harian karyawan (hardware & software) serta mengelola kode dengan Git/GitHub."
    ]
   }
  ],
  "projH": "Proyek",
  "projects": [
   {
    "n": "01",
    "year": "2026",
    "title": "Kedaiin POS",
    "role": "Pembuat produk POS",
    "short": "Aplikasi kasir (point of sale); repositori publik Kedaiin-release memuat feed pembaruan rilis, kode aplikasi bersifat privat.",
    "long": [
     "Aplikasi kasir (point of sale) untuk resto: aplikasi tablet pelayan dan PC kasir/pelayan, plus server di PC resto.",
     "Pembaruan lewat feed publik update.json (versi, sha256, URL paket); resto tetap jalan penuh tanpa internet.",
     "Kode aplikasi tidak dipublikasikan; repo Kedaiin-release hanya memuat feed dan paket rilis."
    ],
    "label": "feed rilis Kedaiin-release",
    "href": "https://github.com/LIinz27/Kedaiin-release",
    "stack": "POS / Kedaiin-release"
   },
   {
    "n": "02",
    "year": "2026",
    "title": "PC Monitor",
    "role": "Pemantau PC & server",
    "short": "Alat pemantauan kondisi PC dan server, ditulis dalam TypeScript.",
    "long": [
     "Ditulis dalam TypeScript dengan Next.js."
    ],
    "label": "repo pc-monitor",
    "href": "https://github.com/LIinz27/pc-monitor",
    "stack": "TypeScript"
   },
   {
    "n": "03",
    "year": "2026",
    "title": "Sceatt",
    "role": "Aplikasi keuangan pribadi, Android",
    "short": "Aplikasi Android pencatatan keuangan pribadi: inti Rust dengan antarmuka WebView.",
    "long": [
     "Aplikasi Android pencatatan keuangan pribadi: dompet harian, kepemilikan emas UBS, dan simpanan berbunga.",
     "Offline-first: data tinggal di SQLite HP; koneksi keluar hanya untuk mengambil harga emas.",
     "Inti Rust (JNI) dengan antarmuka WebView; dibangun tanpa Gradle."
    ],
    "label": "repo sceatt",
    "href": "https://github.com/LIinz27/sceatt",
    "stack": "Rust / WebView"
   },
   {
    "n": "04",
    "year": "",
    "title": "Race Engineer",
    "role": "Tool Python",
    "short": "Dashboard telemetri F1 real-time untuk balapan.",
    "long": [
     "Dashboard telemetri F1 real-time: data balapan langsung dengan tata letak yang terbaca sekilas.",
     "Arsitektur client/server terpisah: tampilan dan pengumpul data bisa berjalan di mesin berbeda.",
     "Mendukung F1 2023, 2024, dan 2025; berdasarkan proyek Pits n’ Giggles (kredit di README)."
    ],
    "label": "repo race-engineer",
    "href": "https://github.com/LIinz27/race-engineer",
    "stack": "Python"
   },
   {
    "n": "05",
    "year": "2025-2026",
    "title": "Code-Turnitin",
    "role": "Fullstack Developer, skripsi",
    "short": "Sistem deteksi kemiripan source code (Winnowing + Jaccard Similarity): backend Python/Flask dengan rolling hash Rabin-Karp, antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js).",
    "long": [
     "Sistem deteksi kemiripan source code dengan algoritma Winnowing dan Jaccard Similarity.",
     "Backend Python/Flask dengan rolling hash Rabin-Karp; antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js).",
     "Diuji pada 97 repositori (Java, JavaScript, Python), di bawah 10 ms per komparasi."
    ],
    "label": "repo Code-Turnitin",
    "href": "https://github.com/LIinz27/Code-Turnitin",
    "stack": "Python / Flask / Tailwind CSS / Alpine.js"
   },
   {
    "n": "06",
    "year": "2026",
    "title": "Situs Portofolio (dasril.my.id)",
    "role": "Developer & Infrastruktur",
    "short": "Situs statis dwibahasa ID/EN bertema gelap dengan animasi GSAP/Lenis dan topologi 3D WebGL (Three.js); library di-vendor lokal, dibundel esbuild. Di-host sendiri: nginx di VM Proxmox VE + Cloudflare Tunnel.",
    "long": [
     "Situs statis dwibahasa ID/EN, tema gelap saja: GSAP, Lenis, dan Three.js (topologi 3D WebGL) di-vendor lokal di repo dan dibundel dengan esbuild (tools/build-vendor.sh).",
     "Di-host sendiri: nginx di VM Proxmox VE, diekspos lewat Cloudflare Tunnel (DNS apex/www di Cloudflare), unit systemd.",
     "Tanpa port forward router; PDF CV dan sertifikat disajikan sebagai aset statis. Konten tetap terbaca penuh tanpa JS dan di bawah 980 px (SVG topologi statis)."
    ],
    "label": "repo portfolio",
    "href": "https://github.com/LIinz27/portfolio",
    "stack": "HTML / CSS / JS / GSAP / Three.js / esbuild / nginx / Cloudflare Tunnel"
   }
  ],
  "projNote": "Tiap tautan mengarah ke repositori publik proyek.",
  "certH": "Sertifikasi & pendidikan",
  "certs": [
   {
    "name": "MTCNA",
    "desc": "MikroTik Certified Network Associate. No. 2602NA6309 (Februari 2026 sampai Februari 2029).",
    "links": [
     {
      "label": "Lihat sertifikat (PDF)",
      "href": "https://dasril.my.id/assets/sertifikat/mtcna.pdf"
     }
    ]
   },
   {
    "name": "EF SET Certificate",
    "desc": "English C1 Advanced, skor 66/100 (2022).",
    "links": [
     {
      "label": "Lihat sertifikat (PDF)",
      "href": "https://dasril.my.id/assets/sertifikat/ef-set-c1-advanced.pdf"
     }
    ]
   },
   {
    "name": "Oracle Academy",
    "desc": "Java Foundations (2022) dan Database Programming with SQL (2023).",
    "links": [
     {
      "label": "Lihat · Java Foundations",
      "href": "https://dasril.my.id/assets/sertifikat/oracle-java-foundations.pdf"
     },
     {
      "label": "Lihat · Database SQL",
      "href": "https://dasril.my.id/assets/sertifikat/oracle-database-sql.pdf"
     }
    ]
   },
   {
    "name": "Digitalent VSGA",
    "desc": "Junior Web Administrator, Kominfo/BBP3SDM Makassar (2024, 24 jam pelatihan).",
    "links": [
     {
      "label": "Lihat sertifikat (PDF)",
      "href": "https://dasril.my.id/assets/sertifikat/vsga-junior-web-administrator.pdf"
     }
    ]
   },
   {
    "name": "Prokerna",
    "desc": "Pelatihan Pemrograman Python Tingkat Dasar (2023, predikat Sangat Baik).",
    "links": [
     {
      "label": "Lihat sertifikat (PDF)",
      "href": "https://dasril.my.id/assets/sertifikat/prokerna-python-dasar.pdf"
     }
    ]
   }
  ],
  "eduH": "pendidikan",
  "edu": [
   {
    "name": "Universitas Muhammadiyah Makassar",
    "line": "Sarjana Teknik (S1), Teknik Informatika",
    "note": "IPK 3.61, lulus Januari 2026."
   },
   {
    "name": "SMK Muhammadiyah 2 Bontoala, Makassar",
    "line": "",
    "note": "2020."
   }
  ],
  "langH": "bahasa",
  "langs": [
   {
    "name": "Indonesia",
    "line": "penutur asli"
   },
   {
    "name": "Inggris",
    "line": "C1 Advanced (EF SET 66/100, sertifikat 2022)"
   }
  ],
  "marquee": [
   {
    "t": "MTCNA 2602NA6309"
   },
   {
    "t": "MikroTik"
   },
   {
    "t": "CCTV / NVR"
   },
   {
    "t": "LAN / WLAN"
   },
   {
    "t": "Windows"
   },
   {
    "t": "Linux server"
   },
   {
    "t": "Proxmox VE"
   },
   {
    "t": "nginx"
   },
   {
    "t": "Cloudflare Tunnel"
   },
   {
    "t": "systemd"
   },
   {
    "t": "Python"
   },
   {
    "t": "Rust"
   },
   {
    "t": "PHP / Laravel"
   },
   {
    "t": "Tailwind CSS"
   },
   {
    "t": "Alpine.js"
   },
   {
    "t": "MySQL"
   },
   {
    "t": "SQLite"
   },
   {
    "t": "Git / GitHub"
   },
   {
    "t": "EF SET C1"
   }
  ],
  "contact": {
   "h": "Mari bicara.",
   "email": "dasril.hasdar27@gmail.com",
   "gh": "LIinz27",
   "ghLabel": "github",
   "cvLabel": "cv",
   "cvText": "Unduh CV (PDF)"
  },
  "footer": "© 2026 Muhammad Dasril Asdar",
  "cv": {
   "kicker": "CV",
   "role": "Teknisi IT Support & Jaringan · Web Developer",
   "summaryH": "Ringkasan profil",
   "skillsH": "Keahlian inti",
   "expH": "Pengalaman kerja",
   "projH": "Proyek",
   "certH": "Sertifikasi, pendidikan & bahasa",
   "projects": [
    {
     "title": "Kedaiin: POS F&B Offline (PWA)",
     "role": "Fullstack Developer, Proyek Pribadi",
     "text": "Mengembangkan POS kafe/rumah makan offline-first (PWA): server lokal Node.js/Fastify + SQLite, React 19 + Vite; peran kasir/pelayan/admin, split bill, struk & KOT ESC/POS, stok/HPP, laporan + CSV.",
     "num": "Terverifikasi 1.354 test server lulus; rilis terakhir 1.3.2.",
     "stack": "Node.js / Fastify / SQLite / React 19 / Vite",
     "href": "https://github.com/LIinz27/Kedaiin-release"
    },
    {
     "title": "Sceatt: Aplikasi Keuangan Android",
     "role": "Android Developer, Proyek Pribadi",
     "text": "Membangun aplikasi keuangan pribadi offline-first (SQLite): dompet multi-akun, kepemilikan emas, simpanan berbunga, anggaran, dan usulan transaksi dari notifikasi mutasi bank/e-wallet.",
     "num": "Core Rust (JNI) + UI WebView (HTML/CSS/JS) + shell Java; 111 test Rust, 1.048 test UI lulus; APK 2,5 MB.",
     "stack": "Rust / WebView / Java",
     "href": "https://github.com/LIinz27/sceatt"
    },
    {
     "title": "Code-Turnitin: Detektor Kemiripan Kode",
     "role": "Fullstack Developer, Skripsi",
     "text": "Membangun sistem deteksi kemiripan source code (Winnowing + Jaccard Similarity): backend Python dengan rolling hash Rabin-Karp, antarmuka komparasi dua kolom (Tailwind CSS, Alpine.js).",
     "num": "Menguji pada 97 repositori (Java, JavaScript, Python), di bawah 10 ms per komparasi.",
     "stack": "Python / Tailwind CSS / Alpine.js",
     "href": "https://github.com/LIinz27/Code-Turnitin"
    },
    {
     "title": "Situs Portofolio & Hosting Homelab (dasril.my.id)",
     "role": "Developer & Infrastruktur",
     "text": "Membangun situs statis dwibahasa ID/EN bertema gelap dengan animasi GSAP/Lenis dan topologi 3D WebGL Three.js (library di-vendor lokal, build esbuild), serta hosting sendiri: VM Linux (Ubuntu) + nginx + Cloudflare Tunnel, DNS apex/www di Cloudflare, unit systemd.",
     "num": "",
     "stack": "HTML / CSS / JS / GSAP / Three.js / esbuild / nginx / Cloudflare Tunnel",
     "href": "https://github.com/LIinz27/portfolio"
    }
   ],
   "download": "Unduh CV (PDF)",
   "contact": "Hubungi saya"
  },
  "proyekPage": {
   "idx": "04",
   "h": "Proyek",
   "intro": "Enam proyek dari CV dan repositori publik LIinz27. Tiap tautan mengarah ke repositori publik; semua angka yang disebut ada di CV."
  }
 },
 "en": {
  "docTitle": "Muhammad Dasril Asdar, Network & Infrastructure Technician",
  "brand": {
   "initials": "MDA",
   "name": "Dasril Asdar",
   "full": "Muhammad Dasril Asdar"
  },
  "skip": "Skip to content",
  "nav": [
   "Skills",
   "Experience",
   "CV",
   "Projects",
   "Certifications",
   "Contact"
  ],
  "hero": {
   "role": "Network & infrastructure technician who also writes code.",
   "meta": [
    "Makassar, Indonesia",
    "MTCNA 2602NA6309"
   ],
   "cta": {
    "cv": "Download CV (PDF)",
    "cvFull": "Read full CV",
    "projects": "View projects",
    "contact": "Contact me"
   },
   "hint": "move the pointer · scroll to dolly in",
   "hint2": "drag the plug · or click a jack",
   "hint3": "scroll · the packet travels with you",
   "plateCap": [
    "homelab & client topology",
    "self-drawing lines"
   ]
  },
  "nodes": [
   {
    "id": "internet",
    "label": "internet",
    "sub": ""
   },
   {
    "id": "router",
    "label": "router",
    "sub": "mikrotik mtcna"
   },
   {
    "id": "switch",
    "label": "switch",
    "sub": ""
   },
   {
    "id": "cctv",
    "label": "cctv",
    "sub": "100+ endpoints"
   },
   {
    "id": "pc",
    "label": "pc / workstation",
    "sub": "20-40 cases"
   },
   {
    "id": "server",
    "label": "server homelab",
    "sub": "VM101, VM103"
   }
  ],
  "hopFacts": [
   [
    "internet",
    "MTCNA 2602NA6309 · active 2026-2029"
   ],
   [
    "router",
    "MikroTik router · 100+ CCTV endpoints configured"
   ],
   [
    "switch",
    "LAN/WLAN & cabling · dozens of clients"
   ],
   [
    "cctv",
    "100+ CCTV/NVR endpoints for corporate & retail clients"
   ],
   [
    "pc",
    "20-40 PC repair cases at client sites"
   ],
   [
    "server",
    "Homelab: Proxmox VE, Linux, nginx, Cloudflare Tunnel"
   ]
  ],
  "about": {
   "h2": "The topology I install and maintain.",
   "lead": "MTCNA-certified IT support & network technician: 100+ CCTV endpoints and 20-40 PC repair cases for dozens of corporate and retail clients. Experienced in LAN/WLAN installation, Windows hardware & software troubleshooting, and independent on-call support. Runs a personal homelab (Proxmox VE, Linux servers, nginx, Cloudflare Tunnel) and builds web and Android applications. Bachelor of Informatics (GPA 3.61).",
   "plateLeft": "data from CV",
   "plateRight": "no photo"
  },
  "facts": [
   {
    "k": "location",
    "v": "Makassar, Indonesia"
   },
   {
    "k": "certification",
    "v": "MTCNA 2602NA6309"
   },
   {
    "k": "education",
    "v": "Universitas Muhammadiyah Makassar / Bachelor of Engineering (S1), Informatics"
   },
   {
    "k": "languages",
    "v": "Indonesian"
   },
   {
    "k": "focus",
    "v": "CCTV, LAN/WLAN, servers"
   },
   {
    "k": "code",
    "v": "Web, Laravel, Rust"
   }
  ],
  "stats": [
   {
    "n": "100+",
    "l": "CCTV cameras"
   },
   {
    "n": "20-40",
    "l": "PC repair cases"
   },
   {
    "n": "MTCNA",
    "l": "active certification"
   },
   {
    "n": "3.61",
    "l": "Informatics GPA"
   }
  ],
  "skillsH": "Skills",
  "skills": [
   {
    "no": "01",
    "name": "IT support & infrastructure",
    "items": [
     {
      "t": "CCTV/NVR (100+ endpoints)",
      "k": "01.01"
     },
     {
      "t": "LAN/WLAN networking & cabling",
      "k": "01.02"
     },
     {
      "t": "MikroTik routers",
      "k": "01.03"
     },
     {
      "t": "Hardware troubleshooting & PC assembly",
      "k": "01.04"
     },
     {
      "t": "Windows installation",
      "k": "01.05"
     },
     {
      "t": "On-call support",
      "k": "01.06"
     }
    ]
   },
   {
    "no": "02",
    "name": "Servers & networking",
    "items": [
     {
      "t": "Proxmox VE (VMs)",
      "k": "02.01"
     },
     {
      "t": "Linux servers (Ubuntu/Debian)",
      "k": "02.02"
     },
     {
      "t": "Homelab (self-hosting)",
      "k": "02.03"
     },
     {
      "t": "AI (LLM & agent workflow)",
      "k": "02.04"
     }
    ]
   },
   {
    "no": "03",
    "name": "Programming & web",
    "items": [
     {
      "t": "JavaScript",
      "k": "03.01"
     },
     {
      "t": "Python",
      "k": "03.02"
     },
     {
      "t": "PHP (Laravel)",
      "k": "03.03"
     },
     {
      "t": "Rust",
      "k": "03.04"
     },
     {
      "t": "HTML5 & CSS3 (Tailwind CSS)",
      "k": "03.05"
     },
     {
      "t": "Alpine.js",
      "k": "03.06"
     }
    ]
   },
   {
    "no": "04",
    "name": "Databases & tools",
    "items": [
     {
      "t": "MySQL",
      "k": "04.01"
     },
     {
      "t": "SQLite",
      "k": "04.02"
     },
     {
      "t": "Git/GitHub",
      "k": "04.03"
     }
    ]
   }
  ],
  "expH": "Work experience",
  "jobs": [
   {
    "co": "Prima Karya",
    "period": "since December 2025",
    "place": "Makassar",
    "role": "IT support & network technician",
    "bullets": [
     "Installed and configured 100+ CCTV endpoints (cameras, NVR, network cabling) for dozens of corporate and retail clients.",
     "Resolved 20-40 PC repair cases at client sites (hardware, software, connectivity).",
     "Built client LAN/WLAN networks, installed Windows, and updated supporting applications."
    ]
   },
   {
    "co": "PT Sinar Galesong Pratama",
    "period": "October 2024 to December 2024",
    "place": "Makassar",
    "role": "Web developer & IT support intern",
    "bullets": [
     "Developed a PHP Laravel portfolio website for the sales team operations.",
     "Handled daily employee IT support (hardware & software) and managed code with Git/GitHub."
    ]
   }
  ],
  "projH": "Projects",
  "projects": [
   {
    "n": "01",
    "year": "2026",
    "title": "Kedaiin POS",
    "role": "POS product maker",
    "short": "Point-of-sale app; the public Kedaiin-release repository carries the release update feed, the application code stays private.",
    "long": [
     "Point-of-sale app for restaurants: a waiter tablet app and a cashier/waiter PC app, plus a server on the restaurant PC.",
     "Updates through the public update.json feed (version, sha256, package URL); the restaurant keeps running fully offline.",
     "Application code is not published; the Kedaiin-release repo only carries the feed and release packages."
    ],
    "label": "Kedaiin-release feed",
    "href": "https://github.com/LIinz27/Kedaiin-release",
    "stack": "POS / Kedaiin-release"
   },
   {
    "n": "02",
    "year": "2026",
    "title": "PC Monitor",
    "role": "PC & server monitor",
    "short": "PC and server condition monitoring tool, written in TypeScript.",
    "long": [
     "Written in TypeScript with Next.js."
    ],
    "label": "pc-monitor repo",
    "href": "https://github.com/LIinz27/pc-monitor",
    "stack": "TypeScript"
   },
   {
    "n": "03",
    "year": "2026",
    "title": "Sceatt",
    "role": "Personal finance app, Android",
    "short": "Personal finance tracking Android app: Rust core with a WebView interface.",
    "long": [
     "Personal finance Android app: daily wallets, UBS gold holdings, and interest-bearing savings.",
     "Offline-first: data stays in on-device SQLite; the only outbound connection fetches gold prices.",
     "Rust core (JNI) with a WebView interface; built without Gradle."
    ],
    "label": "sceatt repo",
    "href": "https://github.com/LIinz27/sceatt",
    "stack": "Rust / WebView"
   },
   {
    "n": "04",
    "year": "",
    "title": "Race Engineer",
    "role": "Python tool",
    "short": "Real-time F1 telemetry dashboard for races.",
    "long": [
     "Real-time F1 telemetry dashboard: live race data in a layout readable at a glance.",
     "Separate client/server architecture: display and data collector can run on different machines.",
     "Supports F1 2023, 2024, and 2025; based on the Pits n’ Giggles project (credited in the README)."
    ],
    "label": "race-engineer repo",
    "href": "https://github.com/LIinz27/race-engineer",
    "stack": "Python"
   },
   {
    "n": "05",
    "year": "2025-2026",
    "title": "Code-Turnitin",
    "role": "Fullstack Developer, thesis",
    "short": "Source-code similarity detection system (Winnowing + Jaccard similarity): Python/Flask backend with Rabin-Karp rolling hash, two-column comparison interface (Tailwind CSS, Alpine.js).",
    "long": [
     "Source-code similarity detection system using Winnowing and Jaccard similarity.",
     "Python/Flask backend with Rabin-Karp rolling hash; two-column comparison interface (Tailwind CSS, Alpine.js).",
     "Tested on 97 repositories (Java, JavaScript, Python), under 10 ms per comparison."
    ],
    "label": "Code-Turnitin repo",
    "href": "https://github.com/LIinz27/Code-Turnitin",
    "stack": "Python / Flask / Tailwind CSS / Alpine.js"
   },
   {
    "n": "06",
    "year": "2026",
    "title": "Portfolio Site (dasril.my.id)",
    "role": "Developer & Infrastructure",
    "short": "Dark-only bilingual ID/EN static site with GSAP/Lenis animation and a 3D WebGL topology (Three.js); libraries vendored locally and bundled with esbuild. Self-hosted: nginx on a Proxmox VE VM + Cloudflare Tunnel.",
    "long": [
     "Bilingual ID/EN static site, dark theme only: GSAP, Lenis, and Three.js (3D WebGL topology) vendored locally in the repo and bundled with esbuild (tools/build-vendor.sh).",
     "Self-hosted: nginx on a Proxmox VE VM, exposed through Cloudflare Tunnel (apex/www DNS on Cloudflare), systemd units.",
     "No router port forwarding; the CV PDF and certificates are served as static assets. Content stays fully readable without JS and below 980 px (static topology SVG)."
    ],
    "label": "portfolio repo",
    "href": "https://github.com/LIinz27/portfolio",
    "stack": "HTML / CSS / JS / GSAP / Three.js / esbuild / nginx / Cloudflare Tunnel"
   }
  ],
  "projNote": "Each link points to the project’s public repository.",
  "certH": "Certifications & education",
  "certs": [
   {
    "name": "MTCNA",
    "desc": "MikroTik Certified Network Associate. No. 2602NA6309 (February 2026 to February 2029).",
    "links": [
     {
      "label": "View certificate (PDF)",
      "href": "https://dasril.my.id/assets/sertifikat/mtcna.pdf"
     }
    ]
   },
   {
    "name": "EF SET Certificate",
    "desc": "English C1 Advanced, score 66/100 (2022).",
    "links": [
     {
      "label": "View certificate (PDF)",
      "href": "https://dasril.my.id/assets/sertifikat/ef-set-c1-advanced.pdf"
     }
    ]
   },
   {
    "name": "Oracle Academy",
    "desc": "Java Foundations (2022) and Database Programming with SQL (2023).",
    "links": [
     {
      "label": "View · Java Foundations",
      "href": "https://dasril.my.id/assets/sertifikat/oracle-java-foundations.pdf"
     },
     {
      "label": "View · Database SQL",
      "href": "https://dasril.my.id/assets/sertifikat/oracle-database-sql.pdf"
     }
    ]
   },
   {
    "name": "Digitalent VSGA",
    "desc": "Junior Web Administrator, Kominfo/BBP3SDM Makassar (2024, 24 training hours).",
    "links": [
     {
      "label": "View certificate (PDF)",
      "href": "https://dasril.my.id/assets/sertifikat/vsga-junior-web-administrator.pdf"
     }
    ]
   },
   {
    "name": "Prokerna",
    "desc": "Python Programming Basics training (2023, grade Excellent).",
    "links": [
     {
      "label": "View certificate (PDF)",
      "href": "https://dasril.my.id/assets/sertifikat/prokerna-python-dasar.pdf"
     }
    ]
   }
  ],
  "eduH": "education",
  "edu": [
   {
    "name": "Universitas Muhammadiyah Makassar",
    "line": "Bachelor of Engineering (S1), Informatics",
    "note": "GPA 3.61, graduated January 2026."
   },
   {
    "name": "SMK Muhammadiyah 2 Bontoala, Makassar",
    "line": "",
    "note": "2020."
   }
  ],
  "langH": "languages",
  "langs": [
   {
    "name": "Indonesian",
    "line": "native speaker"
   },
   {
    "name": "English",
    "line": "C1 Advanced (EF SET 66/100, certificate 2022)"
   }
  ],
  "marquee": [
   {
    "t": "MTCNA 2602NA6309"
   },
   {
    "t": "MikroTik"
   },
   {
    "t": "CCTV / NVR"
   },
   {
    "t": "LAN / WLAN"
   },
   {
    "t": "Windows"
   },
   {
    "t": "Linux server"
   },
   {
    "t": "Proxmox VE"
   },
   {
    "t": "nginx"
   },
   {
    "t": "Cloudflare Tunnel"
   },
   {
    "t": "systemd"
   },
   {
    "t": "Python"
   },
   {
    "t": "Rust"
   },
   {
    "t": "PHP / Laravel"
   },
   {
    "t": "Tailwind CSS"
   },
   {
    "t": "Alpine.js"
   },
   {
    "t": "MySQL"
   },
   {
    "t": "SQLite"
   },
   {
    "t": "Git / GitHub"
   },
   {
    "t": "EF SET C1"
   }
  ],
  "contact": {
   "h": "Let’s talk.",
   "email": "dasril.hasdar27@gmail.com",
   "gh": "LIinz27",
   "ghLabel": "github",
   "cvLabel": "cv",
   "cvText": "Download CV (PDF)"
  },
  "footer": "© 2026 Muhammad Dasril Asdar",
  "cv": {
   "kicker": "CV",
   "role": "IT Support & Network Technician · Web Developer",
   "summaryH": "Profile summary",
   "skillsH": "Core skills",
   "expH": "Work experience",
   "projH": "Projects",
   "certH": "Certifications, education & languages",
   "projects": [
    {
     "title": "Kedaiin: Offline F&B POS (PWA)",
     "role": "Fullstack Developer, Personal Project",
     "text": "Built an offline-first cafe/restaurant POS (PWA): local Node.js/Fastify + SQLite server, React 19 + Vite; cashier/waiter/admin roles, split bill, ESC/POS receipts & KOT, stock/COGS, reports + CSV.",
     "num": "Verified 1,354 server tests passing; latest release 1.3.2.",
     "stack": "Node.js / Fastify / SQLite / React 19 / Vite",
     "href": "https://github.com/LIinz27/Kedaiin-release"
    },
    {
     "title": "Sceatt: Android Finance App",
     "role": "Android Developer, Personal Project",
     "text": "Built an offline-first personal finance app (SQLite): multi-account wallets, gold holdings, interest-bearing savings, budgets, and transaction suggestions from bank/e-wallet mutation notifications.",
     "num": "Rust core (JNI) + WebView UI (HTML/CSS/JS) + Java shell; 111 Rust tests, 1,048 UI tests passing; 2.5 MB APK.",
     "stack": "Rust / WebView / Java",
     "href": "https://github.com/LIinz27/sceatt"
    },
    {
     "title": "Code-Turnitin: Code Similarity Detector",
     "role": "Fullstack Developer, Thesis",
     "text": "Built a source-code similarity detection system (Winnowing + Jaccard similarity): Python backend with Rabin-Karp rolling hash, two-column comparison interface (Tailwind CSS, Alpine.js).",
     "num": "Tested on 97 repositories (Java, JavaScript, Python), under 10 ms per comparison.",
     "stack": "Python / Tailwind CSS / Alpine.js",
     "href": "https://github.com/LIinz27/Code-Turnitin"
    },
    {
     "title": "Portfolio Site & Homelab Hosting (dasril.my.id)",
     "role": "Developer & Infrastructure",
     "text": "Built a dark-only bilingual ID/EN static site with GSAP/Lenis animation and a 3D WebGL topology (Three.js), libraries vendored locally with an esbuild build step, and self-hosted it: Linux VM (Ubuntu) + nginx + Cloudflare Tunnel, apex/www DNS on Cloudflare, systemd units.",
     "num": "",
     "stack": "HTML / CSS / JS / GSAP / Three.js / esbuild / nginx / Cloudflare Tunnel",
     "href": "https://github.com/LIinz27/portfolio"
    }
   ],
   "download": "Download CV (PDF)",
   "contact": "Contact me"
  },
  "proyekPage": {
   "idx": "04",
   "h": "Projects",
   "intro": "Six projects from the CV and LIinz27’s public repositories. Each link points to the project’s public repository; every number mentioned comes from the CV."
  }
 }
}

# Halaman error HTTP — satu templat, dua bahasa dalam satu file.
ERR = {
 "id": {
  "errors": [
   {
    "code": "404",
    "en": "Not Found",
    "title": "Tidak ada rute ke alamat ini.",
    "p": "Alamat yang kamu buka tidak ada di situs ini. Rute berhenti di hop keempat, tanpa balasan.",
    "end": "berhenti di hop 4"
   },
   {
    "code": "403",
    "en": "Forbidden",
    "title": "Firewall menolak permintaan ini.",
    "p": "Alamat ini ada, tetapi akses ke sana ditutup untukmu.",
    "end": "ditahan di gerbang"
   },
   {
    "code": "410",
    "en": "Gone",
    "title": "Alamat ini sudah dihapus.",
    "p": "Halaman pernah ada di sini dan sudah tidak dipakai lagi.",
    "end": "node dimatikan"
   },
   {
    "code": "500",
    "en": "Internal Server Error",
    "title": "Proses gagal di server.",
    "p": "Permintaanmu sampai, tetapi server gagal menyelesaikannya.",
    "end": "paket berbalik"
   },
   {
    "code": "502",
    "en": "Bad Gateway",
    "title": "Gateway tidak mendapat jawaban dari hulu.",
    "p": "Server di depan sana tidak mendapat balasan dari server di belakangnya.",
    "end": "hulu diam"
   },
   {
    "code": "503",
    "en": "Service Unavailable",
    "title": "Layanan sedang tidak tersedia.",
    "p": "Situs sedang dirawat atau kelebihan beban. Coba lagi sebentar lagi.",
    "end": "menunggu maintenance"
   }
  ],
  "ui": {
   "home": "Kembali ke beranda",
   "cv": "CV",
   "proyek": "Proyek",
   "otherLang": "English",
   "picker": "Kode status (mockup)",
   "disableFx": "Matikan efek",
   "enableFx": "Nyalakan efek",
   "note": "Satu templat untuk 403, 404, 410, 500, 502, 503: yang berganti hanya kode, satu baris pesan, dan akhir rute.",
   "hop": "hop",
   "noReply": "tanpa balasan"
  },
  "nav": [
   "Keahlian",
   "Pengalaman",
   "CV",
   "Proyek",
   "Sertifikasi",
   "Kontak"
  ],
  "brand": {
   "initials": "MDA",
   "name": "Dasril Asdar",
   "full": "Muhammad Dasril Asdar"
  },
  "skip": "Lewati ke konten"
 },
 "en": {
  "errors": [
   {
    "code": "404",
    "en": "Not Found",
    "title": "There is no route to this address.",
    "p": "The address you opened does not exist on this site. The route stops at hop four, with no reply.",
    "end": "stops at hop 4"
   },
   {
    "code": "403",
    "en": "Forbidden",
    "title": "The firewall refused this request.",
    "p": "This address exists, but access to it is closed to you.",
    "end": "held at the gate"
   },
   {
    "code": "410",
    "en": "Gone",
    "title": "This address has been removed.",
    "p": "A page once lived here and is no longer served.",
    "end": "node decommissioned"
   },
   {
    "code": "500",
    "en": "Internal Server Error",
    "title": "The process failed on the server.",
    "p": "Your request arrived, but the server failed to complete it.",
    "end": "packet returned"
   },
   {
    "code": "502",
    "en": "Bad Gateway",
    "title": "The gateway got no answer from upstream.",
    "p": "The server in front received no reply from the server behind it.",
    "end": "upstream silent"
   },
   {
    "code": "503",
    "en": "Service Unavailable",
    "title": "The service is unavailable right now.",
    "p": "The site is under maintenance or overloaded. Try again shortly.",
    "end": "waiting for maintenance"
   }
  ],
  "ui": {
   "home": "Back to home",
   "cv": "CV",
   "proyek": "Projects",
   "otherLang": "Bahasa Indonesia",
   "picker": "Kode status (mockup)",
   "disableFx": "Disable effect",
   "enableFx": "Enable effect",
   "note": "Same template for 403, 404, 410, 500, 502, 503: only the code, one line and the end of the route change.",
   "hop": "hop",
   "noReply": "no reply"
  },
  "nav": [
   "Skills",
   "Experience",
   "CV",
   "Projects",
   "Certifications",
   "Contact"
  ],
  "brand": {
   "initials": "MDA",
   "name": "Dasril Asdar",
   "full": "Muhammad Dasril Asdar"
  },
  "skip": "Skip to content"
 }
}

# Halaman: path, kunci, judul, deskripsi, pasangan hreflang, view.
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

ERROR_CODES = ["403", "404", "410", "500", "502", "503"]
ERR_STOP = {"404": 4, "403": 3, "410": 3, "500": 5, "502": 5, "503": 4}
ERR_MARK = {"404": "×", "403": "‖", "410": "∅", "500": "↩", "502": "○", "503": "‖"}
HOPX = [70, 170, 270, 370, 470, 570]


def t(s):
    return html.escape(str(s), quote=False)


def a(s):
    return html.escape(str(s), quote=True)


def page_url(lang, kind):
    """(id_url, en_url) untuk sepasang halaman."""
    return {"": ("/", "/en/"), "proyek": ("/proyek/", "/en/projects/"), "cv": ("/cv/", "/en/cv/")}[kind]


def head(lang, page, title, desc, pair, path):
    """Meta SEO + aset. pair = (id_path, en_path)."""
    alt = {"id": "id_ID", "en": "en_US"}[lang]
    alt2 = {"id": "en_US", "en": "id_ID"}[lang]
    out = [
        "<!doctype html>",
        '<html lang="%s" data-page="%s">' % (lang, page),
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>%s</title>" % t(title),
        '<meta name="description" content="%s">' % a(desc),
        '<meta name="color-scheme" content="dark">',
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
        '<link rel="preload" href="/assets/fonts/fraunces-600.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="preload" href="/assets/fonts/inter-400.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">',
        '<link rel="stylesheet" href="%s">' % asset("assets/css/site.css"),
        '<script src="%s" defer></script>' % asset("assets/vendor/gsap.min.js"),
        '<script src="%s" defer></script>' % asset("assets/vendor/ScrollTrigger.min.js"),
        '<script src="%s" defer></script>' % asset("assets/vendor/SplitText.min.js"),
        '<script src="%s" defer></script>' % asset("assets/vendor/lenis.min.js"),
        '<script src="%s" defer></script>' % asset("assets/js/site.js"),
        "</head>",
    ]
    return "\n".join(out)


def nav_items(lang):
    c = CONTENT[lang]
    home = "/" if lang == "id" else "/en/"
    return [
        (home + "#keahlian", c["nav"][0]),
        (home + "#pengalaman", c["nav"][1]),
        ("/cv/" if lang == "id" else "/en/cv/", c["nav"][2]),
        ("/proyek/" if lang == "id" else "/en/projects/", c["nav"][3]),
        (home + "#sertifikasi", c["nav"][4]),
        (home + "#kontak", c["nav"][5]),
    ]


def bar(lang, page, path):
    c = CONTENT[lang]
    items = nav_items(lang)
    links = []
    for i, (href, label) in enumerate(items):
        cur = ""
        if (page == "cv" and i == 2) or (page == "proyek" and i == 3):
            cur = ' aria-current="page"'
        links.append('<a href="%s"%s>%s</a>' % (a(href), cur, t(label)))
    id_href, en_href = page_url(lang, "" if page == "home" else page)
    langbox = (
        '<div class="lang" role="group" aria-label="%s">'
        '<a href="%s" hreflang="id" lang="id"%s>ID</a>'
        '<a href="%s" hreflang="en" lang="en"%s>EN</a></div>'
        % ("Pilih bahasa" if lang == "id" else "Choose language",
           id_href, ' aria-current="true"' if lang == "id" else "",
           en_href, ' aria-current="true"' if lang == "en" else "")
    )
    return (
        '<header class="bar" id="bar"><div class="bar-in">'
        '<a class="brand" href="%s"><i>%s</i><span>%s</span></a>'
        '<nav class="nav" aria-label="%s">%s</nav>%s'
        '<a class="cvbtn" href="%s" download>PDF</a>'
        "</div></header>"
        % (path if page == "home" else ("/" if lang == "id" else "/en/"),
           t(c["brand"]["initials"]), t(c["brand"]["name"]),
           "Navigasi utama" if lang == "id" else "Main navigation",
           "".join(links), langbox, CVPDF)
    )


def topo_static(lang):
    n = CONTENT[lang]["nodes"]
    aria = ("topologi: internet ke router MikroTik, switch, lalu CCTV, PC klien, dan server homelab"
            if lang == "id" else
            "topology: internet to the MikroTik router, switch, then CCTV, client PCs and the homelab server")

    def sub(i, y):
        return ('<text x="505" y="%d" text-anchor="middle" font-size="10" fill="var(--muted)">%s</text>' % (y, t(n[i]["sub"]))
                if n[i]["sub"] else "")

    desk = """<svg class="topo-s" viewBox="0 0 610 330" role="img" aria-label="%s">
    <g fill="none" stroke="var(--stroke)" stroke-width="1.2">
      <path d="M80 160 H130"/><path d="M240 160 H290"/>
      <path d="M370 160 C410 160 400 68 430 68"/><path d="M370 160 H430"/><path d="M370 160 C410 160 400 252 430 252"/>
    </g>
    <g font-family="var(--font-mono)" font-size="12.5" fill="var(--fg-2)" text-anchor="middle">
      <circle cx="52" cy="160" r="28" fill="var(--surface)" stroke="var(--stroke)"/><text x="52" y="164">%s</text>
      <rect x="130" y="128" width="110" height="64" rx="2" fill="var(--surface)" stroke="var(--stroke)"/><text x="185" y="156">%s</text><text x="185" y="174" font-size="10" fill="var(--muted)">%s</text>
      <rect x="290" y="136" width="80" height="48" rx="2" fill="var(--surface)" stroke="var(--stroke)"/><text x="330" y="164">%s</text>
      <rect x="430" y="40" width="150" height="56" rx="2" fill="var(--surface)" stroke="var(--stroke)"/><text x="505" y="74">%s</text>%s
      <rect x="430" y="132" width="150" height="56" rx="2" fill="var(--surface)" stroke="var(--stroke)"/><text x="505" y="166">%s</text>%s
      <rect x="430" y="224" width="150" height="56" rx="2" fill="var(--surface)" stroke="var(--stroke)"/><text x="505" y="258">%s</text>%s
    </g>
  </svg>""" % (a(aria), t(n[0]["label"]), t(n[1]["label"]), t(n[1]["sub"]), t(n[2]["label"]),
               t(n[3]["label"]), sub(3, 58), t(n[4]["label"]), sub(4, 150), t(n[5]["label"]), sub(5, 242))

    mob = """<svg class="topo-sm" viewBox="0 0 344 336" role="img" aria-label="%s">
    <g fill="none" stroke="var(--stroke)" stroke-width="1.2">
      <path d="M72 62 V84"/><path d="M72 148 V168"/><path d="M112 190 H176 V80 H204"/><path d="M176 190 H198"/><path d="M176 190 V290 H198"/>
    </g>
    <g font-family="var(--font-mono)" font-size="12.5" fill="var(--fg-2)" text-anchor="middle">
      <circle cx="72" cy="36" r="26" fill="var(--surface)" stroke="var(--stroke)"/><text x="72" y="40">%s</text>
      <rect x="16" y="84" width="112" height="64" rx="2" fill="var(--surface)" stroke="var(--stroke)"/><text x="72" y="110">%s</text><text x="72" y="128" font-size="10.5" fill="var(--muted)">%s</text>
      <rect x="40" y="168" width="72" height="44" rx="2" fill="var(--surface)" stroke="var(--stroke)"/><text x="76" y="195">%s</text>
      <rect x="204" y="54" width="128" height="52" rx="2" fill="var(--surface)" stroke="var(--stroke)"/><text x="268" y="76">%s</text><text x="268" y="94" font-size="10.5" fill="var(--muted)">%s</text>
      <rect x="204" y="164" width="128" height="52" rx="2" fill="var(--surface)" stroke="var(--stroke)"/><text x="268" y="186">%s</text><text x="268" y="206" font-size="10.5" fill="var(--muted)">%s</text>
      <rect x="204" y="264" width="128" height="52" rx="2" fill="var(--surface)" stroke="var(--stroke)"/><text x="268" y="286">%s</text><text x="268" y="306" font-size="10.5" fill="var(--muted)">%s</text>
    </g>
  </svg>""" % (a(aria), t(n[0]["label"]), t(n[1]["label"]), t(n[1]["sub"]), t(n[2]["label"]),
               t(n[3]["label"]), t(n[3]["sub"]), t(n[4]["label"]), t(n[4]["sub"]), t(n[5]["label"]), t(n[5]["sub"]))
    return desk, mob


def skills_html(c):
    return "".join(
        '<div class="skill" data-reveal><div class="skill-h"><h3>%s</h3><span class="cnt">%02d</span></div>'
        "<ul>%s</ul></div>"
        % (t(g["name"]), len(g["items"]),
           "".join('<li><span>%s</span><span class="k">%s</span></li>' % (t(it["t"]), t(it["k"])) for it in g["items"]))
        for g in c["skills"])


def jobs_html(c):
    return "".join(
        '<article class="job" data-reveal>'
        '<div class="job-side"><p class="job-co">%s</p><p class="job-period">%s</p><p class="job-place">%s</p></div>'
        '<div class="job-main"><h3>%s</h3><ul>%s</ul></div></article>'
        % (t(j["co"]), t(j["period"]), t(j["place"]), t(j["role"]),
           "".join("<li>%s</li>" % t(b) for b in j["bullets"]))
        for j in c["jobs"])


def certs_html(c):
    return "".join(
        '<li class="cert"><span class="cert-name">%s</span><div class="cert-body"><span class="cert-desc">%s</span>'
        '<div class="cert-links">%s</div></div></li>'
        % (t(x["name"]), t(x["desc"]),
           "".join('<a class="cert-link" href="%s" target="_blank" rel="noopener">%s</a>' % (a(l["href"]), t(l["label"]))
                   for l in x["links"]))
        for x in c["certs"])


def edu_html(c):
    out = []
    for e in c["edu"]:
        out.append('<div class="edu-item"><p class="edu-name">%s</p>%s<p class="edu-note">%s</p></div>'
                   % (t(e["name"]), ('<p class="edu-line">%s</p>' % t(e["line"])) if e["line"] else "", t(e["note"])))
    return "".join(out)


def langs_html(c):
    return "".join('<div class="edu-item"><p class="edu-name">%s</p><p class="edu-line">%s</p></div>'
                   % (t(l["name"]), t(l["line"])) for l in c["langs"])


def home_main(lang):
    c = CONTENT[lang]
    unit = "proyek" if lang == "id" else "project"
    cv_url = "/cv/" if lang == "id" else "/en/cv/"
    prj_url = "/proyek/" if lang == "id" else "/en/projects/"
    desk, mob = topo_static(lang)
    facts = "".join('<div class="sheet-row"><dt>%s</dt><dd>%s</dd></div>' % (t(f["k"]), t(f["v"])) for f in c["facts"])
    projs = "".join(
        '<article class="proj" data-reveal data-tilt>'
        '<p class="proj-top"><span>%s / %s</span><span class="y">%s</span></p>'
        '<h3 class="proj-title">%s</h3><p class="proj-role">%s</p><p class="proj-desc">%s</p>'
        '<a class="proj-link" href="%s" target="_blank" rel="noopener noreferrer">%s ↗</a>'
        '<p class="proj-stack">%s</p></article>'
        % (t(p["n"]), unit,
           t(p["year"]), t(p["title"]), t(p["role"]),
           t(p["short"]), a(p["href"]), t(p["label"]), t(p["stack"]))
        for p in c["projects"])
    mq = "".join('<span class="mq-item">%s</span>' % t(m["t"]) for m in c["marquee"])
    hero = c["hero"]
    hop0 = c["hopFacts"][0]
    hop_json = json.dumps({"nodes": c["nodes"], "facts": [h[1] for h in c["hopFacts"]], "three": asset("assets/vendor/three.topo.min.js")}, ensure_ascii=False).replace("</", "<\\/")
    return """
  <section class="hero" id="top" aria-labelledby="h1">
    <div class="stage" id="stage">
      <canvas id="gl" aria-hidden="true"></canvas>
      <div class="labels" id="labels" aria-label="node topologi"></div>
      <div class="hero-copy">
        <p class="meta"><span class="dot" aria-hidden="true"></span><span data-clock>WITA</span><span class="sep" aria-hidden="true"></span><span>%(m0)s</span><span class="sep" aria-hidden="true"></span><span>%(m1)s</span></p>
        <h1 class="display" id="h1" aria-label="Muhammad Dasril Asdar">
          <span class="ln"><span class="w"><span class="wi">Muhammad</span></span></span>
          <span class="ln"><span class="w"><span class="wi">Dasril</span></span> <span class="w"><span class="wi">Asdar</span></span></span>
        </h1>
        <p class="role">%(role)s</p>
        <div class="acts">
          <a class="btn" href="%(cvpdf)s" download>%(cta_cv)s</a>
          <a class="ulink" href="%(cv_url)s">%(cta_cvfull)s</a>
          <a class="ulink" href="%(prj_url)s">%(cta_prj)s</a>
          <a class="ulink" href="#kontak">%(cta_contact)s</a>
        </div>
      </div>
      %(desk)s
      %(mob)s
      <div class="hop" aria-live="polite"><span><b id="hopN">hop 1/6</b> · %(h0label)s</span><span id="hopT">%(h0label)s · %(h0fact)s</span></div>
      <p class="hint" id="hint">%(hint)s</p>
    </div>
  </section>
  <script type="application/json" id="hopdata">%(hopjson)s</script>

  <div class="band" data-reveal><div class="wrap band-grid">%(stats)s</div></div>

  <section class="sec" id="topologi"><div class="wrap">
    <div class="sec-top" data-reveal><span class="idx">01</span><h2>%(about_h2)s</h2></div>
    <div class="two">
      <p class="lead" data-reveal>%(about_lead)s</p>
      <div data-reveal><dl class="sheet">%(facts)s</dl></div>
    </div>
  </div></section>

  <section class="sec" id="keahlian"><div class="wrap">
    <div class="sec-top" data-reveal><span class="idx">02</span><h2>%(skillsH)s</h2></div>
    <div class="skills">%(skills)s</div>
  </div></section>

  <section class="sec" id="pengalaman"><div class="wrap">
    <div class="sec-top" data-reveal><span class="idx">03</span><h2>%(expH)s</h2></div>
    %(jobs)s
  </div></section>

  <section class="sec" id="proyek"><div class="wrap">
    <div class="sec-top" data-reveal><span class="idx">04</span><h2>%(projH)s</h2></div>
    <div class="projs">%(projs)s</div>
    <p class="mono" data-reveal style="margin-top:18px">%(projNote)s</p>
  </div></section>

  <section class="sec" id="sertifikasi"><div class="wrap">
    <div class="sec-top" data-reveal><span class="idx">05</span><h2>%(certH)s</h2></div>
    <div class="certs">
      <ul data-reveal>%(certs)s</ul>
      <div class="edu" data-reveal>
        <h3>%(eduH)s</h3>
        %(edu)s
        <h3>%(langH)s</h3>
        %(langs)s
      </div>
    </div>
    <div class="marquee" aria-hidden="true"><div class="mq-track"><div class="mq-group">%(mq)s</div><div class="mq-group">%(mq)s</div></div></div>
  </div></section>

  <section class="contact" id="kontak"><div class="wrap">
    <h2 data-reveal>%(contact_h)s</h2>
    <a class="mail" href="mailto:%(email)s" data-reveal>%(email)s</a>
    <div class="clinks" data-reveal>
      <a href="%(github)s" target="_blank" rel="noopener noreferrer"><span class="k">%(ghLabel)s</span>%(gh)s</a>
      <a href="%(cvpdf)s" download><span class="k">%(cvLabel)s</span>%(cvText)s</a>
    </div>
  </div></section>""" % {
        "m0": t(hero["meta"][0]), "m1": t(hero["meta"][1]), "role": t(hero["role"]),
        "cvpdf": CVPDF, "cv_url": cv_url, "prj_url": prj_url,
        "cta_cv": t(hero["cta"]["cv"]), "cta_cvfull": t(hero["cta"]["cvFull"]),
        "cta_prj": t(hero["cta"]["projects"]), "cta_contact": t(hero["cta"]["contact"]),
        "desk": desk, "mob": mob, "hint": t(hero["hint"]),
        "h0label": t(hop0[0]), "h0fact": t(hop0[1]), "hopjson": hop_json,
        "stats": "".join('<div class="stat"><span class="num">%s</span><span class="lab">%s</span></div>' % (t(s["n"]), t(s["l"])) for s in c["stats"]),
        "about_h2": t(c["about"]["h2"]), "about_lead": t(c["about"]["lead"]), "facts": facts,
        "skillsH": t(c["skillsH"]), "skills": skills_html(c),
        "expH": t(c["expH"]), "jobs": jobs_html(c),
        "projH": t(c["projH"]), "projs": projs, "projNote": t(c["projNote"]),
        "certH": t(c["certH"]), "certs": certs_html(c),
        "eduH": t(c["eduH"]), "edu": edu_html(c), "langH": t(c["langH"]), "langs": langs_html(c),
        "mq": mq, "contact_h": t(c["contact"]["h"]), "email": t(c["contact"]["email"]),
        "github": GITHUB, "ghLabel": t(c["contact"]["ghLabel"]), "gh": t(c["contact"]["gh"]),
        "cvLabel": t(c["contact"]["cvLabel"]), "cvText": t(c["contact"]["cvText"]),
    }


def proyek_main(lang):
    c = CONTENT[lang]
    unit = "proyek" if lang == "id" else "project"
    rows = []
    for p in c["projects"]:
        rows.append(
            '<article class="prow" data-reveal>'
            '<p class="prow-n"><b>%s / %s</b>%s</p>'
            '<div><h2>%s</h2><p class="prow-role">%s</p>'
            "<ul>%s</ul>"
            '<div class="prow-foot"><a class="proj-link" href="%s" target="_blank" rel="noopener noreferrer">%s ↗</a>'
            '<span class="prow-stack">%s</span></div></div></article>'
            % (t(p["n"]), unit, t(p["year"]), t(p["title"]), t(p["role"]),
               "".join("<li>%s</li>" % t(x) for x in p["long"]), a(p["href"]), t(p["label"]), t(p["stack"])))
    return """
  <div class="wrap">
    <header class="page-h">
      <span class="idx">04 / %(h)s</span>
      <h1>%(h)s</h1>
      <p>%(intro)s</p>
    </header>
    %(rows)s
    <p class="mono" style="padding:18px 0 40px">%(note)s</p>
  </div>""" % {"h": t(c["proyekPage"]["h"]), "intro": t(c["proyekPage"]["intro"]),
               "rows": "".join(rows), "note": t(c["projNote"])}


def cv_main(lang):
    c = CONTENT[lang]
    cv = c["cv"]
    unit = "proyek" if lang == "id" else "project"
    cvs = c["cv"]["projects"]
    cv_projects = "".join(
        '<article class="cv-proj"><p class="mono">%02d / %s</p><h3>%s</h3><p class="prow-role">%s</p><p>%s</p>%s'
        '<p class="prow-stack" style="margin-top:6px">%s</p></article>'
        % (i + 1, unit, t(p["title"]), t(p["role"]), t(p["text"]),
           ('<p>%s</p>' % t(p["num"])) if p["num"] else "", t(p["stack"]))
        for i, p in enumerate(cvs))
    return """
  <div class="wrap"><header class="page-h">
      <span class="idx">%(kicker)s</span>
      <h1>Muhammad Dasril Asdar</h1>
      <p class="cv-role">%(role)s</p>
      <div class="cv-acts"><a class="btn" href="%(cvpdf)s" download>%(download)s</a><a class="ulink" href="mailto:%(email)s">%(contact)s</a></div>
    </header>
    <div class="cv">
      <section class="cvsec" data-reveal><h2>%(summaryH)s</h2><p class="lead">%(lead)s</p></section>
      <section class="cvsec" data-reveal><h2>%(skillsH)s</h2><div class="skills">%(skills)s</div></section>
      <section class="cvsec" data-reveal><h2>%(expH)s</h2>%(jobs)s</section>
      <section class="cvsec" data-reveal><h2>%(projH)s</h2>%(cvproj)s</section>
      <section class="cvsec" data-reveal><h2>%(certH)s</h2><ul>%(certs)s</ul>
        <div class="edu" style="margin-top:22px">%(edu)s%(langs)s</div>
      </section>
    </div></div>""" % {
        "kicker": t(cv["kicker"]), "role": t(cv["role"]), "cvpdf": CVPDF,
        "download": t(cv["download"]), "email": t(c["contact"]["email"]), "contact": t(cv["contact"]),
        "summaryH": t(cv["summaryH"]), "lead": t(c["about"]["lead"]),
        "skillsH": t(cv["skillsH"]), "skills": skills_html(c),
        "expH": t(cv["expH"]), "jobs": jobs_html(c),
        "projH": t(cv["projH"]), "cvproj": cv_projects,
        "certH": t(cv["certH"]), "certs": certs_html(c), "edu": edu_html(c), "langs": langs_html(c),
    }


def page_doc(path, lang, page, title, desc, pair, cur_path):
    c = CONTENT[lang]
    main = {"home": home_main, "proyek": proyek_main, "cv": cv_main}[page](lang)
    return "\n".join([
        head(lang, page, title, desc, pair, cur_path),
        "<body>",
        '<a class="skip" href="#main">%s</a>' % t(c["skip"]),
        '<div class="veil" id="veil" aria-hidden="true"></div>',
        bar(lang, page, cur_path),
        '<main id="main">%s</main>' % main,
        '<footer class="foot"><div class="wrap foot-in"><span>%s</span></div></footer>' % t(c["footer"]),
        '<div class="ring" id="ring" aria-hidden="true"></div>',
        "</body>",
        "</html>",
        "",
    ])


# ---------- halaman error ----------

def route_svg(lang, code):
    hop = ERR_STOP[code]
    x = HOPX[hop - 1]
    ui = ERR[lang]["ui"]
    dots = []
    for i, hx in enumerate(HOPX):
        on = i < hop
        dots.append(
            '<circle cx="%d" cy="72" r="%d" fill="%s" stroke="%s" stroke-width="1.3"/>'
            '<text x="%d" y="102" text-anchor="middle" font-family="var(--font-mono)" font-size="10" fill="var(--muted)">%d</text>'
            % (hx, 9 if i == hop - 1 else 5,
               "var(--accent)" if i == hop - 1 else "var(--surface)",
               "var(--accent)" if on else "var(--stroke)", hx, i + 1))
    aria = ("rute traceroute berhenti di hop %d" % hop) if lang == "id" else ("traceroute route stops at hop %d" % hop)
    return (
        '<svg viewBox="0 0 640 120" role="img" aria-label="%s">'
        '<line x1="24" y1="72" x2="616" y2="72" stroke="var(--rule-2)" stroke-width="1.2"/>'
        '<path class="run" d="M40 72 H%d" pathLength="100" fill="none" stroke="var(--accent)" stroke-width="2.4" stroke-linecap="round"/>'
        "%s"
        '<text x="%d" y="44" text-anchor="middle" font-family="var(--font-mono)" font-size="13" fill="var(--accent)">%s</text>'
        '<text x="%d" y="118" text-anchor="middle" font-family="var(--font-mono)" font-size="10" fill="var(--muted)">%s</text>'
        "</svg>"
        % (a(aria), x, "".join(dots), x, ERR_MARK[code], x, t(ui["noReply"])))


def err_block(lang, code):
    c = ERR[lang]
    e = next(x for x in c["errors"] if x["code"] == code)
    ui = c["ui"]
    if lang == "id":
        home, cv, prj, other, other_label = "/", "/cv/", "/proyek/", "/en/", ui["otherLang"]
    else:
        home, cv, prj, other, other_label = "/en/", "/en/cv/", "/en/projects/", "/", ui["otherLang"]
    return """<div data-elang-body="%(lang)s"%(hidden)s>
<a class="skip" href="#err-%(lang)s">%(skip)s</a>
<header class="bar" id="bar-%(lang)s"><div class="bar-in">
    <a class="brand" href="%(home)s"><i>%(initials)s</i><span>%(brand)s</span></a>
    <nav class="nav" aria-label="%(navlabel)s">%(nav)s</nav>
    <div class="lang" role="group" aria-label="%(langlabel)s">
      <button type="button" data-elang="id" aria-pressed="%(pid)s" lang="id">ID</button>
      <button type="button" data-elang="en" aria-pressed="%(pen)s" lang="en">EN</button>
    </div><span class="cvbtn" aria-hidden="true">%(code)s</span>
  </div></header>
<main id="err-%(lang)s" tabindex="-1"><div class="wrap">
    <div class="err-hero">
      <div>
        <span class="statname">%(code)s · %(en)s</span>
        <span class="code">%(code)s</span>
        <h1 class="err-title">%(title)s</h1>
        <p class="err-p">%(p)s</p>
        <div class="err-acts">
          <a class="btn" href="%(home)s">%(uihome)s</a>
          <a class="ulink" href="%(cv)s">%(uicv)s</a>
          <a class="ulink" href="%(prj)s">%(uiprj)s</a>
          <a class="ulink" href="%(other)s" hreflang="%(otherlang)s">%(otherlabel)s</a>
        </div>
      </div>
      <div class="route-box">%(svg)s<p class="route-cap"><span>traceroute · 6 hop</span><b>%(end)s</b></p></div>
    </div>
    <div class="fxbar"><button type="button" class="fx" aria-pressed="false" data-off="%(fxoff)s" data-on="%(fxon)s">%(fxoff)s</button></div>
</div></main>
<footer class="foot"><div class="wrap foot-in"><span>%(footer)s</span></div></footer>
</div>""" % {
        "lang": lang, "hidden": "" if lang == "id" else " hidden",
        "skip": t(c["skip"]), "home": home, "cv": cv, "prj": prj, "initials": t(c["brand"]["initials"]), "brand": t(c["brand"]["name"]),
        "navlabel": "Navigasi utama" if lang == "id" else "Main navigation",
        "nav": "".join('<a href="%s">%s</a>' % (a(ERR_NAV[lang][i]), t(l)) for i, l in enumerate(c["nav"])),
        "langlabel": "Pilih bahasa" if lang == "id" else "Choose language",
        "pid": "true" if lang == "id" else "false", "pen": "true" if lang == "en" else "false",
        "code": code, "en": t(e["en"]), "title": t(e["title"]), "p": t(e["p"]), "end": t(e["end"]),
        "uihome": t(ui["home"]), "uicv": t(ui["cv"]), "uiprj": t(ui["proyek"]),
        "other": other, "otherlang": "en" if lang == "id" else "id", "otherlabel": t(other_label),
        "svg": route_svg(lang, code), "fxoff": t(ui["disableFx"]), "fxon": t(ui["enableFx"]),
        "footer": t("© 2026 Muhammad Dasril Asdar"),
    }


ERR_NAV = {
    "id": ["/#keahlian", "/#pengalaman", "/cv/", "/proyek/", "/#sertifikasi", "/#kontak"],
    "en": ["/en/#keahlian", "/en/#pengalaman", "/en/cv/", "/en/projects/", "/en/#sertifikasi", "/en/#kontak"],
}

ERR_SCRIPT = """<script>
(function(){
  function title(l){ var b=document.querySelector('[data-elang-body="'+l+'"]'); return b ? b.getAttribute('data-title') : document.title; }
  function setLang(l){
    var blocks=document.querySelectorAll('[data-elang-body]');
    for (var i=0;i<blocks.length;i++){ blocks[i].hidden = blocks[i].getAttribute('data-elang-body') !== l; }
    var btns=document.querySelectorAll('[data-elang]');
    for (var j=0;j<btns.length;j++){ btns[j].setAttribute('aria-pressed', String(btns[j].getAttribute('data-elang') === l)); }
    document.documentElement.lang = l === 'en' ? 'en' : 'id';
    document.title = title(l);
  }
  document.addEventListener('click', function(e){
    var b = e.target.closest ? e.target.closest('[data-elang]') : null;
    if (b){ setLang(b.getAttribute('data-elang')); return; }
    var fx = e.target.closest ? e.target.closest('.fx') : null;
    if (fx){
      var off = document.body.classList.toggle('fx-off');
      fx.setAttribute('aria-pressed', String(off));
      fx.textContent = off ? fx.getAttribute('data-on') : fx.getAttribute('data-off');
    }
  });
})();
</script>"""


def error_doc(code):
    e_id = next(x for x in ERR["id"]["errors"] if x["code"] == code)
    title = "%s %s · Muhammad Dasril Asdar" % (code, e_id["en"])
    desc = "Halaman error %s — Muhammad Dasril Asdar." % code
    body = err_block("id", code).replace('<div data-elang-body="id">',
                                          '<div data-elang-body="id" data-title="%s">' % a(title), 1)
    body_en = err_block("en", code).replace('<div data-elang-body="en" hidden>',
                                             '<div data-elang-body="en" data-title="%s" hidden>' % a(title), 1)
    return "\n".join([
        "<!doctype html>",
        '<html lang="id">',
        "<head>",
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>%s</title>" % t(title),
        '<meta name="description" content="%s">' % a(desc),
        '<meta name="robots" content="noindex">',
        '<meta name="color-scheme" content="dark">',
        '<link rel="preload" href="/assets/fonts/fraunces-600.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="preload" href="/assets/fonts/inter-400.woff2" as="font" type="font/woff2" crossorigin>',
        '<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">',
        '<link rel="stylesheet" href="%s">' % asset("assets/css/site.css"),
        "</head>",
        "<body>",
        body,
        body_en,
        ERR_SCRIPT,
        "</body>",
        "</html>",
        "",
    ])


def main():
    for path, lang, page, title, desc, pair, cur in PAGES:
        out = ROOT / path
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page_doc(path, lang, page, title, desc, pair, cur), encoding="utf-8")
        print("tulis", path)
    for code in ERROR_CODES:
        out = ROOT / ("%s.html" % code)
        out.write_text(error_doc(code), encoding="utf-8")
        print("tulis", out.name)


if __name__ == "__main__":
    main()
