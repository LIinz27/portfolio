# Spec — Situs Portofolio Muhammad Dasril Asdar

| | |
|---|---|
| Versi | v1.6 — 2026-12-30 (v1.5: 2026-12-28; v1.4: 2026-12-28; v1.3: 2026-12-22; v1.2: 2026-12-22; v1.1: 2026-12-22; v1: 2026-12-22) |
| Penulis | karta (kartu kanban `t_33571316`; amandemen v1.2 `t_20d9b960`; v1.3 `t_985415aa`; v1.4 `t_7ec1c1a6`; v1.5 `t_8077826e`; revisi pasca-audit `t_2016b7df`; v1.6 `t_ad1da3b5`) |
| Repo | `LIinz27/portfolio` (publik, GitHub) |
| Folder kerja | `~/projects/portofolio` di VM dev |
| Sumber fakta | CV vault privat (`Projects/karier/cv/cv-dasril-2026-12.md`, status draf); `gh repo list LIinz27` (2026-12-22); `docs/design.md` v5 (KALIBER r5-3, 2026-12-30); `docs/desain-r5-3.md` §3 token/kontras, §4 animasi, §5 21 komponen, §7 library, §8 byte; `docs/adr.md` v1.6; `docs/audit-r5-kaliber.md` (`aaac491`, sela) |
| Revisi v1.6 | Desain diganti **KALIBER (r5-3)** (ADR-15): **gelap saja** (obsidian `#0A0A0C` + champagne `#D4BC8B` + ruby), movement jam mekanis `CAL. DSR-01` versi 2D SVG, **0 library JS** (vanilla + rAF + SVG + CSS), **21 interaksi**, halaman error **CALIBRE NOT FOUND** (6 kode), font OFL self-host. F-06/F-08/F-13/F-15/F-16/F-17 diubah; kontrak SEO ditulis eksplisit (§2); G-02/G-05/G-09/G-15/G-16/G-17/G-18 disesuaikan + **G-19** baru. GSAP trio, `fl.js`, `assets/vendor/`, esbuild **usang** (ADR-12). **Angka CV tidak berubah.** |
| Revisi v1.5 | Desain **r2-3+ TERANG CAIR+** (ADR-14): tema terang saja, kanvas medan cair WebGL mentah + GSAP 3.15.1 trio, 20 interaksi (→19 setelah #17 kursor cincin dicabut `4d857d7`), error 6 kode traceroute 5 hop. (Digantikan v1.6.) |
| Revisi v1.4 | K1 KONSTELASI HOP (ADR-10) — digantikan v1.5. |
| Revisi v1.3 | Dua mode terang/gelap + toggle (ADR-09) — digantikan v1.4. |
| Revisi v1.2 | Animasi jadi fitur; G-09 ditinjau ulang, G-13/G-14 ditambahkan. |

Dokumen ini sumber kebenaran untuk kartu desain, implementasi, deploy, dan audit. Keputusan teknis beserta alternatifnya ada di [`adr.md`](adr.md). Keputusan visual (warna, tipografi, layout) **bukan** di sini — itu `design.md` (v5).

---

## 1. Discovery

**Pemakai utama: perekrut.** Dua jenis, dengan kebutuhan berbeda:

| Pembaca | Yang dicari dalam 10–30 detik | Implikasi untuk situs |
|---|---|---|
| HRD / recruiter non-teknis | Nama, posisi yang dilamar, lokasi, bisa dihubungi, CV bisa diunduh | Identitas + niche satu baris + tombol CV di atas layar pertama; tanpa jargon yang tidak dijelaskan |
| Recruiter teknis / lead IT & infra | Bukti nyata: sertifikasi, angka pekerjaan lapangan, proyek yang jalan | Angka dari CV apa adanya (100+ titik CCTV, 20–40 kasus PC, MTCNA), proyek dengan tautan repo |
| Manajer yang membuka dari HP | Halaman cepat, tidak berantakan | Statis, ringan, responsif 360 px ke atas, terbaca tanpa JS; animasi mati bila `prefers-reduced-motion`; tanpa kanvas/WebGL sama sekali |

Tugas utama pembaca: memutuskan dalam hitungan detik apakah layak diwawancarai, lalu mengunduh CV atau menghubungi. Situs ini **bukan** produk; tidak ada pengguna yang perlu diajari. Nilai jualnya: bukti bahwa pemilik bisa menangani jaringan/infrastruktur **dan** menulis kode, sekaligus bukti bahwa ia bisa mengoperasikan server sendiri (situs ini di-host di homelabnya).

Batasan nyata: satu orang mengerjakan dan merawat; konten berbahasa Indonesia dan Inggris; server rumah bisa mati.

---

## 2. PRD ringkas

Perilaku yang diminta, bukan niat. L1 = wajib untuk rilis publik pertama. L2 = nilai jual, dikerjakan hanya kalau L1 sudah lulus gerbang angka.

| ID | Level | Fitur | Perilaku yang diharapkan |
|---|---|---|---|
| F-01 | L1 | Beranda | Nama, niche satu baris, lokasi "Makassar, Indonesia", ringkasan profil 2–3 kalimat, tautan CV dan proyek, kontak (email, GitHub) |
| F-02 | L1 | Halaman CV | Seluruh isi CV sebagai HTML: ringkasan, keahlian, pengalaman, proyek, sertifikasi, pendidikan, bahasa — plus tautan unduh PDF |
| F-03 | L1 | Halaman proyek | 6 kartu proyek terkurasi: judul, tahun, peran, 2–4 poin hasil, stack, tautan repo **publik** bila ada; filter per kategori (`web`/`python`/`android`/`infra`), tersinkron antara beranda dan halaman proyek |
| F-04 | L1 | Bilingual | Setiap halaman punya padanan penuh ID dan EN; default ID di `/`; pemilih bahasa berupa tautan biasa; halaman EN setara isi, bukan ringkasan |
| F-05 | L1 | Kontak | Email (`mailto:`) dan profil GitHub di beranda + footer semua halaman; tanpa form; tombol "Salin email" (dengan JS) |
| F-06 | L1 — **diubah v1.6** | Responsif, terbaca tanpa JS, gerak sebagai lapisan | Semua konten (teks CV, proyek, kontak, tautan) terbaca utuh dengan JavaScript dimatikan; tidak ada overflow horizontal 360–1920 px; gerak hanya berjalan bila JS aktif dan `prefers-reduced-motion` tidak `reduce`; **0 library JS** — vanilla + `requestAnimationFrame` + SVG `transform` + CSS custom property |
| F-07 | L1 — **diperjelas v1.6** | Kontrak SEO | Lihat §2.1 — title + description unik, `canonical` absolut, `hreflang` id/en/x-default, Open Graph minimal, `robots.txt`, `sitemap.xml` 6 URL konten, halaman error `noindex` |
| F-08 | L1 — **diubah v1.6** | Aset lokal (dulu "Tanpa pihak ketiga") | Klausul lama "nol request ke domain luar saat dimuat" **tidak wajib sejak 24 Des 2026** (dicabut Sir; ADR-11). Implementasi KALIBER tetap tanpa CDN: semua aset dari origin sendiri (`assets/css/kaliber.css`, `assets/js/kaliber.js`, `kaliber-err.js`, `assets/fonts/`). **Catatan jujur (P2 audit `aaac491`):** zona Cloudflare menyuntikkan beacon RUM `static.cloudflareinsights.com` di edge pada respons HTML untuk browser — 1 request pihak ketiga per pageview yang **bukan dari repo** |
| F-09 | L2 | Bukti angka di beranda | Angka dari CV (100+ titik CCTV, 20–40 kasus PC, MTCNA) ditampilkan sebagai ringkasan terukur |
| F-10 | L2 | Studi kasus 2 proyek | Masalah → yang dikerjakan → hasil terukur (hanya angka yang ada di CV) |
| F-11 | L2 | Diagram jaringan homelab | Gambar SVG statis skema VM/host, sebagai bukti niche infra |
| F-12 | L2 | Print CSS CV | Ctrl+P halaman CV menghasilkan ≤ 2 halaman A4 yang tidak terpotong (belum ada `@media print` per 2026-12-30) |
| F-13 | L1 — **diubah v1.6** | Halaman error HTTP — 6 kode | `403` `404` `410` `500` `502` `503` — satu templat **CALIBRE NOT FOUND** (dial berhenti, escape wheel macet di ring ruby putus-putus, chip 6 kode, tombol **Putar ulang mesin**, `?code=<kode>`), dua bahasa dalam satu file, tautan pulih, `noindex`; nginx `error_page` memetakan tiap kode ke file-nya dengan status HTTP sesuai kode (ADR-13); batas Cloudflare Free: 502 dari origin + 502/503 dari edge diganti halaman Cloudflare |
| F-14 | **dicabut v1.4** | ~~Mode terang/gelap + toggle~~ | Dibatalkan keputusan K1 (2026-12-28); diganti F-15 |
| F-15 | L1 — **diubah v1.6** | Tema **gelap saja** — KALIBER | Satu palet gelap: obsidian `#0A0A0C` + champagne `#D4BC8B` + ruby `#B4253B` (isi saja) + ivory `#ECEAE4` (`design.md` §1.1), `color-scheme: dark`, tanpa toggle, tanpa state tersimpan. Menggantikan F-15 v1.5 (terang r2-3+) — ADR-15 |
| F-16 | L1 — **diubah v1.6** | Interaksi KALIBER (**21**) | Daftar `desain-r5-3.md` §5: nav 3 view, ganti bahasa, mahkota = gulir berinersia + réserve, rail gear train, tombol wind, command palette `Ctrl/Cmd+K` (42 entri), loupe, kartu komplikasi, dialog proyek + deep-link, dialog sertifikat (iframe PDF + tab), tautan PDF, filter kategori, chip keahlian (19 rubis), roda gigi, salin email, salin tautan, tabel spec proyek, chip kode error, putar ulang mesin, kembali ke beranda, skip link. Semua punya fallback RM/ponsel dan atribut a11y |
| F-17 | L1 — **diubah v1.6** | Gerak khas KALIBER (SVG + rAF) | Dial jam mekanis `CAL. DSR-01`: escapement sinkron waktu WITA (`Asia/Makassar`, 28 800 A/h = 4 Hz), jarum detik melompat 1×/detik, gear train rail ≥1280 px, exploded movement dua jembatan saat gulir. Menggantikan shader medan cair `#fl` v1.5 (**dicabut** — 0 kanvas, 0 WebGL) |

### 2.1 Kontrak SEO (v1.6 — diperiksa audit `aaac491` §2)

| Unsur | Aturan | Bukti 2026-12-30 |
|---|---|---|
| `<title>` + `meta description` | unik per halaman, 90–214 karakter | 6/6 halaman |
| `link rel="canonical"` | absolut, per halaman (`https://dasril.my.id/…`) | 6/6 |
| `hreflang` | 3 tautan absolut per halaman: `id`, `en`, `x-default` (= versi ID) | contoh: `/proyek/` → canonical `/proyek/`, en `/en/projects/` |
| Open Graph | `og:type`, `og:site_name`, `og:title`, `og:description`, `og:locale`, `og:locale:alternate`, `og:url` | ada di 6 halaman |
| `robots.txt` | `Allow: /` + `Sitemap: https://dasril.my.id/sitemap.xml` | 200, 158 B |
| `sitemap.xml` | 6 `<loc>` (3 pasang ID/EN), tiap entri 3 `xhtml:link`; halaman error **tidak** masuk | 2.142 B |
| Halaman error | `<meta name="robots" content="noindex">` + header `x-robots-tag: noindex`; tanpa canonical | 6/6 file; 403/404 live |
| URL per view | dengan JS: `pushState` ke URL asli (`/proyek/`, `/cv/`, `/en/…`) + `canonical`/`hreflang` ikut; tanpa JS: tautan biasa | deviasi wajar vs mockup 1-berkas, dicatat README |
| Halaman non-publik | `/tools/`, `/docs/`, `/<kode>.html` (langsung) → 404 | audit §1 |

**Peta halaman (12 file HTML L1):**

| Halaman ID | Halaman EN | Isi |
|---|---|---|
| `/` | `/en/` | Beranda (F-01, F-05, F-09, F-16, F-17) |
| `/cv/` | `/en/cv/` | CV HTML + unduh PDF (F-02, F-12) |
| `/proyek/` | `/en/projects/` | Proyek terkurasi + filter + dialog detail (F-03, F-10) |
| `403.html` `404.html` `410.html` `500.html` `502.html` `503.html` | (dua bahasa dalam satu file) | Halaman error (F-13) |

Aset bersama: `assets/css/kaliber.css` (45.343 B), `assets/js/kaliber.js` (38.031 B), `assets/js/kaliber-err.js` (6.681 B), `assets/fonts/` (6 woff2 OFL + 4 lisensi, 93.992 B), `assets/cv/cv-dasril-2026-12.pdf`, `assets/sertifikat/` (6 PDF), `robots.txt`, `sitemap.xml`. Generator: `tools/gen.py` (6 halaman + 6 error dari satu sumber; Python 3 stdlib); `sitemap.xml` berkas statis terpisah. Aset dirujuk dengan hash isi `?h=<8 hex pertama sha1>`. **0 library, 0 vendor, 0 build step.**

**Positioning (boleh dipakai, penyuntingan akhir di kartu desain):**
- ID: "Teknisi jaringan & infrastruktur yang juga menulis kode."
- EN: "Network & infrastructure technician who also writes code."

**Aturan animasi (v1.6) — menggantikan aturan v1.5:**

- Animasi adalah **progressive enhancement**: konten utama ada di HTML pra-render dan terlihat penuh tanpa JS. Aturan awal `opacity: 0` / `transform` hanya boleh berlaku di bawah `html.js` (atau kelas yang ditambahkan JS, mis. `.rv`, `.wi`).
- `prefers-reduced-motion: reduce` **mematikan** semua animasi dan transisi, di CSS (`@media`) **dan** di JS (`matchMedia`): veil/loupe/rail `display:none`, jam diisi sekali, jembatan statis terangkat, `.rv` opacity 1, 0 animasi berjalan.
- **0 library JS** (ADR-15): primitif = CSS transition/animation, `requestAnimationFrame`, `IntersectionObserver`, `matchMedia`, SVG `transform`, CSS custom property. Tidak ada WebGL, tidak ada kanvas.
- Gerak & interaksi yang diminta = `desain-r5-3.md` §4 (animasi) dan §5 (21 komponen). Tambahan di luar itu masuk `design.md` §2 dan lulus G-13/G-14 lebih dulu.
- Video autoplay/audio tetap bukan fitur.

**Aturan tema (v1.6) — gelap saja (menggantikan aturan tema v1.5):**

- Satu palet gelap: `--bg #0A0A0C`, `--bg2 #0E0E12`, `--panel #131317`, `--fg #ECEAE4`, `--champagne #D4BC8B`, `--ruby #B4253B` (isi saja). `:root` memuat nilai gelap; `<meta name="color-scheme" content="dark">` + `color-scheme: dark`.
- Tidak ada `data-theme`, toggle, `localStorage`, atau skrip pra-paint. Keputusan mode ada di ADR-15.
- `--steel #7E828B` dilarang di atas `--plate`/`--panel-2` (4,31 / 4,50 tipis); `--ruby` tidak pernah jadi warna teks isi; state `is-dim` tanpa `opacity`.

**Tabel batasan lama (v1.6) — dicabut vs yang tetap dipegang implementasi:**

| Klausul lama | Status sejak 24 Des 2026 | Pelaku | Yang dilakukan implementasi KALIBER |
|---|---|---|---|
| 0 request eksternal saat muat (F-08 lama) | **tidak wajib** (dicabut) | Sir, 24 Des 2026 | 0 CDN, 0 fetch; catatan: beacon RUM Cloudflare disuntikkan edge (bukan repo) |
| Tanpa library / CDN (ADR-07 lama) | **tidak wajib** (dicabut) | idem | dipilih lagi tanpa library JS — alasan teknis, bukan kewajiban (ADR-15) |
| Beranda ≤100 KB / tanpa build step (ADR-08 lama) | **tidak wajib** (dicabut); build step boleh | idem | tidak ada build step; beranda 312.487 B mentah / 142.574 B setara-gzip (di bawah anggaran §8) |
| Tanpa foto | **tidak wajib** (dicabut) | idem | KALIBER tidak memakai foto (keputusan desain, ADR-15) |
| `prefers-reduced-motion` wajib (kartu riset `t_8b1dcb17` menyebutnya dalam daftar yang dicabut) | ikut dicabut | idem | tetap dipasang (F-06, G-14) |

Sumber: kartu riset `t_8b1dcb17` ("BATASAN LAMA SUDAH DILEPAS ATAS PERINTAH SIR (24 Des 2026)") dan `t_c1efbac8`; pembaruan v1.6: `desain-r5-3.md` §7, ADR-15.

**Kandidat proyek** (semua berstatus publik per `gh repo list`, 2026-12-22): `Code-Turnitin`, `flask-email-app`, `Mclaren_F1_Flutter`, `f1-point`, `react-chess`, `wdc-prediction`, `Email`, `ReginaSouls`. Repo publik yang **tidak** layak tampil: `next-dashboard` (fork orang lain), satu repo yang namanya memuat NIM (NIM sengaja tidak ditulis di dokumen publik ini), `Portofolio` (template Create React App tanpa isi karya), dan dua repo berisi materi produk lain. Pilihan akhir 6 proyek: **Sir** (daftar di `gen.py` `PROJECTS`) — ke-6 **Situs Portofolio** (`portfolio`), Hyundai MKS turun ke pengalaman kerja CV.

---

## 3. Non-goals

| Bukan | Alasan (berdiri sendiri) |
|---|---|
| Blog / catatan tulisan | Belum ada artikel tertulis; tiga halaman yang ada sudah memenuhi tugas utama pembaca. Pemicu di §6. |
| Backend, database, server aplikasi | Isinya teks yang berubah beberapa kali setahun; file statis sudah cukup. Tidak ada data pengguna yang perlu disimpan. |
| Form kontak yang menyimpan pesan | Tanpa backend tidak ada tempat menyimpan; `mailto:` dan GitHub sudah jadi kanal yang bisa dipakai perekrut. |
| Analytics pihak ketiga (Google Analytics, Meta pixel, dsb.) | Privasi pembaca. Catatan jujur (audit `aaac491`): repo tidak memuat analytics/tracker, tetapi **zona Cloudflare menyuntikkan beacon RUM** `static.cloudflareinsights.com` di edge untuk request browser, dan Cloudflare mencatat request di sisi edge — di luar kendali repo. |
| Cookie dan cookie banner | Tidak ada cookie/tracker di repo, jadi tidak ada banner. Kalau nanti ada analytics di repo, banner ditinjau ulang. |
| CMS, admin, login | Satu penulis, konten diubah lewat git. Panel admin menambah permukaan serangan tanpa manfaat. |
| Framework JS / SPA (React, Next, Vue) | Halaman statis tanpa state; framework menambah dependensi dan risiko basi. Bandingkan repo lama `Portofolio` (Create React App, commit terakhir 2025-06-27) yang berhenti dirawat. |
| Library i18n runtime | Dua bahasa diselesaikan dengan dua halaman per bahasa (ADR-03); span `data-l` di HTML. |
| Bahasa selain Indonesia & Inggris | Tidak ada permintaan; setiap bahasa tambahan menggandakan pekerjaan menjaga isi tetap sama. |
| Tautan atau isi repo privat | Repo privat memberi 404 ke perekrut dan bisa membocorkan pekerjaan klien. Dokumen publik ini juga sengaja tidak menyebut nama repo privat. |
| Klaim yang tidak bisa ditunjuk sumbernya (angka karangan, testimoni) | Perekrut bisa memverifikasi; satu klaim palsu merusak seluruh halaman. Semua angka harus ada di CV. |
| Foto/avatar | Belum ada foto berizin; KALIBER tidak memakainya (pilihan desain, ADR-15). Pemicu di §6. |
| Halaman LinkedIn | Sir memutuskan tidak memakai LinkedIn (2026-12-03). |
| Regenerasi PDF CV | PDF final sudah ada dan terverifikasi 1 halaman A4; PDF bahasa Inggris belum ada (pemicu di §6). |
| Halaman jualan jasa / penawaran | Tujuan situs ini lamaran kerja, bukan akuisisi klien. |
| Library animasi pihak ketiga (GSAP, AOS, Lottie), kanvas 3D/WebGL, smooth scroll, video hero autoplay | v1.6: KALIBER memilih **0 library** (ADR-15); library boleh secara kebijakan (ADR-11) tetapi tidak dipakai. Video autoplay dan smooth-scroll library tetap bukan fitur. |
| Mode tambahan (terang, sepia, kontras tinggi, otomatis menurut jam) | v1.6: situs **gelap saja** (F-15, ADR-15); setiap mode tambahan menggandakan uji kontras dan palet. Pemicu: permintaan pembaca atau alasan aksesibilitas. |
| Toggle terang/gelap | Dilepas v1.4 (ADR-10), dikunci lagi v1.6 (ADR-15): satu palet gelap, tanpa state tersimpan. |
| Kursor kustom / `cursor:none` | Dicabut sejak r2 (28 Des 2026); KALIBER memakai loupe (pointer halus) dan kursor bawaan browser — `desain-r5-3.md` §6. |

---

## 4. Konten & data

**Tidak ada state yang dipersist.** Situs = himpunan file statis; state UI (bahasa, filter, item palette) hanya di memori halaman. Tidak ada `localStorage`, tidak ada cookie.

Sumber kebenaran tiap fakta:

| Fakta | Sumber | Aturan |
|---|---|---|
| Identitas, pengalaman, sertifikasi, pendidikan, bahasa, IPK | `cv-dasril-2026-12.md` | Disalin apa adanya; angka tidak dibulatkan/diperbesar |
| Proyek yang tampil | `gh repo list LIinz27` + kurasi Sir | Hanya repo publik; tautan dicek 200; 6 kartu (`gen.py` `PROJECTS`) |
| Kontak | CV (email, GitHub) | Nomor HP tidak wajib di situs |

Atribut HTML proyek: `data-slug` (kedaiin, pc-monitor, sceatt, race-engineer, code-turnitin, portfolio) + kategori filter `web` `python` `android` `infra` (6/4/2/1/2; proyek boleh 2 kategori). Kartu ke-6 **Situs Portofolio** menyebut stack `HTML / CSS / JS / nginx / Cloudflare Tunnel` dan deskripsi tanpa library JS (diperbaiki `1145196`).

---

## 5. ADR

Ringkas: ADR-01 statis tanpa framework · ADR-02 homelab VM app + Cloudflare Tunnel · ADR-03 dua halaman per bahasa · ADR-04 proyek dikurasi manual · ADR-05 CV HTML + PDF statis · ADR-06 alamat publik menunggu domain tetap · ADR-07 animasi tanpa library (**digantikan ADR-11/12**) · ADR-08 tanpa build step (**digantikan ADR-12**) · ADR-09 dua mode + toggle (**digantikan ADR-10**) · ADR-10 K1 KONSTELASI HOP (**digantikan ADR-14**) · ADR-11 pencabutan batasan lama (24 Des 2026) · ADR-12 vendor library + esbuild (**usang, ADR-15**) · ADR-13 halaman error via nginx `error_page` + batas Cloudflare Free · ADR-14 r2-3+ TERANG CAIR+ (**digantikan ADR-15**) · **ADR-15 KALIBER (r5-3) dipilih — gelap saja, 0 library JS, tanpa build step**. Uraian lengkap: [`adr.md`](adr.md).

---

## 6. Backlog + pemicu

| Item | Alasan ditunda | Pemicu dikerjakan |
|---|---|---|
| Halaman error 502/503 dari edge Cloudflare | Paket Free tidak bisa mengganti halaman error edge (ADR-13) | Sir menaikkan paket Cloudflare, atau ada keluhan pembaca |
| ~~`nginx error_page` 6 kode~~ | **Selesai 2026-12-28** — bumi `t_54af6583` commit `fcf8faa`; terpasang utuh di KALIBER | — |
| Purge cache edge untuk `/assets/js/site.js` + `/assets/css/site.css` | Sudah dihapus repo di `5a8eec0`, masih 200 dari cache edge sampai TTL 7 hari atau di-purge (P2-3 audit `aaac491`) | TTL habis sendiri, atau Sir purge zona Cloudflare |
| Foto profil di situs | KALIBER tidak memakai foto (pilihan desain, ADR-15) | Sir minta; file `profil-2026-12.jpeg` ada di vault |
| PDF CV bahasa Inggris | PDF sekarang hanya Indonesia | Ada lamaran berbahasa Inggris yang minta berkas |
| Rename `Code-Turnitin` → nama netral, lalu tautkan | URL memuat merek pihak lain | Sir setuju rename |
| Studi kasus per proyek | 3 halaman cukup untuk rilis pertama | ≥ 2 perekrut minta detail, atau ≥ 3 lowongan minta portofolio detail |
| Blog | Tidak ada isi | ≥ 2 artikel siap tayang dan ada alasan menulis |
| Analytics self-hosted (Umami/GoatCounter di homelab) | Tidak ada pertanyaan yang perlu dijawab; beacon RUM Cloudflare sudah ada di edge | Ada kebutuhan berulang tahu jumlah pengunjung |
| Form kontak ber-backend | `mailto:` cukup | Terbukti email tidak sampai (bounce) ≥ 2× atau diminta perekrut |
| Mirror ke Cloudflare Pages | Homelab cukup andal selama belum terbukti sebaliknya | Homelab mati > 24 jam dua kali dalam 30 hari |
| Generator konten kecil (satu sumber → dua bahasa) | **Sudah ada:** `tools/gen.py` | — |
| Print CSS CV (`@media print`) | L2 | Perekrut minta versi cetak |
| Lighthouse mobile | Belum diukur (tidak ada di audit `aaac491`) | Sebelum rilis berikutnya |
| `docs/DEPLOY.md` masih menyebut esbuild/`build-vendor.sh`/`assets/vendor/` | Pra-r5-3 | Kartu dokumen DEPLOY berikutnya |
| Arsipkan repo lama `Portofolio` | Jangan disentuh tanpa izin; masih publik | Situs baru live dan Sir setuju diarsipkan |
| Domain tetap + named tunnel Cloudflare | **Selesai** — `dasril.my.id` aktif 2026-12-23 | — |
| Mode terang | Tidak ada (gelap saja, ADR-15) | Sir minta → ADR baru |

---

## 7. Gerbang angka

Diukur di mesin build (VM dev), lewat edge, atau dari berkas repo — bukan diklaim dari ingatan. Ambang harus dipenuhi semua sebelum `LULUS`.

| # | Gerbang | Cara ukur | Ambang |
|---|---|---|---|
| G-01 | Paritas bahasa | Hitung `<section>`, tautan nav, dan kartu proyek di tiap pasangan halaman | Selisih = 0 untuk semua 3 pasang |
| G-02 | **Aset lokal (v1.6)** | `grep` semua `<script src>` / `<link rel=stylesheet>` di 12 HTML | 0 URL `http(s)` eksternal; 0 `fetch`/`XHR` di JS (catatan: beacon RUM Cloudflare disuntikkan edge, bukan dari repo) |
| G-03 | Terbaca tanpa JS | Browser dengan JS dimatikan: semua teks CV/proyek/kontak ada; pemilih bahasa tetap berfungsi | 100% teks ada, 0 tautan rusak |
| G-04 | Tanpa overflow horizontal | `document.documentElement.scrollWidth === window.innerWidth` di 360, 390, 768, 1024, 1280, 1920 px | Lulus di 6 lebar |
| G-05 | Kontras (mode gelap) | Ukur pasangan warna teks/latar yang benar-benar dipakai (`getComputedStyle`, blend ke latar solid) | Teks normal ≥ 4.5:1; teks besar ≥ 3:1 |
| G-06 | Target tap | Ukur elemen interaktif terkecil (di 390 px dan 1280 px) | Semua ≥ 44×44 px |
| G-07 | Tautan keluar hidup | `curl -o /dev/null -w '%{http_code}'` untuk setiap URL di HTML | Semua 200; 0 tautan ke repo privat |
| G-08 | Angka CV jujur | Ekstrak semua angka dari halaman CV, bandingkan dengan `cv-dasril-2026-12.md` | Setiap angka ada di sumber; 0 angka baru. Wajib hadir: 100+, 20–40, 97, 10 ms, 3.61, 66/100, 2602NA6309 |
| G-09 | Berat halaman beranda | Jumlah transfer HTML+CSS+JS+gambar+font (gzip), di 1280 dan 390 — atau hitungan berkas bila browser belum diukur | ≤ 250 KB target rilis; batas keras ≤ 400 KB; di bawah anggaran `desain-r5-3.md` §8 (338.645 B / gzip 143.708 B) |
| G-10 | Lighthouse mobile (Chrome headless, 3× median) | Performance / Accessibility / Best Practices / SEO | Semua ≥ 95 |
| G-11 | Hidup dari luar | `curl -sI https://dasril.my.id/` setelah deploy | HTTP 200, `content-type: text/html`, TLS valid, 6 halaman 200 |
| G-12 | Print CV | Cetak `/cv/` ke A4 | ≤ 2 halaman, tidak ada teks terpotong |
| G-13 | Animasi mati tanpa JS | Muat halaman dengan JavaScript dimatikan: hitung elemen yang opacity < 1 atau ter-transform (`.rv`, `.wi`) | 0 elemen tersembunyi/terpotong; `html.js` tidak ada; 100% teks G-03 tetap ada |
| G-14 | `prefers-reduced-motion: reduce` | Emulasi media di Chromium headless; `getComputedStyle` semua elemen ber-animasi; periksa blok `@media (prefers-reduced-motion: reduce)` ada di CSS | 0 animasi aktif, 0 transisi > 0s, 0 elemen opacity < 1; veil/loupe/rail `display:none`; jam diisi sekali; jembatan statis terangkat |
| G-15 | Kontras mode gelap tunggal (v1.6) | Ulangi G-05 + elemen grafis di 1280 dan 390 px, JS aktif dan tanpa JS | 0 elemen teks < 4.5:1 (3:1 teks besar); 0 elemen grafis < 3:1; `--steel` tidak pernah di `--plate`/`--panel-2`; `--ruby` bukan teks isi |
| G-16 | Halaman error 6 kode (v1.6) | `curl -sI` tiap kode lewat nginx (atau path uji); cek file ada, `noindex`, status HTTP sesuai kode, tautan pulih, templat CALIBRE NOT FOUND (dial berhenti, chip 6 kode, tombol Putar ulang mesin, `kaliber-err.js` 1×) | 403/404/410/500/502/503 ada; 404 mengembalikan 404 (bukan 200); 0 tautan rusak; tanpa JS tetap terbaca; `?code=` menguji 6 kode |
| G-17 | **0 library / 0 kanvas (v1.6)** | `grep -oiE 'gsap\|scrolltrigger\|lenis\|three\|webgl'` di 12 HTML + `assets/js` + `assets/css`; `ls assets/vendor` | 0 hit; `assets/vendor/` tidak ada; 0 `<canvas>`; 0 `fetch`/`XHR`/`sendBeacon` |
| G-18 | Interaksi KALIBER (v1.6) | Uji fungsional minimal: palette (`Ctrl+K`, Esc, 42 entri), dialog proyek + deep-link + focus trap, filter kategori, chip keahlian, salin email + toast, mahkota (drag + keyboard), escapement sinkron jam, putar ulang mesin | Semua jalan tanpa console error; fokus kembali ke pemicu; Esc menutup |
| G-19 | **Kontrak SEO (v1.6)** | Periksa `head` 6 halaman + `robots.txt` + `sitemap.xml` + header 403/404 | `canonical` absolut 6/6; 3 `hreflang` 6/6; title+description unik; 6 `<loc>` + 3 `xhtml:link`; error `noindex` + `x-robots-tag`; `/tools/`,`/docs/` → 404 |

**Catatan G-09 (v1.6).** Hitungan berkas repo @ `1145196` (dicek `t_ad1da3b5`, 2026-12-30): `index.html` 135.121 B (gzip-9 28.146) + `kaliber.css` 45.343 (9.666) + `kaliber.js` 38.031 (10.770) + font 93.992 = **312.487 B mentah / 142.574 B setara-gzip** — di bawah anggaran §8 `desain-r5-3.md` (338.645 / 143.708). Audit `aaac491` §4 (atas `ca853e3`, sebelum perbaikan `1145196`): 312.319 / 142.637. Halaman error (404, sebelum `1145196` 164.568 / 110.263; sesudah 164.501 / 110.269). **Transfer browser r5-3 belum diukur** (audit `aaac491` menghitung dari berkas; r2-3+ dulu 122.823 B brotli).

**Catatan G-15 (v1.6).** Audit `aaac491` §3 (nilai dari `getComputedStyle`, blend ke latar solid): kontras teks terendah **4,81:1** di beranda (304 simpul teks 1280 / 302 di 390; 0 simpul < 4,5) dan **5,14:1** di halaman error (0 < 4,5). Tabel token: `desain-r5-3.md` §3.1 — `--steel`/`--panel` 4,81; `--steel`/`--plate` 4,31 **dilarang**; `--ruby` 3,08 isi saja; `--edge` border kontrol terendah 3,44.

**Catatan G-06 — target tap (v1.6).** Audit `aaac491` §3: sweep `button, a[href], input, [tabindex]` terlihat → **0 elemen < 44 px** di 1280×800 dan 390×844 (beranda sebelum & sesudah gulir, proyek, cv, error, palette mobile); skip link 112×44. **LULUS.**

**Catatan G-09/G-14/G-16/G-18 status (v1.6).** Audit `aaac491` (sela, 2026-12-30, `docs/audit-r5-kaliber.md`): **LULUS DENGAN CATATAN — 0 P0, 1 P1, 4 P2**. Gates yang terukur lolos: edge 6 halaman + 7 PDF + error 403/404, teks terbaca tanpa JS, canonical/hreflang absolut, noindex, 0 tautan eksternal gagal, 0 error konsol, 0 overflow, kontras 4,81:1, RM 0 gerak, 20+ state interaktif CDP, byte di bawah §8, 0 library JS, font OFL lengkap, gate sanitasi §2 = 0 di semua file r5-3. P1 (deskripsi proyek menyebut GSAP/Lenis/Three.js) + P2 script `kaliber-err.js` 2× ditutup `1145196` (`t_ef57d174`); P2-2 RUM beacon, P2-3 cache edge, P2-4 4 baris `docs/adr.md` ditutup di dokumen (`t_ad1da3b5`). **Belum diukur:** Lighthouse mobile, print CV, pembaca layar nyata, perangkat sentuh nyata.

Gerbang L2 (F-09..F-12) hanya diukur kalau fiturnya dikerjakan; tidak boleh menurunkan ambang G-01..G-19.

---

## 8. Status jujur

| Hal | Status per 2026-12-30 |
|---|---|
| Repo `LIinz27/portfolio` | `main` = `1145196` (`t_ef57d174`) di atas `aaac491` (audit) ← `ca853e3` (gerbang sanitasi r3) ← `5a8eec0` (KALIBER live: gen.py baru, `kaliber.css/js`, 6 halaman + 6 error) ← `a1e5997` (dokumen r5). Sejarah: K1 (`83597c0`), r2-3+ (`5b4b2b2`) |
| `docs/` | `design.md` **v5 (KALIBER)**; `spec.md` **v1.6**; `adr.md` **v1.6** (ADR-15 baru, ADR-12 usang, ADR-14 digantikan); `audit-r5-kaliber.md`; `desain-r5-3.md` (status live sejak 2026-12-30); `desain-r5-2.md` + `desain-r4.md` (branch `r4`) ditandai *kandidat tidak terpilih*; `riset-r5.md`; arsip r2/r3 |
| Kode situs | 6 halaman + 6 halaman error; tema gelap saja; **0 library JS**; 1 CSS + 2 JS (`kaliber.js`, `kaliber-err.js`); 6 woff2 OFL; generator `tools/gen.py`; **tanpa build step** |
| Live | `dasril.my.id` 6 halaman 200 (`/` 135.121 B ≡ repo), 404 kustom 18.485 B ≡ `404.html` (sha `8d19efd1…`), 403 direktori; 7 PDF 200 (audit §1). Dicek ulang `t_ad1da3b5`: 6× 200 + `/tidak-ada-xyz-123` 404 |
| Byte (repo @ `1145196`) | beranda 312.487 B mentah / 142.574 B setara-gzip; error 164.501 / 110.269; CSS 45.343; `kaliber.js` 38.031; `kaliber-err.js` 6.681; font 93.992 |
| Yang belum lulus | Tidak ada P0/P1 terbuka. Audit `aaac491`: 0 P0, 1 P1 (ditutup `1145196`), 4 P2 (2 ditutup `1145196`; P2-2 RUM beacon & P2-3 cache edge = keadaan zona Cloudflare, dicatat; P2-4 = dokumen, ditutup `t_ad1da3b5`) |
| Audit | sela (`t_24a3a41a`), 2026-12-30, `docs/audit-r5-kaliber.md`: **LULUS DENGAN CATATAN** |
| nginx `error_page` 6 kode | Terpasang 2026-12-28 (`fcf8faa`); tidak berubah di r5-3; templat CALIBRE NOT FOUND; batas Cloudflare Free (502 origin + edge) tetap |
| CV | Angka CV tidak diubah v1.6; PDF `assets/cv/cv-dasril-2026-12.pdf` 71.039 B (200) |
| VM app / Domain | nginx menyajikan situs; `cloudflared` tunnel aktif; `dasril.my.id` aktif sejak 2026-12-23 |
| Foto | Tidak dipakai (sejak r2-3; KALIBER tanpa foto) |
| Repo privat | 8 dari 22 repo di akun; tidak ditampilkan dan tidak disebut namanya di dokumen publik ini |
| Detail operasional | Vault privat (`Projects/karier/portofolio-ops.md`) — nomor VM, IP, kunci, UUID tunnel/akun/zone Cloudflare sengaja tidak ada di repo publik |

Kartu terkait: `t_70fd6e15` (init repo) · `t_ca658ba8` (desain v1, ditolak) · `t_28d2d6fb` (P4) · `t_20d9b960` (spec+ADR v1.2) · `t_b71c62f8` (mockup P5) · `t_985415aa` (v1.3) · `t_8b1dcb17` (riset interaktif) · `t_c1efbac8` (3 kandidat K) · `t_e761c8c2` (K1) · `t_54af6583` (nginx error_page) · `t_8f0b0aec` (audit K1) · `t_7ec1c1a6` (v1.4) · `t_63f204bb` (riset putaran 2) · `t_9d3ec482` (3 kandidat r2) · `t_19551498` (r2-3+) · `t_5629c306` (implementasi r2-3+) · `t_550c430b` (audit r2-3+) · `t_8077826e` (v1.5) · `t_80f29b59` (audit ulang r2-3+) · `t_2016b7df` (revisi pasca-audit r2-3+) · `t_d29e8c9e` (riset putaran 5, nara) · `t_4a90c876` (r5-3 KALIBER, rupa) · `t_ec620613` (r5-2 PETA PELAYARAN, rupa) · `t_e1b70050` (r4 KONSOL SHIFT, rupa) · `t_f420374d` (implementasi KALIBER, `5a8eec0`) · `t_24a3a41a` (audit r5-3, sela, `aaac491`) · `t_ef57d174` (perbaikan pasca-audit, `1145196`) · `t_ad1da3b5` (dokumen v1.6 ini).
