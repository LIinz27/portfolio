# Spec — Situs Portofolio Muhammad Dasril Asdar

| | |
|---|---|
| Versi | v1.4 — 2026-12-28 (v1.3: 2026-12-22; v1.2: 2026-12-22; v1.1: 2026-12-22; v1: 2026-12-22) |
| Penulis | karta (kartu kanban `t_33571316`; amandemen v1.2 `t_20d9b960`; v1.3 `t_985415aa`; v1.4 `t_7ec1c1a6`) |
| Repo | `LIinz27/portfolio` (publik, GitHub) |
| Folder kerja | `~/projects/portofolio` di VM103 (`dev-server`, 192.168.11.103) |
| Sumber fakta | CV `/home/liinz/vault/Projects/karier/cv/cv-dasril-2026-12.md` (status draf); `gh repo list LIinz27` (2026-12-22); `docs/design.md` v3 (K1 KONSTELASI HOP, 2026-12-28); `docs/desain-interaktif.md` v1 §2/§6 (spesifikasi K1); `docs/adr.md` v1.4 |
| Revisi v1.4 | Sir memilih **K1 KONSTELASI HOP**, mode gelap saja (toggle terang/gelap dilepas); batasan lama dicabut atas perintah Sir 24 Des 2026; halaman error 6 kode (403/404/410/500/502/503) + batas Cloudflare Free; library vendor (GSAP 3.15.1, Lenis 1.3.32, Three.js 0.188.0) + build step esbuild. **Angka CV tidak berubah.** |
| Revisi v1.3 | Dua mode terang/gelap jadi keputusan desain final (keputusan Sir, 2026-12-22: terang = P1 Editorial Ivory, gelap = P4 Charcoal Ivory, satu tombol toggle). Fitur **F-14** ditambahkan, non-goal "Dark mode toggle" dicabut, gerbang **G-15** (kontras di dua mode) ditambahkan; G-05 dan G-14 diperjelas untuk dua mode. ADR-09 ditambahkan di `adr.md`. **Angka CV dan arah visual tidak berubah.** (Mayoritas isi v1.3 — dua mode — **digantikan v1.4**.) |
| Revisi v1.2 | Animasi jadi fitur (keputusan Sir, 2026-12-22): non-goal "Animasi berat, video, autoplay" dicabut, aturan animasi progressive enhancement (§2, F-06). G-09 ditinjau ulang (target 250 KB, batas keras 400 KB) dan gerbang G-13 + G-14 ditambahkan. ADR-07 + ADR-08 ditambahkan. |

Dokumen ini sumber kebenaran untuk kartu desain, implementasi, deploy, dan audit. Keputusan teknis beserta alternatifnya ada di [`adr.md`](adr.md). Keputusan visual (warna, tipografi, layout) **bukan** di sini — itu `design.md`.

---

## 1. Discovery

**Pemakai utama: perekrut.** Dua jenis, dengan kebutuhan berbeda:

| Pembaca | Yang dicari dalam 10–30 detik | Implikasi untuk situs |
|---|---|---|
| HRD / recruiter non-teknis | Nama, posisi yang dilamar, lokasi, bisa dihubungi, CV bisa diunduh | Identitas + niche satu baris + tombol CV di atas layar pertama; tanpa jargon yang tidak dijelaskan |
| Recruiter teknis / lead IT & infra | Bukti nyata: sertifikasi, angka pekerjaan lapangan, proyek yang jalan | Angka dari CV apa adanya (100+ titik CCTV, 20–40 kasus PC, MTCNA), proyek dengan tautan repo |
| Manajer yang membuka dari HP | Halaman cepat, tidak berantakan | Statis, ringan, responsif 360 px ke atas, terbaca tanpa JS; animasi mati bila `prefers-reduced-motion`; kanvas 3D tidak dimuat di layar kecil (fallback SVG) |

