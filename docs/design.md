# Design — Situs Portofolio Muhammad Dasril Asdar

| | |
|---|---|
| Versi | **v5 — 2026-12-30 (KALIBER · r5-3)**. Menggantikan v4 (TERANG CAIR+ · r2-3+) — ringkasannya di §8. |
| Penulis | karta (`t_ad1da3b5`). Desain: rupa — r5-3 KALIBER (`t_4a90c876`, `docs/desain-r5-3.md`); riset putaran 5: nara (`t_d29e8c9e`, `docs/riset-r5.md`); implementasi: `5a8eec0` (kartu `t_f420374d`); perbaikan audit: `1145196` (`t_ef57d174`). |
| Sumber kebenaran isi | `docs/spec.md` (v1.6), `docs/adr.md` (v1.6), CV vault privat (`Projects/karier/cv/cv-dasril-2026-12.md`) — **angka CV tidak diubah**. |
| Detail penuh r5-3 | [`desain-r5-3.md`](desain-r5-3.md): §2 peta permukaan · §3 token + kontras dari hex · §4 inventaris animasi · §5 21 komponen interaktif · §7 library · §8 byte · §9 bukti ukur. |
| Status | **KALIBER (r5-3) live di dasril.my.id** sejak 2026-12-30 (`5a8eec0` + `ca853e3`, perbaikan `1145196`). Gelap saja. Menggantikan r2-3+ TERANG CAIR+ (ADR-15). |
| Mockup & shot | `docs/mockup/r5-3.html` · `docs/mockup/r5-3-error.html` (sumber `docs/mockup/r5-3-src/`) · 21 PNG `docs/mockup/shots/r5-3-*.png` |
| Audit | sela (`t_24a3a41a`, 2026-12-30, `docs/audit-r5-kaliber.md`): **LULUS DENGAN CATATAN — 0 P0, 1 P1, 4 P2**. P1 + P2 script dobel ditutup `1145196` (`t_ef57d174`); P2-2 beacon RUM Cloudflare, P2-3 cache edge `site.js`/`site.css`, P2-4 4 baris `docs/adr.md` ditutup di dokumen (`t_ad1da3b5`). |

## 0. Brief, 8 baris (2026-12-30)

1. Pembaca: perekrut HRD (10–30 dtk: nama, posisi, lokasi, unduh CV) dan lead IT/infra (butuh bukti: sertifikasi, angka lapangan, proyek).
2. Nilai jual: teknisi jaringan & infrastruktur bersertifikat MTCNA yang juga menulis kode — ditampilkan sebagai **movement jam mekanis** yang tidak berhenti, bukan halaman kartu generik.
3. Isi dari CV apa adanya: 100+ titik CCTV, 20–40 kasus PC, IPK 3.61, MTCNA 2602NA6309; 6 proyek; angka tidak dibulatkan, tidak ada metrik karangan.
4. Dua bahasa ID/EN sebagai dua halaman statis per bahasa (ADR-03), default ID — bukan toggle JS.
5. Tema: **gelap saja** — obsidian `#0A0A0C` + champagne `#D4BC8B` + ruby `#B4253B` (ADR-15). Tidak ada toggle, tidak ada mode terang.
6. Arahan Sir (2026-12-30): dari tiga kandidat (r4 KONSOL SHIFT, r5-2 PETA PELAYARAN, r5-3 KALIBER) dipilih **r5-3 KALIBER**. Kandidat lain ditandai *kandidat tidak terpilih*.
7. Konten terbaca penuh tanpa JS (HTML pra-render); gerak hanya lapisan; fallback `prefers-reduced-motion`, ponsel, dan tanpa-WebGL tidak berlaku lagi karena **tidak ada WebGL sama sekali**.
8. **0 library JS** — vanilla + rAF + SVG + CSS; tanpa CDN, tanpa build step.

## 1. Arah visual — KALIBER

