# Spec — Situs Portofolio Muhammad Dasril Asdar

| | |
|---|---|
| Versi | v1.5 — 2026-12-28 (v1.4: 2026-12-28; v1.3: 2026-12-22; v1.2: 2026-12-22; v1.1: 2026-12-22; v1: 2026-12-22) |
| Penulis | karta (kartu kanban `t_33571316`; amandemen v1.2 `t_20d9b960`; v1.3 `t_985415aa`; v1.4 `t_7ec1c1a6`; v1.5 `t_8077826e`; revisi pasca-audit `t_2016b7df`) |
| Repo | `LIinz27/portfolio` (publik, GitHub) |
| Folder kerja | `~/projects/portofolio` di VM103 (`dev-server`, 192.168.11.103) |
| Sumber fakta | CV `/home/liinz/vault/Projects/karier/cv/cv-dasril-2026-12.md` (status draf); `gh repo list LIinz27` (2026-12-22); `docs/design.md` v4 (r2-3+ TERANG CAIR+, 2026-12-28); `docs/desain-r2-plus.md` v1 §2/§6 (spesifikasi r2-3+, 20 interaksi) + `docs/desain-r2.md` §4 (token r2-3); `docs/adr.md` v1.5 |
| Revisi v1.5 | Desain diganti **r2-3+ TERANG CAIR+** (ADR-14): **tema terang saja** (satu palet gading), kanvas **medan cair WebGL mentah** + GSAP 3.15.1 core/ScrollTrigger/SplitText, **20 interaksi**, halaman error **tetap 6 kode** dengan traceroute **5 hop** + tombol Putar ulang. F-15 diganti (tema terang); aturan animasi + tema baru; library: Lenis + Three.js dilepas; foto tetap tidak dipakai di r2-3+; konten: kartu proyek ke-6 Hyundai MKS → Situs Portofolio. **Angka CV tidak berubah.** |
| Revisi v1.5 (pasca-audit, 28 Des 2026) | **G-06 LULUS** setelah audit ulang `t_80f29b59` (`docs/audit-r2-k1-ulang.md`, putusan **LULUS DENGAN CATATAN**, 0 bloker, 2 catatan): 0 elemen <44×44 di 390 & 1440; catatan **U-1** (`.skl` tumpang tindih) & **U-2** (`.prj.dim` .72) ditutup `1191826` (`t_37894c78`); interaksi **#17 kursor cincin dicabut** atas perintah Sir (`4d857d7`, `t_ebcbbfa1`) → situs memakai 19 interaksi. B2/C1/C2/C5/C6/C8 tertutup (`2ced028`). **Angka CV tidak berubah.** |
| Revisi v1.4 | Sir memilih **K1 KONSTELASI HOP**, mode gelap saja (toggle terang/gelap dilepas); batasan lama dicabut atas perintah Sir 24 Des 2026; halaman error 6 kode (403/404/410/500/502/503) + batas Cloudflare Free; library vendor (GSAP 3.15.1, Lenis 1.3.32, Three.js 0.188.0) + build step esbuild. **Angka CV tidak berubah.** (Mayoritas isi v1.4 — tema gelap K1 — **digantikan v1.5**.) |
| Revisi v1.3 | Dua mode terang/gelap jadi keputusan desain final (keputusan Sir, 2026-12-22: terang = P1 Editorial Ivory, gelap = P4 Charcoal Ivory, satu tombol toggle). Fitur **F-14** ditambahkan, non-goal "Dark mode toggle" dicabut, gerbang **G-15** (kontras di dua mode) ditambahkan; G-05 dan G-14 diperjelas untuk dua mode. ADR-09 ditambahkan di `adr.md`. **Angka CV dan arah visual tidak berubah.** (Mayoritas isi v1.3 — dua mode — **digantikan v1.4**.) |
| Revisi v1.2 | Animasi jadi fitur (keputusan Sir, 2026-12-22): non-goal "Animasi berat, video, autoplay" dicabut, aturan animasi progressive enhancement (§2, F-06). G-09 ditinjau ulang (target 250 KB, batas keras 400 KB) dan gerbang G-13 + G-14 ditambahkan. ADR-07 + ADR-08 ditambahkan. |

Dokumen ini sumber kebenaran untuk kartu desain, implementasi, deploy, dan audit. Keputusan teknis beserta alternatifnya ada di [`adr.md`](adr.md). Keputusan visual (warna, tipografi, layout) **bukan** di sini — itu `design.md` (v4).

---

## 1. Discovery

**Pemakai utama: perekrut.** Dua jenis, dengan kebutuhan berbeda:

| Pembaca | Yang dicari dalam 10–30 detik | Implikasi untuk situs |
|---|---|---|
| HRD / recruiter non-teknis | Nama, posisi yang dilamar, lokasi, bisa dihubungi, CV bisa diunduh | Identitas + niche satu baris + tombol CV di atas layar pertama; tanpa jargon yang tidak dijelaskan |
| Recruiter teknis / lead IT & infra | Bukti nyata: sertifikasi, angka pekerjaan lapangan, proyek yang jalan | Angka dari CV apa adanya (100+ titik CCTV, 20–40 kasus PC, MTCNA), proyek dengan tautan repo |
| Manajer yang membuka dari HP | Halaman cepat, tidak berantakan | Statis, ringan, responsif 360 px ke atas, terbaca tanpa JS; animasi mati bila `prefers-reduced-motion`; kanvas medan cair tidak diinisialisasi di layar <768 px (fallback gradien CSS) |