Tugas utama pembaca: memutuskan dalam hitungan detik apakah layak diwawancarai, lalu mengunduh CV atau menghubungi. Situs ini **bukan** produk; tidak ada pengguna yang perlu diajari. Nilai jualnya: bukti bahwa pemilik bisa menangani jaringan/infrastruktur **dan** menulis kode, sekaligus bukti bahwa ia bisa mengoperasikan server sendiri (situs ini di-host di homelabnya).

Batasan nyata: satu orang mengerjakan dan merawat; konten berbahasa Indonesia dan Inggris; server rumah bisa mati.

---

## 2. PRD ringkas

Perilaku yang diminta, bukan niat. L1 = wajib untuk rilis publik pertama. L2 = nilai jual, dikerjakan hanya kalau L1 sudah lulus gerbang angka.

| ID | Level | Fitur | Perilaku yang diharapkan |
|---|---|---|---|
| F-01 | L1 | Beranda | Nama, niche satu baris, lokasi "Makassar, Indonesia", ringkasan profil 2–3 kalimat, tautan CV dan proyek, kontak (email, GitHub) |
| F-02 | L1 | Halaman CV | Seluruh isi CV sebagai HTML: ringkasan, keahlian, pengalaman, proyek, sertifikasi, pendidikan, bahasa — plus tautan unduh PDF |
| F-03 | L1 | Halaman proyek | 4–6 kartu proyek terkurasi: judul, tahun, peran, 2–4 poin hasil, stack, tautan repo **publik** bila ada |
| F-04 | L1 | Bilingual | Setiap halaman punya padanan penuh ID dan EN; default ID di `/`; pemilih bahasa berupa tautan biasa; halaman EN setara isi, bukan ringkasan |
| F-05 | L1 | Kontak | Email (`mailto:`) dan profil GitHub di beranda + footer semua halaman; tanpa form |
| F-06 | L1 | Responsif, terbaca tanpa JS, animasi sebagai lapisan | Semua konten (teks CV, proyek, kontak, tautan) terbaca utuh dengan JavaScript dimatikan; tidak ada overflow horizontal 360–1920 px; animasi hanya berjalan bila JS aktif dan `prefers-reduced-motion` tidak `reduce`; animasi memakai library yang di-vendor lokal (v1.4; ADR-12) |
| F-07 | L1 | SEO dasar | `<title>` + meta description per halaman, atribut `lang`, `canonical` absolut, `hreflang` (`id`/`en`/`x-default`), Open Graph minimal, `robots.txt`, `sitemap.xml` |
| F-08 | L1 — **diubah v1.4** | Aset lokal (dulu "Tanpa pihak ketiga") | Klausul lama "nol request ke domain luar saat dimuat" **tidak wajib sejak 24 Des 2026** (dicabut Sir; ADR-11). Implementasi K1 tetap tanpa CDN runtime: semua library/aset dari origin sendiri (`assets/vendor/`, `assets/fonts/`). |
| F-09 | L2 | Bukti angka di beranda | Angka dari CV (100+ titik CCTV, 20–40 kasus PC, MTCNA) ditampilkan sebagai ringkasan terukur |
| F-10 | L2 | Studi kasus 2 proyek | Masalah → yang dikerjakan → hasil terukur (hanya angka yang ada di CV) |
| F-11 | L2 | Diagram jaringan homelab | Gambar SVG statis skema VM/host, sebagai bukti niche infra |
| F-12 | L2 | Print CSS CV | Ctrl+P halaman CV menghasilkan ≤ 2 halaman A4 yang tidak terpotong |
| F-13 | **L1 — diubah v1.4** | Halaman error HTTP — 6 kode | `403` `404` `410` `500` `502` `503` — satu templat, desain sama dengan halaman utama (token, font, header, footer), dua bahasa dalam satu file (ID default tanpa JS), `noindex`, tautan pulih, aksen traceroute 6 hop, tombol "Matikan efek"; nginx `error_page` memetakan tiap kode ke file-nya dengan status HTTP sesuai kode (terpasang 28 Des, `fcf8faa`); lewat edge Cloudflare Free, 502 dari origin pun diganti halaman Cloudflare (uji 28 Des: 16 B), dan 502/503 yang lahir di edge bukan halaman kita (ADR-13). |
| F-14 | **dicabut v1.4** | ~~Mode terang/gelap + toggle~~ | Dibatalkan keputusan K1 (2026-12-28): KONSTELASI HOP hanya mode gelap; toggle 44×44, skrip pra-paint, `localStorage` dan setelan OS dilepas. Dicatat di ADR-10; diganti F-15. |
| F-15 | L1 — **baru v1.4** | Tema gelap KONSTELASI HOP | Satu palet P4 Charcoal Ivory (`design.md` §1.1), `color-scheme: dark`, tanpa toggle dan tanpa state tersimpan. |