**Arah (satu kalimat, `desain-r5-3.md` §1):** situs adalah **movement (kaliber) jam mekanis** `CAL. DSR-01` (fiktif) yang berjalan 24/7 — hero = dial dengan detik nyata, 4 angka CV = 4 subdial, pengalaman = 2 jembatan terangkat (exploded movement), keahlian = 4 roda gigi dengan 19 rubis, proyek = 6 komplikasi, sertifikat = piagam bernomor seri, kontak = kartu registrasi + remontoir, dan 403–503 = **CALIBRE NOT FOUND**.

- Nama kaliber `CAL. DSR-01` **fiktif** (dinyatakan di footer); hanya istilah horologi generik; tanpa segel/poinçon/`Swiss Made`/nomor seri karangan.
- Objek murni **vektor 2D** (SVG) + CSS; 0 WebGL, 0 kanvas 3D, 0 foto.

### 1.1 Token warna (sumber: `assets/css/kaliber.css` `:root`)

| Token | Nilai | Dipakai |
|---|---|---|
| `--bg` / `--bg2` / `--panel` / `--panel-2` / `--plate` / `--dial` | `#0A0A0C` / `#0E0E12` / `#131317` / `#1A1A20` / `#1E1E24` / `#0D0D11` | latar (obsidian), seksi alternatif, kartu/dialog/palette, hover, pelat grafit, cakram dial |
| `--fg` / `--silver` / `--muted` / `--steel` | `#ECEAE4` / `#C9CBD1` / `#8E9199` / `#7E828B` | teks utama (ivory) / isi sekunder / label kecil / label paling redup — `--steel` **dilarang di `--plate`** (4,31) dan `--panel-2` (4,50 tipis) |
| `--champagne` / `--champagne-2` / `--gold-dim` | `#D4BC8B` / `#B99B5E` / `#8A7448` | aksen teks utama, CTA, tautan, fokus / aksen sekunder, nomor seksi / garis-ornamen saja |
| `--ruby` / `--ruby-ink` | `#B4253B` / `#DE6A7E` | **isi saja** (rubis, titik, penanda macet — 3,08 di bg); teks status/peringatan pakai `--ruby-ink` |
| `--cta-bg` / `--cta-fg` | `#D4BC8B` / `#0A0A0C` | tombol primer (hover `#E7D5A9`) |
| `--hairline` / `--edge` / `--line` | `#2A2A31` / `#6E6A60` / `rgba(212,188,139,.16)` | garis dekoratif 1 px / border kontrol (≥3:1) / hairline emas dekoratif |