Tugas utama pembaca: memutuskan dalam hitungan detik apakah layak diwawancarai, lalu mengunduh CV atau menghubungi. Situs ini **bukan** produk; tidak ada pengguna yang perlu diajari. Nilai jualnya: bukti bahwa pemilik bisa menangani jaringan/infrastruktur **dan** menulis kode, sekaligus bukti bahwa ia bisa mengoperasikan server sendiri (situs ini di-host di homelabnya).

Batasan nyata: satu orang mengerjakan dan merawat; konten berbahasa Indonesia dan Inggris; server rumah bisa mati.

---

## 2. PRD ringkas

Perilaku yang diminta, bukan niat. L1 = wajib untuk rilis publik pertama. L2 = nilai jual, dikerjakan hanya kalau L1 sudah lulus gerbang angka.

| ID | Level | Fitur | Perilaku yang diharapkan |
|---|---|---|---|
| F-01 | L1 | Beranda | Nama, niche satu baris, lokasi "Makassar, Indonesia", ringkasan profil 2–3 kalimat, tautan CV dan proyek, kontak (email, GitHub) |
| F-02 | L1 | Halaman CV | Seluruh isi CV sebagai HTML: ringkasan, keahlian, pengalaman, proyek, sertifikasi, pendidikan, bahasa — plus tautan unduh PDF |
| F-03 | L1 | Halaman proyek | 6 kartu proyek terkurasi: judul, tahun, peran, 2–4 poin hasil, stack, tautan repo **publik** bila ada; chip filter per kategori (`data-f`, `data-tags`) |
| F-04 | L1 | Bilingual | Setiap halaman punya padanan penuh ID dan EN; default ID di `/`; pemilih bahasa berupa tautan biasa; halaman EN setara isi, bukan ringkasan |
| F-05 | L1 | Kontak | Email (`mailto:`) dan profil GitHub di beranda + footer semua halaman; tanpa form; tombol "Salin email" (dengan JS) |
| F-06 | L1 | Responsif, terbaca tanpa JS, animasi sebagai lapisan | Semua konten (teks CV, proyek, kontak, tautan) terbaca utuh dengan JavaScript dimatikan; tidak ada overflow horizontal 360–1920 px; animasi hanya berjalan bila JS aktif dan `prefers-reduced-motion` tidak `reduce`; library di-vendor lokal (v1.5: GSAP 3.15.1 core + ScrollTrigger + SplitText; shader WebGL ditulis sendiri, ADR-14) |
| F-07 | L1 | SEO dasar | `<title>` + meta description per halaman, atribut `lang`, `canonical` absolut, `hreflang` (`id`/`en`/`x-default`), Open Graph minimal, `robots.txt`, `sitemap.xml` (6 URL konten + `x-default`; halaman error tidak masuk) |
| F-08 | L1 — **diubah v1.4** | Aset lokal (dulu "Tanpa pihak ketiga") | Klausul lama "nol request ke domain luar saat dimuat" **tidak wajib sejak 24 Des 2026** (dicabut Sir; ADR-11). Implementasi r2-3+ tetap tanpa CDN runtime: semua library/aset dari origin sendiri (`assets/vendor/`, `assets/fonts/`). |
| F-09 | L2 | Bukti angka di beranda | Angka dari CV (100+ titik CCTV, 20–40 kasus PC, MTCNA) ditampilkan sebagai ringkasan terukur |
| F-10 | L2 | Studi kasus 2 proyek | Masalah → yang dikerjakan → hasil terukur (hanya angka yang ada di CV) |
| F-11 | L2 | Diagram jaringan homelab | Gambar SVG statis skema VM/host, sebagai bukti niche infra |
| F-12 | L2 | Print CSS CV | Ctrl+P halaman CV menghasilkan ≤ 2 halaman A4 yang tidak terpotong |
| F-13 | **L1 — diubah v1.5** | Halaman error HTTP — 6 kode | `403` `404` `410` `500` `502` `503` — **tetap 6 kode, satu templat**, desain r2-3+ (token, font, header, footer), dua bahasa dalam satu file (ID default tanpa JS), `noindex`, tautan pulih, aksen **traceroute 5 hop** yang bisa diputar ulang (`tombol Putar ulang`), tombol "Matikan efek" digantikan Putar ulang; nginx `error_page` memetakan tiap kode ke file-nya dengan status HTTP sesuai kode (terpasang 28 Des, `fcf8faa`); lewat edge Cloudflare Free, 502 dari origin pun diganti halaman Cloudflare (uji 28 Des: 16 B), dan 502/503 yang lahir di edge bukan halaman kita (ADR-13). |
| F-14 | **dicabut v1.4** | ~~Mode terang/gelap + toggle~~ | Dibatalkan keputusan K1 (2026-12-28): toggle 44×44, skrip pra-paint, `localStorage` dan setelan OS dilepas. Dicatat di ADR-10; diganti F-15. |
| F-15 | L1 — **diubah v1.5** | Tema **terang** TERANG CAIR+ | Satu palet gading + teal `#1F6F6B` + amber `#D79A3C` (`design.md` §1.1), `color-scheme: light`, tanpa toggle dan tanpa state tersimpan. Menggantikan F-15 v1.4 (tema gelap K1) — ADR-14. |
| F-16 | L1 — **baru v1.5** | Interaksi r2-3+ (**19** — #17 kursor cincin dicabut 28 Des 2026, `4d857d7`) | Daftar `desain-r2-plus.md` §2 (20 entri): medan cair + ripple, nama hero per huruf, magnet CTA, progress baca, scrollspy, View Transitions, count-up, filter chip, dialog proyek + deep-link, tilt kartu, keahlian→proyek, rail pengalaman, konsol, pratinjau PDF, command palette, salin email + toast, ~~kursor cincin~~ (dicabut Sir 28 Des 2026 — kursor bawaan browser), underline sweep, reveal, traceroute error. Semua punya fallback `prefers-reduced-motion`/ponsel dan atribut a11y. |
| F-17 | L1 — **baru v1.5** | Shader medan cair `#fl` | Satu kanvas WebGL penuh (`assets/js/fl.js`, 5.336 B) — fbm 4 oktat; `uP` scroll / beku per kode error, `uPtr` pointer, `uRip` klik. Hidup hanya ≥768 px, tanpa reduce, WebGL ada; selain itu `html.no-gl` + gradien CSS statis. |

**Peta halaman (12 file HTML L1):**

| Halaman ID | Halaman EN | Isi |
|---|---|---|
| `/` | `/en/` | Beranda (F-01, F-05, F-09, F-16, F-17) |
| `/cv/` | `/en/cv/` | CV HTML + unduh PDF (F-02, F-12) |
| `/proyek/` | `/en/projects/` | Proyek terkurasi + chip filter + dialog detail (F-03, F-10) |
| `403.html` `404.html` `410.html` `500.html` `502.html` `503.html` | (dua bahasa dalam satu file) | Halaman error (F-13) |

Aset bersama: `assets/css/site.css` (token r2-3+), `assets/js/site.js` (20 interaksi, 38.809 B), `assets/js/fl.js` (shader medan cair, 5.336 B), `assets/js/err.js` (traceroute error, 4.501 B), `assets/vendor/` (GSAP 3.15.1 core + ScrollTrigger + SplitText + lisensi), `assets/fonts/` (Space Grotesk variable + IBM Plex Mono 500 + 2 OFL, 37.192 B), `assets/cv/cv-dasril-2026-12.pdf`, `assets/sertifikat/` (6 PDF), `robots.txt`, `sitemap.xml`. Generator: `tools/gen.py` (12 HTML + sitemap dari satu sumber), `tools/build-vendor.sh` (esbuild, GSAP trio). Aset dirujuk dengan hash isi `?h=<8 hex pertama sha1>`.

**Positioning (boleh dipakai, penyuntingan akhir di kartu desain):**
- ID: "Teknisi jaringan & infrastruktur yang juga menulis kode."
- EN: "Network & infrastructure technician who also writes code."

**Aturan animasi (v1.5) — menggantikan aturan v1.4:**

- Animasi adalah **progressive enhancement**: konten utama ada di HTML pra-render dan terlihat penuh tanpa JS. Tidak boleh ada konten yang bergantung pada JS untuk muncul; aturan awal `opacity: 0` / `transform` hanya boleh berlaku di bawah `html.js` (atau kelas yang ditambahkan JS, mis. `.rv`).
- `prefers-reduced-motion: reduce` **mematikan** semua animasi dan transisi, di CSS (`@media`) **dan** di JS (`matchMedia`). Saat reduce: shader tidak diinisialisasi (`no-gl`), `#cur` `display:none`, rail skala penuh, count-up = angka final, semua elemen opacity 1.
- **Library** (v1.5, ADR-14): GSAP 3.15.1 (core + ScrollTrigger + SplitText) di-vendor lokal + bundle esbuild; **shader WebGL ditulis sendiri** (`fl.js`) — bukan Three.js. **Lenis 1.3.32 dan Three.js 0.188.0 dilepas.** Tanpa CDN runtime.
- Animasi yang diminta = spesifikasi r2-3+ `desain-r2-plus.md` §2 (20 butir). Animasi di luar itu masuk matriks `design.md` §1.4 dan lulus G-13/G-14 lebih dulu.
- Video autoplay/audio tetap bukan fitur.

**Aturan tema (v1.5) — terang saja (menggantikan aturan tema v1.4):**

- Satu palet terang: `--bg #F6F4EE`, `--surface #FBFAF6`, `--fg #14130E`, `--teal #1F6F6B`, `--amber #D79A3C`, `--accent-ink #F7F5EF`. `:root` memuat nilai terang; `<meta name="color-scheme" content="light">` + `color-scheme: light`.
- Tidak ada `data-theme`, tidak ada toggle, tidak ada `localStorage`, tidak ada skrip pra-paint. Keputusan mode ada di ADR-14 (terang sesuai desain r2-3 → dikunci).
- **Amber tidak pernah jadi warna teks di atas kertas** (kontras 2,23:1); ia hanya isian (titik hop gagal, teks `--fg` di atasnya 7,60:1) dan garis dekoratif. Satu-satunya permukaan gelap: konsol terminal (`.term`, `--fg` #14130E).
- Garis informasional memakai `--stroke`/`--rule-2`; garis dekoratif `--rule`.

**Tabel batasan lama (v1.5) — dicabut vs yang tetap dipegang implementasi:**

| Klausul lama | Status sejak 24 Des 2026 | Pelaku | Yang dilakukan implementasi r2-3+ |
|---|---|---|---|
| 0 request eksternal saat muat (F-08 lama) | **tidak wajib** (dicabut) | Sir, 24 Des 2026 | tetap 0 CDN: vendor lokal `assets/vendor/` + font lokal |
| Tanpa library / CDN (ADR-07 lama) | **tidak wajib** (dicabut) | idem | GSAP 3.15.1 core + ScrollTrigger + SplitText di-vendor; shader WebGL ditulis sendiri; Lenis + Three dilepas |
| Beranda ≤100 KB / tanpa build step (ADR-08 lama) | **tidak wajib** (dicabut); build step boleh | idem | esbuild untuk vendor GSAP (`tools/build-vendor.sh`); `tools/gen.py` |
| Tanpa foto | **tidak wajib** (dicabut) | idem | r2-3+ tidak memakai foto (keputusan desain r2-3; r2-1/r2-2 memakai foto) |
| `prefers-reduced-motion` wajib (kartu riset `t_8b1dcb17` menyebutnya dalam daftar yang dicabut) | ikut dicabut | idem | tetap dipasang sebagai keputusan implementasi (F-06, G-14) |

Sumber: kartu riset `t_8b1dcb17` ("BATASAN LAMA SUDAH DILEPAS ATAS PERINTAH SIR (24 Des 2026)") dan kartu desain `t_c1efbac8`; catatan "dicabut" di `riset-interaktif.md` v2. Pelaku keputusan: **Sir**. Pembaruan v1.5: `desain-r2-plus.md` §8 (daftar yang ditolak) + ADR-14.

**Kandidat proyek** (semua berstatus publik per `gh repo list`, 2026-12-22): `Code-Turnitin` (Detektor Kemiripan Kode, skripsi), `flask-email-app` (Aplikasi Email Berbasis Web), `Mclaren_F1_Flutter`, `f1-point`, `react-chess`, `wdc-prediction`, `Email`, `ReginaSouls`. Repo publik yang **tidak** layak tampil: `next-dashboard` (fork orang lain), satu repo yang namanya memuat NIM (NIM sengaja tidak ditulis di dokumen publik ini), `Portofolio` (template Create React App tanpa isi karya), dan dua repo berisi materi produk lain — bukan portofolio pribadi (tidak disebut namanya di sini; sebagian mengarah ke repo privat). Pilihan akhir 6 proyek: **Sir** (daftar di `design.md` §6) — v1.5: kartu ke-6 **Situs Portofolio** (`portfolio`), Hyundai MKS turun ke pengalaman kerja CV.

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
| Foto/avatar dulu | Belum ada foto berizin. Pemicu di §6. (Batasan "tanpa foto" sudah dicabut 24 Des 2026; r2-3+ tetap tidak memakainya — pilihan desain, ADR-14.) |
| Halaman LinkedIn | Sir memutuskan tidak memakai LinkedIn (2026-12-03). |
| Regenerasi PDF CV | PDF final sudah ada dan terverifikasi 1 halaman A4; PDF bahasa Inggris belum ada (pemicu di §6). |
| Halaman jualan jasa / penawaran | Tujuan situs ini lamaran kerja, bukan akuisisi klien. |
| ~~Library animasi pihak ketiga (GSAP, AOS, Lottie) dan video hero autoplay~~ | **Dicabut v1.4 untuk library** (ADR-11, ADR-12): GSAP/Lenis/Three dipakai, di-vendor lokal. Video hero autoplay tetap bukan fitur. |
| Mode tambahan (gelap, sepia, kontras tinggi, otomatis menurut jam) | v1.5: situs **terang saja** (F-15, ADR-14); setiap mode tambahan menggandakan uji kontras dan palet yang dirawat. Pemicu: permintaan pembaca atau alasan aksesibilitas. |
| Toggle terang/gelap | Dilepas v1.4 (ADR-10), dikunci v1.5 (ADR-14): satu palet gading, tanpa state tersimpan. |
| Kanvas 3D / objek / partikel / node di kanvas | Arah r2-3 adalah **satu medan**; objek mengubah rasa jadi "dunia 3D" (itu K1/r2-2) — `desain-r2-plus.md` §8. |
| Smooth scroll (Lenis) / pin ScrollTrigger | Pin menyita kendali scroll pembaca; Lenis bentrok dengan View Transitions dan RM — `desain-r2-plus.md` §8. |

---

## 4. Konten & data

**Tidak ada state yang dipersist.** Situs = himpunan file statis; state UI lain (bahasa error page, item palette) hanya di memori halaman. Tidak ada `localStorage`.

Sumber kebenaran tiap fakta:

| Fakta | Sumber | Aturan |
|---|---|---|
| Identitas, pengalaman, sertifikasi, pendidikan, bahasa, IPK | `cv-dasril-2026-12.md` | Disalin apa adanya; angka tidak dibulatkan/diperbesar |
| Proyek yang tampil | `gh repo list LIinz27` + kurasi Sir | Hanya repo publik; tautan dicek 200; 6 kartu (design.md §6) — v1.5: ke-6 Situs Portofolio (`portfolio`) |
| Kontak | CV (email, GitHub) | Nomor HP tidak wajib di situs |

Bentuk entri proyek (ditulis sebagai teks di HTML; bentuk ini dipakai kalau nanti ada generator):

```
{ nama, tahun, peran, ringkas_id, ringkas_en, poin[2..4], stack[], repo_url (publik) | null, demo_url | null }
```

Atribut HTML proyek: `data-slug` (kedaiin, pc-monitor, sceatt, race-engineer, code-turnitin, portfolio) + `data-tags` (kategori chip: `app` `infra` `web` `tool`; satu proyek bisa 2 tag).

---

## 5. ADR

Ringkas: ADR-01 statis tanpa framework · ADR-02 homelab VM101 + Cloudflare Tunnel · ADR-03 dua halaman per bahasa · ADR-04 proyek dikurasi manual · ADR-05 CV HTML + PDF statis · ADR-06 alamat publik menunggu domain tetap · ADR-07 animasi tanpa library (JS vanilla — **digantikan ADR-11/12**) · ADR-08 tetap statis tanpa build step (**digantikan ADR-12**) · ADR-09 dua mode dengan token semantik + toggle (**digantikan ADR-10**) · ADR-10 K1 KONSTELASI HOP dipilih, mode gelap saja (**digantikan ADR-14**) · ADR-11 pencabutan batasan lama (24 Des 2026) · ADR-12 vendor library + build step esbuild (**sebagian dicatat ADR-14**: Lenis + Three dilepas; GSAP + build step tetap) · ADR-13 halaman error via nginx `error_page` + batas Cloudflare Free · **ADR-14 r2-3+ TERANG CAIR+ dipilih, terang saja — menggantikan ADR-10**. Uraian lengkap: [`adr.md`](adr.md).

---

## 6. Backlog + pemicu

| Item | Alasan ditunda | Pemicu dikerjakan |
|---|---|---|
| Halaman error 502/503 dari edge Cloudflare | Paket Free tidak bisa mengganti halaman error edge (ADR-13) | Sir menaikkan paket Cloudflare, atau ada keluhan pembaca |
| ~~`nginx error_page` 6 kode~~ | **Selesai 2026-12-28** — bumi `t_54af6583` commit `fcf8faa`; terpasang utuh di r2-3+ | — |
| Foto profil di situs | r2-3+ tidak memakai foto (pilihan desain; r2-1/r2-2 memakai) | Sir minta; file `profil-2026-12.jpeg` ada di vault |
| PDF CV bahasa Inggris | PDF sekarang hanya Indonesia | Ada lamaran berbahasa Inggris yang minta berkas |
| Rename `Code-Turnitin` → nama netral, lalu tautkan | URL memuat merek pihak lain | Sir setuju rename |
| Studi kasus per proyek | 3 halaman cukup untuk rilis pertama | ≥ 2 perekrut minta detail, atau ≥ 3 lowongan minta portofolio detail |
| Blog | Tidak ada isi | ≥ 2 artikel siap tayang dan ada alasan menulis |
| Analytics self-hosted (Umami/GoatCounter di homelab) | Tidak ada pertanyaan yang perlu dijawab | Ada kebutuhan berulang tahu jumlah pengunjung |
| Form kontak ber-backend | `mailto:` cukup | Terbukti email tidak sampai (bounce) ≥ 2× atau diminta perekrut |
| Mirror ke Cloudflare Pages | Homelab cukup andal selama belum terbukti sebaliknya | Homelab mati > 24 jam dua kali dalam 30 hari |
| Generator konten kecil (satu sumber → dua bahasa) | **Sudah ada:** `tools/gen.py` | — |
| Print CSS CV | L2 | Perekrut minta versi cetak |
| Animasi/library di luar yang di-vendor (Lottie, Motion, shader baru) | Set r2-3+ sudah 20 interaksi; tiap tambahan menambah berat & permukaan uji | Sir minta setelah audit, dan G-09/G-13/G-14 masih lulus |
| Arsipkan repo lama `Portofolio` | Jangan disentuh tanpa izin; masih publik | Situs baru live dan Sir setuju diarsipkan |
| Domain tetap + named tunnel Cloudflare | **Selesai** — `dasril.my.id` aktif 2026-12-23 | — |
| Mode gelap | Tidak ada (terang saja, ADR-14) | Sir minta → ADR baru |

---

## 7. Gerbang angka

Diukur di mesin build (VM103) atau lewat tunnel, bukan diklaim dari ingatan. Ambang harus dipenuhi semua sebelum `LULUS`.

| # | Gerbang | Cara ukur | Ambang |
|---|---|---|---|
| G-01 | Paritas bahasa | Hitung `<section>`, tautan nav, dan kartu proyek di tiap pasangan halaman | Selisih = 0 untuk semua 3 pasang |
| G-02 | **Aset lokal (v1.5)** | `grep` semua `<script src>` / `<link rel=stylesheet>` di 12 HTML | 0 URL `http(s)` eksternal (dulu "0 origin selain situs" — dicabut 24 Des, ADR-11; implementasi r2-3+ tetap lokal: 3 GSAP + 2 font) |
| G-03 | Terbaca tanpa JS | Browser dengan JS dimatikan: semua teks CV/proyek/kontak ada; pemilih bahasa tetap berfungsi | 100% teks ada, 0 tautan rusak |
| G-04 | Tanpa overflow horizontal | `document.documentElement.scrollWidth === window.innerWidth` di 360, 390, 768, 1024, 1280, 1920 px | Lulus di 6 lebar |
| G-05 | Kontras (mode terang) | Ukur pasangan warna teks/latar yang benar-benar dipakai | Teks normal ≥ 4.5:1; teks besar ≥ 3:1 |
| G-06 | Target tap | Ukur elemen interaktif terkecil (di 390 px) | Semua ≥ 44×44 px |
| G-07 | Tautan keluar hidup | `curl -o /dev/null -w '%{http_code}'` untuk setiap URL di HTML | Semua 200; 0 tautan ke repo privat |
| G-08 | Angka CV jujur | Ekstrak semua angka dari halaman CV, bandingkan dengan `cv-dasril-2026-12.md` | Setiap angka ada di sumber; 0 angka baru. Wajib hadir: 100+, 20–40, 97, 10 ms, 3.61, 66/100, 2602NA6309 |
| G-09 | Berat halaman beranda | Jumlah transfer HTML+CSS+JS+gambar (gzip), di 1440 dan 390 | ≤ 250 KB target rilis; batas keras ≤ 400 KB |
| G-10 | Lighthouse mobile (Chrome headless, 3× median) | Performance / Accessibility / Best Practices / SEO | Semua ≥ 95 |
| G-11 | Hidup dari luar | `curl -sI https://dasril.my.id/` setelah deploy | HTTP 200, `content-type: text/html`, TLS valid, 6 halaman 200 |
| G-12 | Print CV | Cetak `/cv/` ke A4 | ≤ 2 halaman, tidak ada teks terpotong |
| G-13 | Animasi mati tanpa JS | Muat halaman dengan JavaScript dimatikan: hitung elemen yang opacity < 1 atau ter-transform (`.rv`, `.ch`, `.wi`) | 0 elemen tersembunyi/terpotong; `html.js` tidak ada; 100% teks G-03 tetap ada |
| G-14 | `prefers-reduced-motion: reduce` | Emulasi media di Chromium headless; `getComputedStyle` semua elemen ber-animasi; periksa blok `@media (prefers-reduced-motion: reduce)` ada di CSS; kanvas tidak diinisialisasi | 0 animasi aktif, 0 transisi > 0s, 0 elemen opacity < 1; shader `no-gl` + gradien CSS; rail penuh (dulu juga `#cur` `display:none` — kursor cincin dicabut 28 Des 2026) |
| G-15 | Kontras mode terang tunggal (v1.5) | Ulangi G-05 + elemen grafis di 1440 dan 390 px, JS aktif dan tanpa JS | 0 elemen teks < 4.5:1 (3:1 teks besar); 0 elemen grafis < 3:1; amber tidak dipakai sebagai warna teks di atas kertas |
| G-16 | Halaman error 6 kode (v1.5) | `curl -sI` tiap kode lewat nginx (atau path uji); cek file ada, `noindex`, status HTTP sesuai kode, tautan pulih, traceroute 5 hop + tombol Putar ulang | 403/404/410/500/502/503 ada; 404 mengembalikan 404 (bukan 200); 0 tautan rusak; tanpa JS tetap terbaca; 5 `<button class="hop">` per bahasa |
| G-17 | Kanvas medan cair hanya ≥768 px (v1.5) | Viewport 390 & emulasi reduced-motion: periksa apakah `fl.js` menginisialisasi WebGL / `html.no-gl` / `canvas` terlihat | `no-gl` di <768 px & reduced-motion; `#fl` `display:none`; gradien CSS tampil; 0 konteks WebGL dibuat |
| G-18 | Interaksi r2-3+ (v1.5) | Uji fungsional minimal: palette (Ctrl K, Esc, 25 item), dialog proyek + deep-link + focus trap, filter chip 5 + hitungan, salin email + toast `aria-live`, traceroute replay | Semua jalan tanpa console error; fokus kembali ke pemicu; Esc menutup |

**Catatan G-09 (v1.5).** Ukur browser (audit `t_550c430b`, 2026-12-28, edge brotli): **`/` 1440×900 = 122.823 B · 390×844 = 122.876 B** (12 request, decoded 254.833 B); `/proyek/` 1440 = 121.074 B — di bawah target 250 KB. Hitungan dari berkas (gzip-9): HTML 5.070 + CSS 6.833 + JS 65.295 + font 37.192 = ±114.390 B; selisih ke angka browser = header + brotli per-berkas + 2 request suntikan Cloudflare (beacon RUM). Halaman error: CSS 6.833 + `fl.js` 2.322 + `err.js` 1.608 + font 37.192 + HTML 1.847 ≈ 49,8 KB (hitungan). K1 v1.4 tercatat ±267 KB; r2-3+ menurunkannya karena Three.js (138,3 KB) + Lenis dilepas. Catatan audit C8: `fl.js` tetap diunduh di 390 walau shader tidak diinisialisasi.

**Catatan G-15 (v1.5).** Terang saja (ADR-14). Audit `t_550c430b` §5 (dihitung dari token, WCAG 2.x): `--fg`/`--bg` 16,91 · `--fg`/`--surface` 17,81 · `--fg-2` 10,65 / 11,22 · `--muted` 6,64 / 6,99 · `--teal` 5,39 / 5,67 · `--teal-ink` 11,22 / 11,82 · `--accent-ink`/`--teal` 5,43 · `--fg`/`--amber` 7,60 · `--lt` 16,15 · `--teal-on-dark` 11,65 · `--amber-hi` 11,76. **Gagal (B2):** `.prj-link:hover{color:var(--amber)}` → `#D79A3C` di `#F6F4EE` = **2,23:1** — amber jadi warna teks di atas kertas, melanggar aturan desain §1.1. Catatan C6: `.prj.dim{opacity:.32}` → 1,80:1, transien saat hover keahlian, sesuai desain. **Status akhir (audit ulang `t_80f29b59`, 28 Des 2026): LULUS** — fix `2ced028`: hover `.prj-link` `--teal-ink` = **11,22:1**; C6 `.prj.dim` .93 = terendah 4,69:1, lalu U-2 `1191826`: `.prj.dim` .72 + token naik = terendah **4,73:1**.

**Catatan G-06 — target tap (v1.5) — status akhir 28 Des 2026: LULUS.** Riwayat: audit `t_550c430b` §5 (rect nyata) **GAGAL — B1** — di 390 px yang < 44×44: `/` 34/49 · `/en/` 34/49 · `/proyek/` 19/22 · `/en/projects/` 19/22 · `/cv/` 16/29 · `/en/cv/` 16/29 · 404 3/14; 1440 beranda 39/55 (`.brand` 137×26, `.prj-link` 171×23, `.mail` 283×27, `.chip` 94×40, `.skl` 131×42, `.tcmd` 66×36, `.pal-in input` 32, dst.; CSS r2-3+ membuang `min-height:44px` K1). Fix `2ced028` (`t_b6ae521e`): semua target ≥44×44. Audit ulang `t_80f29b59` (`docs/audit-r2-k1-ulang.md`, 28 Des 2026, putusan **LULUS DENGAN CATATAN**, 0 bloker, 2 catatan) mengukur **0 elemen < 44×44** di 390 & 1440: 390 `/` 0/48 · `/en/` 0/48 · `/proyek/` 0/21 · `/en/projects/` 0/21 · `/cv/` 0/28 · `/en/cv/` 0/28 · 404 0/13; 1440 0/54 · 0/54 · 0/27 · 0/27 · 0/34 · 0/34 · 0/19; overlay palette 75–81 el & dialog 52–58 el: 0 kecil. Catatan **U-1** (`.skl` kotak 46 px bertumpuk 18 px → area efektif 28 px, pitch 28 px, 5 pasang per halaman ber-skil) ditutup `1191826` (`t_37894c78`): `.skill-list` gap 4 px + baris `min-height:44px` → tinggi `.skl` 44 px, pitch 48 px, 0 tumpang tindih, `elementFromPoint` 288/288 kena tombol sendiri. **Status akhir: LULUS** — rect 0 di bawah 44×44 dan area efektif tidak lagi bertumpuk.

**Hasil gerbang di audit `t_550c430b` (2026-12-28):** G-04 lulus (6 lebar), G-09 lulus (122.823 B), G-13 lulus (tanpa JS terbaca, 0 elemen tersembunyi), G-14 lulus (RM), G-16 lulus statis + 404/403 live (410/500/502/503 hanya statis — C7), G-17 lulus (`no-gl` di 390 & RM), G-18 19/20 (+1 sebagian, C1); G-02 dihitung karta dari HTML live: 0 `<script src>`/`<link rel=stylesheet>` eksternal. **G-06 gagal (B1)**; **G-15 gagal di satu titik (B2)**. Semua gerbang belum `LULUS` sampai dua bloker ditutup.

**Penutupan (28 Des 2026, audit ulang `t_80f29b59`, `docs/audit-r2-k1-ulang.md`):** fix `2ced028` → **LULUS DENGAN CATATAN** (0 bloker, 2 catatan U-1/U-2): B1 **0 elemen <44×44**, B2 hover `.prj-link` **11,22:1**, C1/C2/C5/C6/C8 tertutup; U-1/U-2 ditutup `1191826`; kursor cincin #17 dicabut `4d857d7` atas perintah Sir. **G-06 LULUS, G-15 LULUS.** Belum diuji ulang: C3 (cache URL tanpa `?h=`), C4 (PDF Prokerna dikompres), C7 (410/500/502/503 hanya statis).

Gerbang L2 (F-09..F-12) hanya diukur kalau fiturnya dikerjakan; tidak boleh menurunkan ambang G-01..G-18.

---

## 8. Status jujur

| Hal | Status per 2026-12-28 |
|---|---|
| Repo `LIinz27/portfolio` | `main` per 28 Des memuat r2-3+ TERANG CAIR+ (`5b4b2b2` redesign + `dadb067` + `84e6ffc` + `47bbc11`), fix audit (`2ced028` + `1191826` U-1/U-2), pencabutan kursor #17 (`4d857d7`), + dokumen v1.5 ini; sebelumnya K1 (`83597c0`, `2afd13c`, `3ee5caf`) kini jadi sejarah; `fcf8faa` (nginx `error_page`), `099c353` (`tools/` + `docs/` tidak disajikan) |
| `docs/` | `design.md` **v4 (TERANG CAIR+)**; `spec.md` **v1.5**; `adr.md` **v1.5** (ADR-14 baru); `audit-r2-k1.md` + `audit-r2-k1-ulang.md` (laporan audit; ada di `docs/` VM103, belum di-commit); `desain-r2-plus.md` v1; `desain-r2.md` v1; `riset-r2.md`; `mockup/r2-3-plus.html` + `-error.html`; dokumen K1 (`desain-interaktif.md`, `riset-interaktif.md`, audit K1) arsip sejarah |
| Kode situs | 6 halaman utama + 6 halaman error; tema terang saja; GSAP trio vendor lokal (`assets/vendor/`); shader `assets/js/fl.js` (WebGL mentah); `assets/js/err.js`; generator `tools/gen.py`; build vendor `tools/build-vendor.sh` |
| Yang belum lulus | **Tidak ada bloker per 28 Des 2026**: audit ulang `t_80f29b59` **LULUS DENGAN CATATAN** (0 bloker); U-1/U-2 ditutup `1191826`. G-04, G-06, G-09, G-13, G-14, G-15, G-16 (statis + 404/403 live), G-17, G-18 lulus di audit/audit ulang. Sisa catatan: C3 (cache URL tanpa `?h=`), C4 (PDF Prokerna dikompres), C7 (410/500/502/503 hanya statis), U-3 info (`fl.js` loader tanpa `onerror`) |
| Audit | **Awal: TOLAK — 2 bloker, 8 catatan** (audit sela `t_550c430b`, 2026-12-28, laporan `docs/audit-r2-k1.md`): **B1** target sentuh <44×44 (G-06), **B2** kontras hover `.prj-link` 2,23:1; catatan C1–C8. **Audit ulang: LULUS DENGAN CATATAN — 0 bloker, 2 catatan** (sela, `t_80f29b59`, 28 Des 2026, `docs/audit-r2-k1-ulang.md`, atas fix `2ced028`): B1 **0 elemen <44×44** (390 & 1440, 6 halaman + 404 + overlay), B2 **11,22:1**, C1/C2/C5/C6/C8 tertutup; catatan U-1 (`.skl` bertumpuk 18 px, area efektif 28 px) & U-2 (`.prj.dim` .93 tak terlihat) → ditutup `1191826`; U-3 info. Kursor #17 dicabut `4d857d7` atas perintah Sir 28 Des 2026 |
| nginx `error_page` 6 kode | Terpasang 2026-12-28 (`t_54af6583` bumi, commit `fcf8faa`): `error_page` 6 kode → file `internal` + header keamanan + `X-Robots-Tag: noindex`. Uji lokal (28 Des, sebelum r2-3+): status sesuai kode; edge: 403/410/500/503/404 lolos, **502 dari origin diganti halaman Cloudflare (16 B)** — batas Free. Uji ulang di audit r2-3+ |
| CV | Angka CV tidak diubah v1.5; PDF `assets/cv/cv-dasril-2026-12.pdf` 71.039 B (200) |
| VM101 app-server | nginx menyajikan situs; `cloudflared` tunnel aktif untuk `dasril.my.id` |
| Domain | `dasril.my.id` aktif |
| Foto | Tidak dipakai di r2-3+ (sejak r2-3); file `profil-2026-12.jpeg` ada di vault |
| Repo privat | 8 dari 22 repo di akun; tidak ditampilkan dan tidak disebut namanya di dokumen publik ini |

Kartu terkait: `t_70fd6e15` (init repo) · `t_ca658ba8` (desain v1, ditolak) · `t_28d2d6fb` (redesign premium, P4) · `t_20d9b960` (spec+ADR v1.2) · `t_b71c62f8` (mockup P5) · `t_985415aa` (spec+ADR v1.3) · `t_8b1dcb17` (riset interaktif v2) · `t_c1efbac8` (3 kandidat K + mockup) · `t_e761c8c2` (implementasi K1) · `t_54af6583` (nginx error_page) · `t_8f0b0aec` (audit K1) · `t_7ec1c1a6` (dokumen v1.4) · `t_53742e64` (fix B1/C3/C5) · `t_1aa908db` (audit ulang K1) · `t_0457cd86` (deploy N1) · `t_e9e31b0e` (dokumen K1 v1.4) · `t_63f204bb` (riset putaran 2) · `t_9d3ec482` (3 kandidat r2) · `t_19551498` (r2-3+ 20 interaksi) · `t_5629c306` (implementasi r2-3+) · `t_550c430b` (audit r2-3+) · `t_8077826e` (dokumen v1.5 ini) · `t_b6ae521e` (fix audit r2-3+, `2ced028`) · `t_80f29b59` (audit ulang r2-3+, LULUS DENGAN CATATAN) · `t_37894c78` (U-1/U-2, `1191826`) · `t_ebcbbfa1` (cabut kursor #17, `4d857d7`) · `t_2016b7df` (revisi dokumen pasca-audit ini).