**Peta halaman (12 file HTML L1):**

| Halaman ID | Halaman EN | Isi |
|---|---|---|
| `/` | `/en/` | Beranda (F-01, F-05, F-09) |
| `/cv/` | `/en/cv/` | CV HTML + unduh PDF (F-02, F-12) |
| `/proyek/` | `/en/projects/` | Proyek terkurasi (F-03, F-10) |
| `403.html` `404.html` `410.html` `500.html` `502.html` `503.html` | (dua bahasa dalam satu file) | Halaman error (F-13) |

Aset bersama: `assets/css/site.css` (token K1 gelap), `assets/js/site.js` (kanvas/pin/veil/kursor/tilt + guard fallback), `assets/vendor/` (GSAP core + ScrollTrigger + SplitText, Lenis, `three.topo.min.js` + 3 lisensi), `assets/fonts/` (3 WOFF2 + OFL), `assets/cv/cv-dasril-2026-12.pdf`, `assets/sertifikat/` (6 PDF), `robots.txt`, `sitemap.xml`. Generator: `tools/gen.py` (12 file dari satu sumber), `tools/build-vendor.sh` + `tools/three-entry.js`.

**Positioning (boleh dipakai, penyuntingan akhir di kartu desain):**
- ID: "Teknisi jaringan & infrastruktur yang juga menulis kode."
- EN: "Network & infrastructure technician who also writes code."

**Aturan animasi (v1.4) — menggantikan aturan v1.2:**

- Animasi adalah **progressive enhancement**: konten utama ada di HTML pra-render dan terlihat penuh tanpa JS. Tidak boleh ada konten yang bergantung pada JS untuk muncul; aturan awal `opacity: 0` / `transform` hanya boleh berlaku di bawah `html.js`.
- `prefers-reduced-motion: reduce` **mematikan** semua animasi dan transisi, di CSS (`@media`) **dan** di JS (`matchMedia`). Saat reduce: pin/kanvas dilewati, fallback SVG statis, semua elemen opacity 1, counter = angka final. (Implikasi implementasi K1; lihat tabel batasan di bawah — kewajiban ini ikut dicabut 24 Des, tetapi tetap dipasang.)
- **Library boleh** (v1.4, ADR-11): GSAP 3.15.1 (core + ScrollTrigger + SplitText), Lenis 1.3.32, Three.js 0.188.0 di-vendor lokal + bundle esbuild (ADR-12). Tanpa CDN runtime.
- Animasi yang diminta = spesifikasi K1 `desain-interaktif.md` §2 (12 butir: 1.1–1.12). Animasi di luar itu masuk matriks `design.md` §1.2 dan lulus G-13/G-14 lebih dulu.
- Video autoplay/audio tetap bukan fitur.

**Aturan tema (v1.4) — mode gelap saja (menggantikan aturan tema v1.3):**

- Satu palet: P4 Charcoal Ivory. `:root` memuat nilai gelap; `<meta name="color-scheme" content="dark">` + `color-scheme: dark`.
- Tidak ada `data-theme`, tidak ada toggle, tidak ada `localStorage`, tidak ada skrip pra-paint.
- Garis informasional (stroke node, underline tautan, border kontrol) memakai `--stroke`; garis dekoratif `--rule`/`--rule-2`.