- **Kontras teks terendah yang dipakai: 4,81:1** (`--steel` di `--panel`, blok `SÉRIE —` kartu sertifikat); 0 simpul teks < 4,5:1 (audit `aaac491` §3). Tabel lengkap: `desain-r5-3.md` §3.1.
- `--ruby` dan `--gold-dim` tidak pernah jadi warna teks isi; state `is-dim` menurunkan teks ke `--muted` (6,11:1), **tanpa `opacity`** (opacity pernah menembus 4,5:1 — desain-r5-3 §10 #8).

### 1.2 Tipografi (OFL, self-host)

| Keluarga | Berkas (`assets/fonts/`, SIL OFL 1.1) | Peran |
|---|---|---|
| **Bodoni Moda** 400/600 | 14.528 + 14.952 B | display: H1 (66,6→42,9 px), H2 40, nomor seksi 56, angka subdial 34 |
| **Bodoni Moda SC** 400 | 17.092 B | label terukir, nav, nama komplikasi/grup |
| **JetBrains Mono** 400 | 21.168 B | serial, spec, ketik, nomor — semua angka `tabular-nums` |
| **Geist** 400/500 | 12.956 + 13.296 B | paragraf 15,5–17,5 px, tombol, tabel |

Total 6 woff2 = 93.992 B + 4 lisensi `OFL-*.txt`; `@font-face` 6, `font-display: swap`, 3 preload di `<head>`; `font-synthesis: none`.

### 1.3 Tema: gelap saja (dark-only)

`<meta name="color-scheme" content="dark">` + `color-scheme: dark`; tidak ada toggle, tidak ada `data-theme`, tidak ada skrip pra-paint, tidak ada `localStorage`. Penambahan mode terang = ADR baru (ADR-15).

## 2. 21 interaksi (ringkas — perilaku & bukti ukur di `desain-r5-3.md` §5)

| # | Komponen | Inti |
|---|---|---|
| 1 | Nav 3 view | Beranda/Proyek/CV — tukar view + veil 340 ms; dengan JS URL asli di-`pushState`, tanpa JS = tautan biasa `/proyek/`, `/cv/` |
| 2 | Ganti bahasa ID/EN | `html[lang]` + `<title>` + aria-label + status ikut; tanpa JS = tautan ke `/en/…` |
| 3 | **Mahkota** (wind) | seret naik/turun → gulir (inersia ×0,92/frame), keyboard ↑↓ 10% / Home / End; memutar mahkota + `RÉS n%` |
| 4 | Rail gear train (≥1280 px) | 3 roda gigi berputar sebanding rasio saat gulir |
| 5 | Tombol wind (§07) | `Putar +10%` / `Ke akhir` / `Ke atas` (jalur sentuh & RM) |
| 6 | Command palette | `Ctrl/Cmd+K` / `/` / tombol Cari — 42 entri, combobox+listbox, `<mark>`, focus trap, latar `inert` |
| 7 | Loupe | hover kartu komplikasi → lingkaran 236 px mengejar kursor (pointer halus) |
| 8 | Kartu komplikasi | `Lembar →` / judul tabel → dialog; `repo ↗` tautan asli `target=_blank` |
| 9 | Dialog proyek | `role=dialog aria-modal`, focus trap, Esc, deep-link `#proyek-<slug>`, `Salin tautan` + toast |
| 10 | Dialog sertifikat | iframe PDF + tab berkas (Oracle 2 PDF, `role=tablist`), `Unduh PDF`, Esc |
| 11 | Tautan PDF (6 + 6 di CV) | `<a href>` asli ke `assets/sertifikat/*.pdf`; di beranda klik → dialog |
| 12 | Filter kategori (5) | Beranda + Proyek tersinkron, `aria-pressed`, status `aria-live`, reset chip keahlian |
| 13 | Chip keahlian (19) | sorot rubis + komplikasi terkait + jembatan; redupkan sisanya; status |
| 14 | Roda gigi §03 (hover) | judul grup menyala |
| 15 | Salin email | `navigator.clipboard` + fallback `execCommand`, toast `aria-live` 4,2 s |
| 16 | Salin tautan (dialog) | `[data-copy]` + toast |
| 17 | Tabel spec view Proyek | 6 baris, filter, klik baris → dialog |
| 18 | Chip kode error (6) | klik → kode, judul, posisi jarum, `ERR nnn`, `?code=` |
| 19 | Putar ulang mesin | ulang animasi error 1.150 ms (mahkota 150°, 4 beat, macet) |
| 20 | Kembali ke beranda | tautan asli di brand & CTA error |
| 21 | Skip link + `#s-*` | "Lewati ke isi", anchor nyata `scroll-margin-top:76px` |

Semua kontrol `<button>`/`<a href>` asli; `:focus-visible` 2 px champagne (offset 3 px); target terukur **0 elemen < 44 px** di 1280 & 390 (audit `aaac491` §3). Gerak besar khas mekanisme (escapement sinkron WITA 4 Hz / 28 800 A/h, gear train, mahkota berinersia, exploded movement): `desain-r5-3.md` §4.

## 3. Halaman error — CALIBRE NOT FOUND (403–503)

- 6 file statis di path akar: `403.html` `404.html` `410.html` `500.html` `502.html` `503.html` (dibuat `tools/gen.py`), satu templat: dial **berhenti** + escape wheel macet di ring ruby putus-putus, `<h1>` satu kalimat, chip 6 kode, tombol **Putar ulang mesin**, `meta robots noindex`, `x-robots-tag: noindex`.
- Dua bahasa dalam satu file (ID default tanpa JS); `?code=<kode>` menguji 6 kode di peramban; akses langsung `/<kode>.html` = 404 (`internal` di nginx).

| Kode | Judul ID | Beat macet |
|---|---|---|
| 403 | Kaca terkunci. | 02 · `rotate(42)` |
| 404 | Kaliber tidak ditemukan. | 00 · `rotate(0)` |
| 410 | Kaliber ditarik dari katalog. | 03 · `rotate(180)` |
| 500 | Roda keseimbangan pecah. | 04 · `rotate(90)` |
| 502 | Jembatan tidak menjawab. | 05 · `rotate(270)` |
| 503 | Mainspring kendor. | 06 · `rotate(312)` |

- nginx `error_page` 6 kode (ADR-13) tidak berubah; batas Cloudflare Free tetap: 502/503 yang lahir di edge (dan 502 dari origin) diganti halaman Cloudflare.
- `assets/js/kaliber-err.js` dimuat **1×** per halaman error (sebelumnya 2× di `ca853e3`; ditutup `1145196`).

## 4. Yang dibangun (`5a8eec0` + `1145196`)

Sumber kebenaran: `tools/gen.py` (menulis ulang 6 halaman + 6 error; `sitemap.xml` berkas statis terpisah) + `assets/css/kaliber.css` + `assets/js/kaliber.js` + `assets/js/kaliber-err.js` + `assets/fonts/`. **Jangan sunting HTML hasil generate.**

| Berkas | mentah | `gzip -9` |
|---|---|---|
| `index.html` (ID) — terbesar dari 6 halaman | 135.121 B | 28.146 B |
| `en/`, `proyek/`, `en/projects/`, `cv/`, `en/cv/` | 135.160 · 135.126 · 135.165 · 134.914 · 134.939 B | — |
| `403`–`503.html` (6 file) | 18.438–18.485 B | 4.370 B (404) |
| `assets/css/kaliber.css` | 45.343 B | 9.666 B |
| `assets/js/kaliber.js` | 38.031 B | 10.770 B |
| `assets/js/kaliber-err.js` | 6.681 B | 2.241 B |
| `assets/fonts/` 6 woff2 (+ 4 `OFL-*.txt`) | 93.992 B | (sudah terkompresi) |

- **Beranda** (hitungan berkas): 312.487 B mentah / **142.574 B setara-gzip** vs anggaran §8 desain 338.645 / 143.708 → di bawah. Audit `aaac491` §4 (sebelum `1145196`): 312.319 / 142.637.
- **Error** (404): 164.501 B / **110.269 B** vs §8 194.876 / 112.400 → di bawah. Audit: 164.568 / 110.263.
- **0 library JS**: tidak ada `assets/vendor/`, tidak ada `node_modules`; tidak ada `fetch`/`XMLHttpRequest`/`sendBeacon`; tidak ada URL jaringan yang dimuat dari CSS/JS (satu literal `'https://'` di `kaliber.js` hanya argumen `String.replace` untuk menampilkan nama repo tanpa skema); grep `gsap|scrolltrigger|lenis|three|webgl` di 12 HTML = **0** (dicek `t_ef57d174` dan ulang 2026-12-30).
- Hash-bust: `kaliber.css?h=28699a04`, `kaliber.js?h=9d893a05`, `kaliber-err.js?h=13488636` (8 hex pertama sha1 berkas).

## 5. Fallback: reduced-motion, ponsel, tanpa JS

- **Tanpa JS**: semua teks, 6 kartu proyek, 7 tautan PDF, 6 PDF sertifikat ada di HTML; `html.js` guard — kelas gerak hanya hidup kalau JS jalan; tanpa JS = tautan halaman asli.
- **`prefers-reduced-motion: reduce`**: semua animation/transition `none`; veil/loupe/rail `display:none`; jam diisi sekali di waktu benar (tidak berdetak); jembatan statis terangkat; `.rv` opacity 1; 0 `getAnimations()` berjalan (audit §3).
- **Ponsel (390 px)**: header 106 px sticky 2 baris, dial 320 px, kartu 346 px, 0 overflow horizontal, 0 kontrol < 44 px; rail gear hanya ≥1280 px; loupe hanya pointer halus.
- Tanpa WebGL → tidak relevan: tidak ada kanvas; tidak ada `no-gl`.

## 6. Angka terukur

**Audit independen sela (`t_24a3a41a`, `docs/audit-r5-kaliber.md`, 2026-12-30, atas `ca853e3` + live): LULUS DENGAN CATATAN.**

| Klaim | Angka / hasil | Sumber |
|---|---|---|
| 6 halaman 200 di edge | `/` 134.953 · `/en/` 134.992 · `/proyek/` 134.958 · `/en/projects/` 134.997 · `/cv/` 134.746 · `/en/cv/` 134.771 B; sha256 ≡ repo | audit §1 |
| 404 kustom | `/tidak-ada-xyz-123` → 404 18.552 B ≡ `404.html`; `/assets/cv/` → 403 18.521 B; error file langsung → 404 | audit §1 |
| Terbaca tanpa JS | beranda 20.552 karakter teks (6 proyek, `2602NA6309`, surel); `js` dimatikan: `innerText` 6.651 karakter, 7 tautan PDF unik | audit §2 |
| Meta & SEO | title + description unik 6/6, canonical absolut, 3 `hreflang`, 6 `<loc>` sitemap + 3 `xhtml:link`/entri, error `noindex` | audit §2 |
| Konsol, overflow | 0 error / 0 warning; `scrollWidth − clientWidth` = 0 di 1280 & 390 | audit §3 |
| Target ≥44 px | **0** elemen < 44 px di 1280 & 390 (semua halaman + error + overlay) | audit §3 |
| Kontras | terendah **4,81:1** beranda (304 simpul 1280 / 302 di 390; 0 < 4,5) · 5,14:1 error | audit §3 |
| Reduced motion | `.rv` opacity<1 0/19; `.wi` transform none 0/70; 0 animasi berjalan | audit §3 |
| Interaksi | 20+ state terukur via CDP (palette 42 entri, filter, chip, dialog, loupe, mahkota, escapement, 6 kode error, putar ulang) | audit §3 |
| Byte & library | lihat §4; 0 library; font OFL lengkap (6 woff2 + 4 lisensi) | audit §4 |
| Sanitasi §2 | 0 di semua file r5-3; **4 baris `docs/adr.md`** (P2-4) → ditutup `t_ad1da3b5` | audit §5 |
| Tautan keluar | 14 href unik; 7/7 URL eksternal 200; 6/6 repo publik (`gh api`) | audit §2 |
| **P1 (ditutup `1145196`)** | deskripsi proyek "Situs Portofolio" menyebut GSAP/Lenis/Three.js/WebGL — kini jujur: "situs statis dwibahasa … tanpa library JS … enam halaman error 403–503 CALIBRE NOT FOUND" | audit P1 · `t_ef57d174` |
| **P2 script dobel (ditutup `1145196`)** | `kaliber-err.js` dimuat 2× di 6 error → kini **1×** (`grep -c` = 1 di `404.html`) | audit P2 · `t_ef57d174` |

**Bukti pasca-perbaikan (`t_ef57d174`, commit `1145196`, dicek ulang 2026-12-30):** 6 halaman 200 (`/` 135.121 B), `/tidak-ada-xyz-123` → 404 18.485 B dengan sha256 ≡ `404.html` repo (`8d19efd1…`), `kaliber-err.js` 1×, grep `gsap|lenis|three.js|webgl` di 12 HTML = 0.

## 7. Terbuka

- **P2-2 (bukan cacat repo):** zona Cloudflare menyuntikkan beacon RUM `static.cloudflareinsights.com/beacon.min.js` di edge pada respons HTML untuk browser (aset origin byte-identik; dicek 2026-12-30: respons ber-`Accept: text/html` = 135.488 B, 367 B lebih besar dari `index.html` repo 135.121 B — satu baris `<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js/…">` disuntikkan sebelum `</body>`).. Ditulis apa adanya di README §Stack + `spec.md` F-08.
- **P2-3 (bukan cacat repo):** `/assets/js/site.js` (6.586 B) dan `/assets/css/site.css` (19.951 B) sudah dihapus repo di `5a8eec0`, tetapi masih 200 dari cache edge (`cf-cache-status: HIT`, `max-age=604800`, age 572.068 s / 174.170 s saat dicek 2026-12-30) sampai TTL habis atau di-purge.
- Audit §1: trigger `410/500/502/503` dari origin tidak bisa dipicu read-only; 502 dari origin di edge Cloudflare Free diganti halaman Cloudflare.
- Isi teks PDF CV tidak bisa diekstrak di mesin audit — sha256 live ≡ repo; sinkronisasi isi ke halaman CV HTML merujuk ADR-05.
- Belum diuji: pembaca layar nyata, perangkat sentuh nyata (mahkota drag), Lighthouse mobile, print CV (belum ada `@media print`), Firefox/Safari.
- `docs/DEPLOY.md` masih menyebut `tools/build-vendor.sh`/esbuild/`assets/vendor/` (pra-r5-3) — perlu disusulkan.

## 8. Sejarah versi (ringkas)

- **v1 — 2026-12-22** (`ab70583`): 3 varian V1 Topologi / V2 Log Lapangan / V3 Papan Sistem — **ditolak Sir** ("terlalu template").
- **v2 — 2026-12-22** (`2790109`, `446bbcf`): 4 varian premium P1 Editorial Ivory / P2 Blueprint Charcoal / P3 Swiss Atelier / P4 Charcoal Ivory (dipilih Sir) → P5 dua mode + toggle + `localStorage`. Matriks 14 animasi A1–A14: `git show 446bbcf:docs/design.md`.
- **v3 — 2026-12-28** (`83597c0`, `2afd13c`, fix `3ee5caf`): **K1 KONSTELASI HOP** — gelap (P4), topologi 3D Three.js + 6 node, pin 140% + hop 1→6, GSAP + ScrollTrigger + SplitText + Lenis + Three.js, 12 animasi, error traceroute 6 hop. Digantikan v4; versi terakhir: `git show 47bbc11:docs/design.md`.
- **v4 — 2026-12-28** (`t_8077826e`, implementasi `t_5629c306` = `5b4b2b2` + `dadb067` + `84e6ffc` + `47bbc11`): **TERANG CAIR+ (r2-3+)** — terang saja (gading `#F6F4EE` + teal `#1F6F6B` + amber `#D79A3C`), kanvas medan cair WebGL mentah (`fl.js`), Space Grotesk + IBM Plex Mono, **20 interaksi** (→ 19 setelah #17 kursor cincin dicabut `4d857d7`), error traceroute 5 hop, GSAP trio di-vendor (`assets/vendor/`), build esbuild (`tools/build-vendor.sh`). Revisi pasca-audit `t_2016b7df`: B1/B2/C1/C2/C5/C6/C8 ditutup `2ced028`, U-1/U-2 `1191826`; audit ulang `t_80f29b59` LULUS DENGAN CATATAN. **Digantikan v5 (KALIBER) 2026-12-30 — asetnya (GSAP, `fl.js`, `site.js`, `site.css`, `err.js`, `assets/vendor/`) dihapus `5a8eec0`.**
- **v5 — 2026-12-30** (dokumen ini, `t_ad1da3b5`): **KALIBER (r5-3)** — gelap saja (obsidian `#0A0A0C` + champagne `#D4BC8B` + ruby `#B4253B`), movement jam mekanis `CAL. DSR-01` versi 2D SVG, Bodoni Moda/SC + JetBrains Mono + Geist (OFL, self-host), **21 interaksi**, **0 library JS**, error **CALIBRE NOT FOUND**, 6 halaman + 6 error. Menggantikan r2-3+ (ADR-15). Dasar: `desain-r5-3.md`, `audit-r5-kaliber.md`.