**Tabel batasan lama (v1.4) — dicabut vs yang tetap dipegang implementasi:**

| Klausul lama | Status sejak 24 Des 2026 | Pelaku | Yang dilakukan implementasi K1 |
|---|---|---|---|
| 0 request eksternal saat muat (F-08 lama) | **tidak wajib** (dicabut) | Sir, 24 Des 2026 | tetap 0 CDN: vendor lokal `assets/vendor/` |
| Tanpa library / CDN (ADR-07 lama) | **tidak wajib** (dicabut) | idem | GSAP 3.15.1 + ScrollTrigger + SplitText, Lenis 1.3.32, Three.js 0.188.0 di-vendor (ADR-12) |
| Beranda ≤100 KB / tanpa build step (ADR-08 lama) | **tidak wajib** (dicabut); build step boleh | idem | esbuild 0.28.2 untuk bundle Three (`tools/build-vendor.sh`); `tools/gen.py` |
| Tanpa foto | **tidak wajib** (dicabut) | idem | K1 tidak memakai foto (media = topologi 3D) |
| `prefers-reduced-motion` wajib (kartu riset `t_8b1dcb17` menyebutnya dalam daftar yang dicabut) | ikut dicabut | idem | tetap dipasang sebagai keputusan implementasi (F-06, G-14) |

Sumber: kartu riset `t_8b1dcb17` ("BATASAN LAMA SUDAH DILEPAS ATAS PERINTAH SIR (24 Des 2026)") dan kartu desain `t_c1efbac8`; catatan "dicabut" di `riset-interaktif.md` v2. Pelaku keputusan: **Sir**.

**Kandidat proyek** (semua berstatus publik per `gh repo list`, 2026-12-22): `Code-Turnitin` (Detektor Kemiripan Kode, skripsi), `flask-email-app` (Aplikasi Email Berbasis Web), `Mclaren_F1_Flutter`, `f1-point`, `react-chess`, `wdc-prediction`, `Email`, `ReginaSouls`. Repo publik yang **tidak** layak tampil: `next-dashboard` (fork orang lain), satu repo yang namanya memuat NIM (NIM sengaja tidak ditulis di dokumen publik ini), `Portofolio` (template Create React App tanpa isi karya), dan dua repo berisi materi produk lain — bukan portofolio pribadi (tidak disebut namanya di sini; sebagian mengarah ke repo privat). Pilihan akhir 6 proyek: **Sir** (daftar di `design.md` §6).

---

## 3. Non-goals

| Bukan | Alasan (berdiri sendiri) |
|---|---|
| Blog / catatan tulisan | Belum ada artikel tertulis; tiga halaman yang ada sudah memenuhi tugas utama pembaca. Menambah blog berarti menambah tanggung jawab menulis rutin. Pemicu di §6. |
| Backend, database, server aplikasi | Isinya teks yang berubah beberapa kali setahun; file statis sudah cukup. Tidak ada data pengguna yang perlu disimpan. |
| Form kontak yang menyimpan pesan | Tanpa backend tidak ada tempat menyimpan; `mailto:` dan GitHub sudah jadi kanal yang bisa dipakai perekrut. |
| Analytics pihak ketiga (Google Analytics, Meta pixel, dsb.) | Privasi pembaca dan tidak ada pertanyaan yang perlu dijawab sekarang. Catatan jujur: Cloudflare sebagai CDN/tunnel tetap mencatat request di sisi edge-nya, di luar kendali situs. |
| Cookie dan cookie banner | Konsekuensi langsung dari tidak adanya analytics/tracker. Kalau nanti ada analytics, banner ditinjau ulang. |
| CMS, admin, login | Satu penulis, konten diubah lewat git. Panel admin menambah permukaan serangan tanpa manfaat. |
| Framework JS / SPA (React, Next, Vue) | Halaman statis tanpa state; framework menambah dependensi dan risiko basi. Bandingkan repo lama `Portofolio` (Create React App, commit terakhir 2025-06-27) yang berhenti dirawat. |
| Library i18n runtime | Dua bahasa bisa diselesaikan dengan dua file per halaman (ADR-03). |
| Bahasa selain Indonesia & Inggris | Tidak ada permintaan; setiap bahasa tambahan menggandakan pekerjaan menjaga isi tetap sama. |
| Tautan atau isi repo privat | Repo privat memberi 404 ke perekrut dan bisa membocorkan pekerjaan klien. Dokumen publik ini juga sengaja tidak menyebut nama repo privat. |
| Klaim yang tidak bisa ditunjuk sumbernya (angka karangan, testimoni) | Perekrut bisa memverifikasi; satu klaim palsu merusak seluruh halaman. Semua angka harus ada di CV. |
| Foto/avatar dulu | Belum ada foto berizin. Pemicu di §6. (Batasan "tanpa foto" sudah dicabut 24 Des 2026; K1 tetap tidak memakainya.) |
| Halaman LinkedIn | Sir memutuskan tidak memakai LinkedIn (2026-12-03). |
| Regenerasi PDF CV | PDF final sudah ada dan terverifikasi 1 halaman A4; PDF bahasa Inggris belum ada (pemicu di §6). |
| Halaman jualan jasa / penawaran | Tujuan situs ini lamaran kerja, bukan akuisisi klien. |
| ~~Library animasi pihak ketiga (GSAP, AOS, Lottie) dan video hero autoplay~~ | **Dicabut v1.4 untuk library** (ADR-11, ADR-12): GSAP/Lenis/Three dipakai, di-vendor lokal. Video hero autoplay tetap bukan fitur. |
| Mode tambahan (terang, sepia, kontras tinggi, otomatis menurut jam) | v1.4: situs **gelap saja** (F-15); setiap mode tambahan menggandakan uji kontras dan palet yang dirawat. Pemicu: permintaan pembaca atau alasan aksesibilitas. |
| Toggle terang/gelap | Dilepas v1.4 (ADR-10): K1 hanya gelap; satu palet, tanpa state tersimpan. |

---

## 4. Konten & data

**Tidak ada state yang dipersist.** v1.4 mencabut pilihan mode di `localStorage` bersama toggle (ADR-10). Situs = himpunan file statis; state UI lain (mis. bahasa error page) hanya di memori halaman.

Sumber kebenaran tiap fakta:

| Fakta | Sumber | Aturan |
|---|---|---|
| Identitas, pengalaman, sertifikasi, pendidikan, bahasa, IPK | `cv-dasril-2026-12.md` | Disalin apa adanya; angka tidak dibulatkan/diperbesar |
| Proyek yang tampil | `gh repo list LIinz27` + kurasi Sir | Hanya repo publik; tautan dicek 200 |
| Kontak | CV (email, GitHub) | Nomor HP tidak wajib di situs |

Bentuk entri proyek (ditulis sebagai teks di HTML; bentuk ini dipakai kalau nanti ada generator):

```
{ nama, tahun, peran, ringkas_id, ringkas_en, poin[2..4], stack[], repo_url (publik) | null, demo_url | null }
```

---

## 5. ADR

Ringkas: ADR-01 statis tanpa framework · ADR-02 homelab VM101 + Cloudflare Tunnel · ADR-03 dua halaman per bahasa · ADR-04 proyek dikurasi manual · ADR-05 CV HTML + PDF statis · ADR-06 alamat publik menunggu domain tetap · ADR-07 animasi tanpa library (JS vanilla — **digantikan ADR-11/12**) · ADR-08 tetap statis tanpa build step (**digantikan ADR-12**) · ADR-09 dua mode dengan token semantik + toggle (**digantikan ADR-10**) · **ADR-10 K1 KONSTELASI HOP dipilih, mode gelap saja** · **ADR-11 pencabutan batasan lama (24 Des 2026)** · **ADR-12 vendor library + build step esbuild** · **ADR-13 halaman error via nginx `error_page` + batas Cloudflare Free**. Uraian lengkap: [`adr.md`](adr.md).

---

## 6. Backlog + pemicu

| Item | Alasan ditunda | Pemicu dikerjakan |
|---|---|---|
| Halaman error 502/503 dari edge Cloudflare | Paket Free tidak bisa mengganti halaman error edge (ADR-13) | Sir menaikkan paket Cloudflare, atau ada keluhan pembaca |
| ~~`nginx error_page` 6 kode~~ | **Selesai 2026-12-28** — bumi `t_54af6583` commit `fcf8faa`; verifikasi independen lewat audit `t_8f0b0aec` | — |
| Foto profil di situs | K1 tidak memakai foto | Sir minta; file `profil-2026-12.jpeg` ada di vault |
| PDF CV bahasa Inggris | PDF sekarang hanya Indonesia | Ada lamaran berbahasa Inggris yang minta berkas |
| Rename `Code-Turnitin` → nama netral, lalu tautkan | URL memuat merek pihak lain | Sir setuju rename |
| Studi kasus per proyek | 3 halaman cukup untuk rilis pertama | ≥ 2 perekrut minta detail, atau ≥ 3 lowongan minta portofolio detail |
| Blog | Tidak ada isi | ≥ 2 artikel siap tayang dan ada alasan menulis |
| Analytics self-hosted (Umami/GoatCounter di homelab) | Tidak ada pertanyaan yang perlu dijawab | Ada kebutuhan berulang tahu jumlah pengunjung |
| Form kontak ber-backend | `mailto:` cukup | Terbukti email tidak sampai (bounce) ≥ 2× atau diminta perekrut |
| Mirror ke Cloudflare Pages | Homelab cukup andal selama belum terbukti sebaliknya | Homelab mati > 24 jam dua kali dalam 30 hari |
| Generator konten kecil (satu sumber → dua bahasa) | **Sudah ada:** `tools/gen.py` | — |
| Print CSS CV | L2 | Perekrut minta versi cetak |
| Animasi/library di luar yang di-vendor (Lottie, Motion, shader baru) | Set K1 sudah ada; tiap tambahan menambah berat & permukaan uji | Sir minta setelah audit, dan G-09/G-13/G-14 masih lulus |
| Arsipkan repo lama `Portofolio` | Jangan disentuh tanpa izin; masih publik | Situs baru live dan Sir setuju diarsipkan |
| Domain tetap + named tunnel Cloudflare | **Selesai** — `dasril.my.id` aktif 2026-12-23 | — |

---

## 7. Gerbang angka

Diukur di mesin build (VM103) atau lewat tunnel, bukan diklaim dari ingatan. Ambang harus dipenuhi semua sebelum `LULUS`.

| # | Gerbang | Cara ukur | Ambang |
|---|---|---|---|
| G-01 | Paritas bahasa | Hitung `<section>`, tautan nav, dan kartu proyek di tiap pasangan halaman | Selisih = 0 untuk semua 3 pasang |
| G-02 | **Aset lokal (v1.4)** | `grep` semua `<script src>` / `<link rel=stylesheet>` di 12 HTML | 0 URL `http(s)` eksternal (dulu "0 origin selain situs" — dicabut 24 Des, ADR-11; implementasi K1 tetap lokal) |
| G-03 | Terbaca tanpa JS | Browser dengan JS dimatikan: semua teks CV/proyek/kontak ada; pemilih bahasa tetap berfungsi | 100% teks ada, 0 tautan rusak |
| G-04 | Tanpa overflow horizontal | `document.documentElement.scrollWidth === window.innerWidth` di 360, 390, 768, 1024, 1280, 1920 px | Lulus di 6 lebar |
| G-05 | Kontras (mode gelap) | Ukur pasangan warna teks/latar yang benar-benar dipakai | Teks normal ≥ 4.5:1; teks besar ≥ 3:1 |
| G-06 | Target tap | Ukur elemen interaktif terkecil (di 390 px) | Semua ≥ 44×44 px |
| G-07 | Tautan keluar hidup | `curl -o /dev/null -w '%{http_code}'` untuk setiap URL di HTML | Semua 200; 0 tautan ke repo privat |
| G-08 | Angka CV jujur | Ekstrak semua angka dari halaman CV, bandingkan dengan `cv-dasril-2026-12.md` | Setiap angka ada di sumber; 0 angka baru. Wajib hadir: 100+, 20–40, 97, 10 ms, 3.61, 66/100, 2602NA6309 |
| G-09 | Berat halaman beranda | Jumlah transfer HTML+CSS+JS+gambar (gzip), di 1440 (kanvas aktif) dan 390 (tanpa Three) | ≤ 250 KB target rilis; batas keras ≤ 400 KB (catatan di bawah tabel) |
| G-10 | Lighthouse mobile (Chrome headless, 3× median) | Performance / Accessibility / Best Practices / SEO | Semua ≥ 95 |
| G-11 | Hidup dari luar | `curl -sI https://dasril.my.id/` setelah deploy | HTTP 200, `content-type: text/html`, TLS valid, 6 halaman 200 |
| G-12 | Print CV | Cetak `/cv/` ke A4 | ≤ 2 halaman, tidak ada teks terpotong |
| G-13 | Animasi mati tanpa JS | Muat halaman dengan JavaScript dimatikan: hitung elemen `[data-reveal]`, `.wi`, yang opacity < 1 atau ter-transform | 0 elemen tersembunyi/terpotong; `html.js` tidak ada; 100% teks G-03 tetap ada |
| G-14 | `prefers-reduced-motion: reduce` | Emulasi media di Chromium headless; `getComputedStyle` semua elemen ber-animasi; periksa blok `@media (prefers-reduced-motion: reduce)` ada di CSS; kanvas tidak dimuat | 0 animasi aktif, 0 transisi > 0s, 0 elemen opacity < 1; pin/WebGL dilewati; fallback SVG tampil |
| G-15 | Kontras mode gelap tunggal (v1.4) | Ulangi G-05 + elemen grafis di 1440 dan 390 px, JS aktif dan tanpa JS | 0 elemen teks < 4.5:1 (3:1 teks besar); 0 elemen grafis < 3:1. (Perbandingan dua mode v1.3 dicabut bersama toggle) |
| G-16 | Halaman error 6 kode (baru v1.4) | `curl -sI` tiap kode lewat nginx (atau path uji); cek file ada, `noindex`, status HTTP sesuai kode, tautan pulih | 403/404/410/500/502/503 ada; 404 mengembalikan 404 (bukan 200); 0 tautan rusak; tanpa JS tetap terbaca |
| G-17 | Kanvas 3D hanya desktop (baru v1.4) | Viewport 390 & emulasi reduced-motion: periksa apakah `three.topo.min.js` diminta / `canvas` ada | 0 request Three dan 0 `canvas` di <980 px & reduced-motion; SVG statis tampil |

**Catatan G-09 (v1.4).** Angka dari ukuran file di repo (gzip-9, 2026-12-28): HTML 5.410 + CSS 4.856 + JS 200.333 (vendor 195.358 + `site.js` 4.975) + font 56.408 = **±267.007 B** di ≥980 px (Three.js 138.287 B ikut dimuat); di <980 px / reduced-motion Three tidak diunduh → **±128.720 B**. Artinya beranda desktop **di atas target 250 KB** tetapi di bawah batas keras 400 KB. Ini hitungan dari file, belum diukur di browser — angka final di audit `t_8f0b0aec` (C1: JS gzip 195,6 KB; C2: transfer 276 KB di 1440) dan keputusan direktur: **diterima** (masih di bawah batas keras 400 KB), dicatat di `docs/audit-interaktif-k1-ulang.md` §5.

**Catatan G-15 (v1.4).** Mode terang dan perbandingan dua salinan palet dicabut bersama toggle (ADR-10). Baseline terukur v1.3 dari mockup P5 tidak berlaku untuk K1; kontras K1 **belum diukur** — menunggu audit.

Gerbang L2 (F-09..F-12) hanya diukur kalau fiturnya dikerjakan; tidak boleh menurunkan ambang G-01..G-17.

---

## 8. Status jujur

| Hal | Status per 2026-12-28 |
|---|---|
| Repo `LIinz27/portfolio` | `main` per 28 Des memuat: K1 (`83597c0` redesign + `2afd13c` cache-bust), `fcf8faa` (DEPLOY: nginx `error_page` 6 kode), `3ee5caf` (fix B1/C3/C5), `099c353` (deploy: `tools/` + `docs/` tidak disajikan, `bash tools/deploy.sh` satu pintu), dan dokumen v1.4 ini; sebelumnya `20360b5` (3 mockup interaktif), `ec020f6` (riset interaktif v2) |
| `docs/` | `design.md` **v3 (KONSTELASI HOP)**; `spec.md` **v1.4**; `adr.md` **v1.4** (ADR-10..13); `desain-interaktif.md` v1; `riset-interaktif.md` v2; `DEPLOY.md`; `mockup/interaktif-{1,2,3}.html` + `-error.html` |
| Kode situs | 6 halaman utama + 6 halaman error; tema gelap saja; library vendor lokal (`assets/vendor/`); generator `tools/gen.py`; build vendor `tools/build-vendor.sh` |
| Audit | **Selesai — LULUS DENGAN CATATAN (0 bloker, 4 catatan informasi)** per `docs/audit-interaktif-k1-ulang.md` (`t_1aa908db`, 2026-12-28): audit pertama `t_8f0b0aec` TOLAK (B1 + C3/C5) → fix `3ee5caf` → audit ulang LULUS; C1/C2 **diterima direktur**. Tindak lanjut N1 (`tools/` + `docs/` tidak disajikan) selesai di `099c353` |
| nginx `error_page` 6 kode | Terpasang 2026-12-28 (`t_54af6583` bumi, commit `fcf8faa`): `error_page` 6 kode → file `internal` + header keamanan + `X-Robots-Tag: noindex`. Uji lokal: status sesuai kode, ukuran 9.108–9.232 B; edge: 403/410/500/503/404 lolos, **502 dari origin diganti halaman Cloudflare (16 B)** — batas Free |
| CV | Angka CV tidak diubah v1.4; PDF `assets/cv/cv-dasril-2026-12.pdf` 71.039 B (200) |
| VM101 app-server | nginx menyajikan situs; `cloudflared` tunnel aktif untuk `dasril.my.id` (menurut deploy 2026-12-23; cek ulang di audit) |
| Domain | `dasril.my.id` aktif |
| Foto | Tidak dipakai di K1 |
| Repo privat | 8 dari 22 repo di akun; tidak ditampilkan dan tidak disebut namanya di dokumen publik ini |

Kartu terkait: `t_70fd6e15` (init repo) · `t_ca658ba8` (desain v1, ditolak) · `t_28d2d6fb` (redesign premium, P4) · `t_20d9b960` (spec+ADR v1.2) · `t_b71c62f8` (mockup P5) · `t_985415aa` (spec+ADR v1.3) · `t_8b1dcb17` (riset interaktif v2) · `t_c1efbac8` (3 kandidat + mockup interaktif) · `t_e761c8c2` (implementasi K1) · `t_54af6583` (nginx error_page) · `t_8f0b0aec` (audit) · `t_7ec1c1a6` (dokumen v1.4 ini) · `t_53742e64` (fix B1/C3/C5) · `t_1aa908db` (audit ulang: LULUS DENGAN CATATAN) · `t_0457cd86` (deploy N1) · `t_e9e31b0e` (dokumen ini, 28 Des 2026).
