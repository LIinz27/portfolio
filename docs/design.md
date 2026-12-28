# Design — Situs Portofolio Muhammad Dasril Asdar

| | |
|---|---|
| Versi | **v4 — 2026-12-28 (TERANG CAIR+ · r2-3+)**. Menggantikan v3 (K1 KONSTELASI HOP) — ringkasannya di §8. |
| Penulis | karta (`t_8077826e`). Desain: rupa — 3 kandidat putaran 2 (`t_9d3ec482`, `desain-r2.md`) dan perluasan 20 interaksi (`t_19551498`, `desain-r2-plus.md` v1); riset: nara (`t_63f204bb`, `riset-r2.md`); implementasi: laras (`t_5629c306`, commit `5b4b2b2` + `dadb067` + `84e6ffc` + `47bbc11`). |
| Sumber kebenaran isi | `docs/spec.md` (v1.5), `docs/adr.md` (v1.5), CV vault `/home/liinz/vault/Projects/karier/cv/cv-dasril-2026-12.md` — **angka CV tidak diubah**. |
| Detail penuh r2-3+ | [`desain-r2-plus.md`](desain-r2-plus.md) §2 (20 interaksi: properti, durasi, fallback, a11y, byte) · §5 byte · §6 kontras · §7 bukti mockup · §9 risiko. Token dasar r2-3: [`desain-r2.md`](desain-r2.md) §4. |
| Status | **TERANG CAIR+ (r2-3+) live di dasril.my.id.** Sir memilih r2-3 dari tiga kandidat putaran 2 (2026-12-28) lalu minta interaksi maksimal → `desain-r2-plus.md`. Terang saja (satu palet gading). Menggantikan K1 (ADR-14). |
| Mockup | `docs/mockup/r2-3-plus.html` · `docs/mockup/r2-3-plus-error.html` (sumber `docs/mockup/r23plus-src/`) |
| Screenshot | `docs/mockup/shots/r2-3-plus-{desktop,mobile,404}.png`, `-palette`, `-dialog`, `-cert`, `-mobile-palette`, `-404-mobile` |
| Audit | Awal **TOLAK** — `t_550c430b` (sela), 2026-12-28: **2 bloker** (B1 target sentuh <44×44 · G-06; B2 kontras hover `.prj-link` 2,23:1) + **8 catatan** (C1–C8); laporan `docs/audit-r2-k1.md`. Audit ulang (sela, `t_80f29b59`, 28 Des 2026, atas fix `2ced028`) → **LULUS DENGAN CATATAN — 0 bloker, 2 catatan** (U-1 `.skl` tumpang tindih, U-2 `.prj.dim` terlalu pudar) + 1 info (U-3); `docs/audit-r2-k1-ulang.md`. U-1 & U-2 ditutup `1191826` (`t_37894c78`); kursor #17 dicabut `4d857d7`. |

## 0. Brief, 8 baris (2026-12-28)

1. Pembaca: perekrut HRD (10–30 dtk: nama, posisi, lokasi, unduh CV) dan lead IT/infra (butuh bukti: sertifikasi, angka lapangan, proyek).
2. Nilai jual: teknisi jaringan & infrastruktur bersertifikat MTCNA yang juga menulis kode — ditampilkan sebagai **satu medan cair** teal/amber yang bereaksi pada scroll, kursor, dan klik, plus 20 interaksi yang punya fungsi (cari, baca, bandingkan proyek) — bukan mainan.
3. Isi dari CV apa adanya: 100+ titik CCTV, 20–40 kasus PC, IPK 3.61, MTCNA 2602NA6309; 6 proyek dari daftar Sir — angka tidak dibulatkan, tidak ada metrik karangan.
4. Dua bahasa ID/EN sebagai dua halaman statis per bahasa (ADR-03), default ID — bukan toggle JS.
5. Tema: **terang saja** — satu palet gading + teal `#1F6F6B` + amber `#D79A3C` (ADR-14). Tidak ada toggle, tidak ada mode gelap.
6. Arahan Sir (28 Des 2026): dari tiga kandidat putaran 2 dipilih **r2-3 TERANG CAIR**, lalu "tambahkan Interactive sebanyak mungkin" → **r2-3+** (20 interaksi). Batasan lama (0 request eksternal, tanpa library/CDN, ≤100 KB, tanpa foto) sudah dicabut 24 Des 2026 (ADR-11).
7. Konten terbaca penuh tanpa JS (HTML pra-render); animasi hanya lapisan; fallback `prefers-reduced-motion` dan gradien CSS di <768 px.
8. Keputusan rasa ada di Sir: tiga kandidat r2 dinilai (r2-1 LEMBAR CETAK, r2-2 RUMAH GELAP, r2-3 TERANG CAIR); **r2-3 dipilih**, r2-1/r2-2 ditolak (ADR-14).

## 1. Arah visual — TERANG CAIR+

**Arah (satu kalimat, `desain-r2.md` §4):** latar gading dengan **satu kanvas penuh berisi medan shader cair** (teal + amber) yang digerakkan scroll lewat satu uniform dan pointer 2–4 px — teknis tapi satu medan, bukan dunia 3D — lalu diperluas r2-3+ dengan 20 interaksi yang semuanya punya alasan fungsional.

### 1.1 Token warna (dipakai `assets/css/site.css` `:root`)

| Token | Nilai | Dipakai |
|---|---|---|
| `--bg` / `--surface` | `#F6F4EE` / `#FBFAF6` | gading (warna dasar shader), kartu/panel |
| `--fg` / `--fg-2` / `--muted` | `#14130E` / `#3B382F` / `#5B564A` | headline / body / label |
| `--rule` / `--rule-2` / `--stroke` | `rgba(20,19,14,.15)` / `.32` / `#6A6557` | garis dekoratif / garis informasi |
| `--teal` / `--teal-ink` / `--amber` | `#1F6F6B` / `#0E3B38` / `#D79A3C` | tinta 1 medan + aksen/CTA / hover teal gelap / tinta 2 medan |
| `--accent` / `--accent-ink` | `#1F6F6B` / `#F7F5EF` | alias aksen (sama dengan `--teal`) / teks di atas teal |
| `--teal-glow` / `--amber-glow` | `rgba(31,111,107,.24)` / `rgba(215,154,60,.22)` | gradien CSS fallback (mobile / reduced-motion / tanpa WebGL) |
| `--hover-tint` / `--row-hover` | `rgba(20,19,14,.07)` / `rgba(246,244,238,.55)` | hover tombol/palette / hover baris proyek |
| `--scrim`, `--teal-veil`, `--frame`, `--shadow-1/2` | lihat `:root` lanjutan `site.css` | overlay dialog/palette, panel iframe, bayangan |
| `--lt`, `--teal-on-dark`, `--amber-hi`, `--lt-soft/dim/mute` | `#F1EFE7`, `#8ADBD3`, `#F3C77E`, … | permukaan gelap khusus konsol terminal (satu-satunya bidang gelap di situs) |

- `color-scheme: light` (`<meta name="color-scheme" content="light">`). Tanpa toggle, tanpa `data-theme`, tanpa `localStorage`.
- **Amber tidak pernah jadi warna teks di atas kertas** — kontrasnya 2,23:1; ia hanya isian (titik hop gagal, teks `--fg` di atasnya 7,60:1) dan garis dekoratif. Alasan dan tabel lengkap: `desain-r2-plus.md` §6. Catatan audit 2026-12-28: aturan ini **dilanggar satu tempat** di implementasi — `.prj-link:hover{color:var(--amber)}` (B2, 2,23:1); **ditutup `2ced028`**: `.prj-link:hover` pakai `--teal-ink` = 11,22:1 (audit ulang `t_80f29b59`).
- Token gerak: `--ease: cubic-bezier(.25,.8,.25,1)` · `--t-hover: 160ms` · `--t-view: 320ms` · `--ease-out: cubic-bezier(.22,1,.36,1)` · `--t-2: 260ms` · `--t-3: 420ms`.

### 1.2 Tipografi

- Dua keluarga, WOFF2 lokal di `assets/fonts/` + lisensi OFL: **Space Grotesk** variable 300–700 → display + body (`--font-display`, `--font-body`); **IBM Plex Mono** 500 → label (`--font-mono`). Total 37.192 B (22.288 + 14.904), di-preload di `<head>`, `font-display: swap`.
- Fraunces 600 / Inter 400 / IBM Plex Mono 400 milik K1 **dihapus** — tidak ikut tersaji.
- Skala: `h1` `clamp(2.7rem, 8.4vw, 6.6rem)` / 0.92 / tracking −0.045em / weight 800 · `h2` `clamp(1.8rem, 4.2vw, 3.2rem)` · lead `clamp(1.14rem, 1.8vw, 1.42rem)` · body 1.0625rem / 1.55 · mono 0.78rem `tabular-nums` · `--wrap: 1180px`, `--gutter: clamp(18px, 4vw, 48px)`.

### 1.3 Kanvas medan cair dan fallback

- `#fl` — satu `<canvas>` fixed memenuhi viewport, `assets/js/fl.js` (5.336 B mentah / 2.322 B gzip): WebGL mentah, 1 program, 1 segitiga penuh, fragment shader fbm 4 oktat + domain warp. **Bukan Three.js, bukan objek/partikel/node.**
- Uniform: `uP` (scroll 0,52→0,96; atau nilai beku per kode error), `uPtr` (pointer ±0,10 unit medan ≈ 2–4 px), `uRip` (ripple klik: x, y, umur detik; `age` di-clamp 9 s). `uTime` 0,04/dtk + breathing `0.05·sin(uTime·0.33)`. DPR ≤1,5. lerp `uP` 0,06/frame, pointer 0,05/frame.
- **Hidup hanya bila**: lebar ≥768 px **dan** `prefers-reduced-motion` tidak aktif **dan** konteks WebGL ada. Selain itu `html.no-gl`, `#fl{display:none}`, latar = dua radial-gradient CSS (`--teal-glow` kanan-atas, `--amber-glow` kiri-bawah) di atas `--bg`.
- Tanpa JS: gradien CSS yang sama, konten utuh.
- Halaman error memakai medan yang sama, **dibekukan** per kode: `__cair.freeze()` (`uP = (urutan+1)/7`); ripple klik tetap jalan.

### 1.4 Daftar 20 interaksi (ringkas — detail di `desain-r2-plus.md` §2)

| # | Interaksi | Pemicu | Fallback `prefers-reduced-motion` / ponsel |
|---|---|---|---|
| 1 | Medan cair + ripple klik | load, scroll, `pointerdown` | `no-gl`, kanvas `display:none`, gradien CSS statis |
| 2 | Nama hero per huruf (SplitText) | load; hover/fokus per huruf | teks utuh, tanpa gerak; hover hanya `pointer:fine` |
| 3 | Tombol CTA magnet | `pointermove` di `.acts` | tidak diinisialisasi di `pointer:coarse`/RM |
| 4 | Progress baca `#rp` | scroll | transition `none` |
| 5 | Scrollspy nav (`aria-current="location"`) | scroll di beranda | sama, tanpa animasi |
| 6 | View Transitions antar halaman/bahasa | klik nav/tautan | ganti instan (tanpa `startViewTransition`) |
| 7 | Count-up 4 angka | masuk layar (IO 45%) | teks final langsung (teks final sudah di HTML) |
| 8 | Filter chip proyek | klik chip (`data-f`) | tanpa animasi; `aria-pressed` + hitungan live |
| 9 | Dialog detail proyek + deep-link `#proyek-<slug>` | klik Detail/kartu | tanpa animasi panel; dialog tetap jalan |
| 10 | Tilt + lift kartu proyek | `pointermove` | mati di RM/`pointer:coarse` |
| 11 | Chip keahlian → sorot proyek (`.hit`/`.dim`, `aria-live`) | hover/fokus kata kunci | transisi `none`, state tetap |
| 12 | Rail garis waktu pengalaman (ScrollTrigger) | scroll melewati `.jobs` | rail penuh statis |
| 13 | Konsol infra (`whoami`, `ls proyek`, …) | ketik/Enter/tombol, riwayat ↑/↓ | sama, tanpa animasi |
| 14 | Dialog pratinjau PDF sertifikat | klik tautan sertifikat | tanpa JS = tautan PDF biasa; tanpa animasi |
| 15 | Command palette (25 item, `Ctrl/Cmd+K`, `/`) | tombol Cari di header, keyboard | tanpa animasi; tetap jalan lewat tombol Cari |
| 16 | Salin email / salin tautan + toast `aria-live` | klik tombol salin | tanpa transisi |
| 18 | Underline sweep tautan `.lnk` | hover | `transition:none` |
| 19 | Reveal saat masuk layar (kelas `.rv` dari JS) | IntersectionObserver | `.rv` tidak pernah ditambahkan → konten tampil |
| 20 | Error: traceroute 5 hop + tombol Putar ulang | load, hover/fokus hop, klik ulang | state akhir langsung; `no-gl` di ponsel |

Semua kelas gerak hanya berlaku di bawah `html.js` / kelas yang ditambahkan JS — tanpa JS tidak ada elemen yang tersembunyi (G-13). **#17 (kursor cincin) dicabut atas perintah Sir 28 Des 2026 (commit `4d857d7`) — situs memakai kursor bawaan browser; daftar di atas 19 interaksi, nomor tidak digeser.** Status 28 Des 2026 setelah fix `2ced028` + audit ulang `t_80f29b59`: 19 interaksi yang dipakai jalan; #2 warna hover huruf sudah berubah (`rgb(14,59,56)` — C1 tertutup; lihat §5).

### 1.5 Kursor kustom — **tidak dipakai lagi**

- **Dicabut atas perintah Sir 28 Des 2026 (commit `4d857d7`, kartu `t_ebcbbfa1`)**: `#cur` dibuang dari `tools/gen.py`, `initCursor()` + loop `pointermove` dari `assets/js/site.js`, rule `#cur/.on/.hot` + `#cur` di reduced-motion dari `assets/css/site.css`. Situs memakai kursor bawaan browser (`getComputedStyle(body).cursor = auto` di edge; `#cur` 0; elemen `cursor:none` 0; 18/18 halaman×viewport 200).
- Spesifikasi asli (arsip): cincin `#cur` 32 px, lerp 0,2/frame lewat `translate3d`, `.hot` → `scale 1.625`; tidak menyembunyikan kursor native; hanya `(pointer: fine) and (hover: hover)` + lebar ≥768 px + tanpa RM; `aria-hidden="true"`, `pointer-events:none`.

### 1.6 Halaman error — satu templat, 6 kode, traceroute 5 hop

- 6 file statis di path akar: `403.html` `404.html` `410.html` `500.html` `502.html` `503.html` (dibuat `tools/gen.py`). Satu templat: header/nav → kode besar → `<h1>` satu kalimat → paragraf → traceroute 5 hop → tombol **Putar ulang** → footer. `meta robots noindex`. Dua bahasa dalam satu file (`html[data-lang]` + span `.l-id`/`.l-en`; ID default tanpa JS). Semua path absolut (`/assets/…`, `/cv/`, `/proyek/`).
- **Satu aksen: traceroute 5 hop** — peramban → edge Cloudflare → tunnel cloudflared → nginx VM101 → berkas statis. Hop menyala berurutan (±170 ms/hop), setiap hop `<button>` yang bisa difokus/hover dan menampilkan label + ms + status; status gagal `scale 1.14` berwarna amber. Tombol **Putar ulang** menjalankan ulang urutan.
- ms per hop **ilustratif** (gambaran infrastruktur homelab), bukan hasil `mtr` — dicatat di `desain-r2-plus.md` §2.1.

| Kode | Judul ID | Berhenti di hop | Label akhir ID |
|---|---|---|---|
| 403 | Firewall menolak permintaan ini. | 2 · edge Cloudflare | ditahan di gerbang |
| 404 | Tidak ada rute ke alamat ini. | 4 · nginx (VM101) | berhenti di hop 4 |
| 410 | Alamat ini sudah dihapus. | 4 · nginx (VM101) | node dimatikan |
| 500 | Proses gagal di server. | 5 · berkas statis | paket berbalik |
| 502 | Gateway tidak mendapat jawaban dari hulu. | 3 · tunnel cloudflared | hulu diam |
| 503 | Layanan sedang tidak tersedia. | 5 · berkas statis | menunggu maintenance |

(judul dan label EN: `desain-r2-plus.md` §2.1.)

- **nginx `error_page`:** terpasang 2026-12-28 oleh bumi (`t_54af6583`, commit `fcf8faa`, dicatat di `docs/DEPLOY.md`): `error_page 403/404/410/500/502/503` → file masing-masing; `location` file-nya `internal` + header keamanan + `X-Robots-Tag: noindex`. Akses langsung `/<kode>.html` → 404.
- **Batas Cloudflare Free:** 502/503 yang lahir di edge Cloudflare tidak bisa memakai halaman kita di paket Free (pengunjung melihat halaman Cloudflare 1033); 502 dari origin pun diganti halaman Cloudflare (uji 28 Des, 16 B). Batas paket, bukan pilihan desain (ADR-13).

## 2. Apa yang dibangun (implementasi `t_5629c306`, commit `5b4b2b2` + `dadb067` + `84e6ffc` + `47bbc11`)

Sumber kebenaran: `tools/gen.py` (menulis ulang 12 HTML + `sitemap.xml` dari satu sumber) + `assets/css/site.css` + `assets/js/site.js` + `assets/js/fl.js` + `assets/js/err.js` + `assets/vendor/` + `assets/fonts/`. **Jangan sunting HTML hasil generate.**

| Berkas | Ukuran mentah | gzip-9 |
|---|---|---|
| `index.html` (ID) | 17.888 B | 5.070 B |
| `en/index.html` | 17.904 B | 5.013 B |
| `proyek/index.html` | 10.331 B | 3.301 B |
| `en/projects/index.html` | 10.419 B | 3.309 B |
| `cv/index.html` | 13.716 B | 4.422 B |
| `en/cv/index.html` | 13.771 B | 4.406 B |
| `403.html` · `404.html` · `410.html` · `500.html` · `502.html` · `503.html` | 6.206 · 6.277 · 6.169 · 6.248 · 6.246 · 6.278 B | 1.834 · 1.847 · 1.825 · 1.822 · 1.833 · 1.850 B |
| `assets/css/site.css` | 28.946 B | 6.833 B |
| `assets/js/site.js` | 38.809 B | 12.867 B |
| `assets/js/fl.js` (shader) | 5.336 B | 2.322 B |
| `assets/js/err.js` (traceroute) | 4.501 B | 1.608 B |
| `assets/vendor/` — `gsap.min.js` 73.357 · `ScrollTrigger.min.js` 44.683 · `SplitText.min.js` 7.955 (+ lisensi) | 125.995 B | 28.415 · 18.034 · 3.657 = 50.106 B |
| `assets/fonts/` — Space Grotesk variable 22.288 + IBM Plex Mono 500 14.904 | 37.192 B | (sudah terkompresi) |

- **JS+CSS satu halaman konten = 72.128 B gzip-9** (CSS 6.833 + GSAP trio 50.106 + `fl.js` 2.322 + `site.js` 12.867). Halaman error tanpa GSAP: **10.763 B** (CSS 6.833 + `fl.js` 2.322 + `err.js` 1.608).
- **Transfer beranda (hitungan dari berkas, gzip-9):** 5.070 + 72.128 + 37.192 = **114.390 B (±111,7 KB)** — di bawah target G-09 250 KB. Sama untuk desktop dan ponsel: semua script dimuat `defer` tanpa syarat lebar (yang berbeda hanya shader tidak diinisialisasi di <768 px). Angka browser: lihat §5.
- Aset dirujuk dengan **hash isi** `?h=<8 hex pertama sha1>` (mis. `site.css?h=a874f298`, `site.js?h=2e6829b0`, `fl.js?h=4fe4afcc`, `gsap.min.js?h=b2cff385`) supaya cache edge 7 hari tidak menyajikan versi lama setelah deploy.
- Vendor: GSAP 3.15.1 core + ScrollTrigger + SplitText saja (lisensi `assets/vendor/LICENSE-gsap.txt`). **Lenis 1.3.32 dan Three.js 0.188.0 dihapus** (tidak dipakai r2-3+); `tools/build-vendor.sh` tinggal GSAP trio.

## 3. Perbedaan mockup r2-3+ → implementasi

| Hal | Mockup (`r2-3-plus.html`) | Implementasi live |
|---|---|---|
| Bahasa / view | satu berkas, router SPA (`data-v`/`data-l`) | 6 halaman statis per bahasa (ADR-03); View Transitions cross-document (`@view-transition{navigation:auto}`) |
| Konten | dirender JS dari data inline | **HTML pra-render** (`tools/gen.py`) |
| Picker kode error | `?code=` + pil pemilih kode | 6 file terpisah, tanpa picker; kode tetap per berkas |
| Tombol Cari di header | "Cari" di kedua bahasa | "Cari" (ID) / **"Search"** (EN) |
| Footer | footer mockup (MTCNA · github · email) | hanya `© 2026 Muhammad Dasril Asdar` |
| PDF sertifikat | path relatif `../../assets/…` | `/assets/sertifikat/…` same-origin |
| Konsol | ada | ada (`#konsol` di beranda ID + EN) |
| Vendor | di-inline di satu berkas | `assets/vendor/` + `<script defer>` |
| Mockbar review | ada | tidak ikut ke situs final |

## 4. Viewport & breakpoint (terukur dari `assets/css/site.css`)

| Aturan | Ambang |
|---|---|
| Shader `#fl` | ≥768 px, tanpa reduced-motion, WebGL hidup (else `no-gl` + gradien CSS) |
| Magnet, tilt, hover huruf (dulu juga kursor `#cur` — dicabut 28 Des 2026) | `pointer:fine` & hover **dan** lebar ≥768 px, tanpa RM |
| Navigasi utama disembunyikan | ≤1020 px |
| Grid 2 kolom → 1 (about, job, cbox, prj-full, cv-head, err) | ≤920 px (`.err` ≤840 px); skills 4→2; certs 2→1 |
| Statistik 4 → 2×2 | ≤680 px |
| Traceroute 5 kolom → daftar vertikal | ≤600 px |
| Tombol Cari: `kbd` disembunyikan | ≤560 px |
| Skills 2→1; kartu proyek 3 kolom → 2 | ≤520 px |
| `prefers-reduced-motion` | semua animation/transition `none`, scroll-behavior auto, rail skala penuh (dulu juga `#cur` `display:none`) |

Rentang wajib 360–1920 px.

## 5. Angka terukur 2026-12-28 — audit sela `t_550c430b`

**Putusan audit: TOLAK — 2 bloker, 8 catatan** (`docs/audit-r2-k1.md`, 2026-12-28). Sumber diperiksa: repo VM103 @ `47bbc11`, deploy VM101 `/srv/portofolio` (34/34 file sha256 sama), edge `dasril.my.id`; Chromium 145 headless (Playwright) + curl + ssh read-only. Perbaikan **belum** dikerjakan saat dokumen ini ditulis.

**Status akhir (audit ulang `t_80f29b59`, `docs/audit-r2-k1-ulang.md`, 28 Des 2026, atas fix `2ced028`): LULUS DENGAN CATATAN — 0 bloker, 2 catatan (U-1, U-2) + 1 info.** B1: 0 elemen <44×44 di 390 & 1440; B2: hover `.prj-link` 11,22:1; C1/C2/C5/C6/C8 tertutup. U-1/U-2 ditutup `1191826` (U-1 pitch 48 px, 0 tumpang tindih; U-2 `.prj.dim` .72, kontras terendah 4,73:1). Tabel di bawah = angka audit pertama (riwayat).

| Klaim | Angka / hasil | Sumber |
|---|---|---|
| 6 halaman 200 & byte-identik repo | `/` 17.888 · `/en/` 17.904 · `/proyek/` 10.331 · `/en/projects/` 10.419 · `/cv/` 13.716 · `/en/cv/` 13.771 B; sha256 = repo | audit §1 |
| 404 kustom untuk path asing | 6.277 B, status 404, `noindex`, 1 `<h1>`; `/.env` → 403 6.206 B | audit §1–2 |
| 6 file error | 403 6.206 · 404 6.277 · 410 6.169 · 500 6.248 · 502 6.246 · 503 6.278 B; 10 hop (5 hop × 2 bahasa) tiap file; `.end` + `STOPS` cocok `desain-r2-plus.md` §2.1 | audit §2 |
| Akses langsung `/<kode>.html` | 404 semua (6/6) | audit §2 |
| nginx `error_page` | 6 `error_page` + 6 `location = … internal`, `X-Robots-Tag: noindex`; `nginx -t` ok; nginx + cloudflared active, `NRestarts=0` | audit §2 |
| 410/500/502/503 live | **tidak bisa dipicu live** (tidak ada location uji, audit read-only) — verifikasi statis saja (C7) | audit §2, C7 |
| JS + CSS konten (gzip-9) | 72.128 B (CSS 6.833 + GSAP trio 50.106 + `fl.js` 2.322 + `site.js` 12.867); JS 5 berkas 170.134 B mentah / 65.295 B gzip | audit §6 |
| Transfer beranda (browser, edge, brotli) | **1440: 122.823 B · 390: 122.876 B** (12 request, decoded 254.833 B) — di bawah target G-09 250 KB; `/proyek/` 1440: 121.074 B | audit §6 |
| Terbaca tanpa JS | innerText 4.706 (`/`) · 4.678 (`/en/`) · 2.565 (`/proyek/`) · 2.591 (`/en/projects/`) · 4.264 (`/cv/`) · 4.276 (`/en/cv/`) · 642 (404); 6 proyek, 6 sertifikat, statistik final | audit §4 |
| 20 interaksi | **19 jalan penuh, 1 sebagian**: #2 (hero per huruf) lift jalan, **warna hover tidak berubah** (C1: `quickTo('color')` no-op di GSAP 3.15.1) | audit §3, C1 |
| Console | 6 halaman 0 error, 0 `pageerror`, 0 HTTP ≥400 | audit §6 |
| Overflow horizontal | lulus 360/390/768/1024/1280/1920 (beranda) + 390 di 6 halaman + 404 + 403 | audit §5 |
| Kontras teks lolos | `--fg`/`--bg` 16,91 · `--fg-2`/`--bg` 10,65 · `--muted`/`--bg` 6,64 · `--teal`/`--bg` 5,39 · `--accent-ink`/`--teal` 5,43 · `--fg`/`--amber` 7,60 | audit §5 |
| **Kontras gagal (B2)** | `.prj-link:hover{color:var(--amber)}` → `#D79A3C` di `#F6F4EE` = **2,23:1** — melanggar aturan "amber tidak pernah jadi warna teks di atas kertas" | audit §5, B2 |
| **Target sentuh gagal (B1)** | di 390 px: `/` 34/49 · `/en/` 34/49 · `/proyek/` 19/22 · `/en/projects/` 19/22 · `/cv/` 16/29 · `/en/cv/` 16/29 · 404 3/14; 1440 beranda 39/55. Ukuran: `.brand` 137×26, `.prj-link` 171×23, `.mail` 283×27, link github CV 207×15, `.chip` 94×40, `.prj-open` 82×40, `.cmdk-btn` 118×40, `.skl` 131×42, `.tcmd` 66×36, input terminal 36, `.tr-replay` 112×40, `.pal-in input` 32, `.lnk` "CV" error 19×44 | audit §5, B1 |
| `prefers-reduced-motion` | `no-gl=true`, `#fl display:none`, `#cur display:none`, `.rv` 0, `.lead` opacity 1, statistik final, transisi 0s, scroll-behavior auto | audit §5 |
| Header keamanan | HSTS 86400, `nosniff`, SAMEORIGIN, referrer-policy, permissions-policy; `X-Robots-Tag: noindex` di 404/403 | audit §7 |
| Deploy = repo | 34/34 file sha256 sama (VM101 `/srv/portofolio`) | audit §7 |
| Cache aset | URL ber-hash (`?h=`) benar; URL **tanpa** `?h=` masih menyajikan 2 aset K1 lama (C3) — 0 dampak pengguna | audit C3 |
| PDF sertifikat | 5/6 sha256 = vault; `prokerna-python-dasar.pdf` dikompres 461.775 B (vault 9.360.788 B) — C4 | audit §1, C4 |
| Catatan lain | C2 `#proyek-constructor` → pageerror (hash tak dikenal, tanpa cek pemilikan); C5 `aria-label` h1 jadi "MuhammadDasril Asdar"; C6 `.prj.dim` 1,80:1 transien (sesuai desain); C8 `fl.js` tetap diunduh di 390 walau shader mati | audit C2/C5/C6/C8 |
| Lighthouse, print CV, pembaca layar nyata | **belum diukur / belum diuji** | — |

## 6. Isi proyek (6 kartu, per 2026-12-28)

Enam proyek, fakta dari CV + deskripsi repo; tanpa metrik karangan; tautan ke repo publik. Urutan dan slug sesuai HTML live (`data-slug`, kategori chip `data-tags`):

| # | Proyek (slug) | Peran / tahun | Tautan | Stack | Tag chip |
|---|---|---|---|---|---|
| 1 | Kedaiin POS (`kedaiin`) | Pembuat produk POS · 2026 | `github.com/LIinz27/Kedaiin-release` (feed rilis; kode privat) | POS / Kedaiin-release | `app` |
| 2 | PC Monitor (`pc-monitor`) | Pemantau PC & server · 2026 | `github.com/LIinz27/pc-monitor` | TypeScript (Next.js) | `infra tool` |
| 3 | Sceatt (`sceatt`) | Aplikasi keuangan pribadi, Android · 2026 | `github.com/LIinz27/sceatt` | Rust / WebView | `app` |
| 4 | Race Engineer (`race-engineer`) | Tool Python · tahun tidak dicantumkan | `github.com/LIinz27/race-engineer` | Python | `tool` |
| 5 | Code-Turnitin (`code-turnitin`) | Fullstack Developer, skripsi · 2025-2026 | `github.com/LIinz27/Code-Turnitin` | Python / Flask / Tailwind CSS / Alpine.js | `web` |
| 6 | Situs Portofolio (dasril.my.id) (`portfolio`) | Developer & Infrastruktur · 2026 | `github.com/LIinz27/portfolio` | HTML / CSS / JS / GSAP / WebGL / esbuild / nginx / Cloudflare Tunnel | `web infra` |

- **Perubahan dari K1:** kartu ke-6 **Hyundai MKS diganti Situs Portofolio** (`portfolio`) saat implementasi r2-3+ (`t_5629c306`); Hyundai MKS tetap ada di CV sebagai pengalaman kerja (PT Sinar Galesong Pratama). Proyek 1–4 belum ada di CV tertulis (sumber: daftar Sir); 5 dari CV.
- Chip filter: Semua 6 · Infra 2 · Web 2 · Tool 2 · Aplikasi 2 (proyek boleh punya 2 tag, jumlah chip > 6) — `desain-r2-plus.md` §3.

## 7. Terbuka

- ~~Bloker audit `t_550c430b` belum ditutup~~ — **ditutup 28 Des 2026:** B1 → 0 elemen <44×44 di 390 & 1440 (audit ulang `t_80f29b59`); B2 → 11,22:1; C1 hover warna huruf hero, C2 hash proyek aman, C5 `aria-label` h1, C6 `.prj.dim`, C8 `fl.js` bersyarat tertutup di `2ced028`; U-1 `.skl` (baris 44 px + gap 4 px, pitch 48 px) & U-2 `.prj.dim` .72 ditutup `1191826` (`t_37894c78`).
- Sisa catatan terbuka: C3 (purge cache URL tanpa `?h=`), C4 (PDF Prokerna beda dari vault, dikompres), C7 (410/500/502/503 hanya statis), U-3 info (`fl.js` loader tanpa `onerror`).
- 502 dari origin lewat edge Cloudflare diganti halaman Cloudflare (paket Free) — ADR-13; 502/503 yang lahir di edge juga. 410/500/502/503 belum bisa dipicu live (C7).
- Foto profil: r2-3+ tidak memakai foto (sama seperti r2-3; `profil-2026-12.jpeg` tetap ada di vault bila nanti perlu). r2-1/r2-2 memakai foto.
- PDF di dalam iframe `#dlg` tidak merender piksel di Chromium headless; di peramban desktop biasa same-origin → normal. Belum diuji di Firefox/Safari.
- `pointer:fine` di Chromium headless audit = true (tanpa stub); belum diuji di perangkat sentuh nyata; pembaca layar nyata belum diuji.
- View Transitions hanya diverifikasi CSSOM + navigasi tanpa error; crossfade tidak diukur per frame.
- Lighthouse mobile dan print CV belum diukur.

## 8. Sejarah versi (ringkas)

- **v1 — 2026-12-22** (commit `ab70583`): 3 varian — V1 Topologi (`#5FE0A8`), V2 Log Lapangan (`#FFB454`), V3 Papan Sistem (`#6CC7FF`). **Ditolak Sir** ("gak ada semua jelek terlalu template"); file `docs/mockup/varian-*.html` disimpan sebagai riwayat review.
- **v2 — 2026-12-22** (commit `2790109`, lalu `446bbcf`): 4 varian premium P1 Editorial Ivory, P2 Blueprint Charcoal, P3 Swiss Atelier, P4 Charcoal Ivory (dipilih Sir) → lalu P5 dua mode terang P1 / gelap P4 dengan toggle + `localStorage` (`mockup/premium-5.html`, `build_p5.py`). Isi lengkap + matriks 14 animasi A1–A14: `git show 446bbcf:docs/design.md`.
- **v3 — 2026-12-28** (`t_7ec1c1a6`, implementasi `t_e761c8c2` commit `83597c0` + `2afd13c`, fix `3ee5caf`, audit `t_1aa908db` LULUS DENGAN CATATAN): **K1 KONSTELASI HOP** — mode gelap saja (P4 Charcoal Ivory), topologi 3D di kanvas Three.js + 6 node, kursor mengarahkan kamera, gulir = pin 140% + hop 1→6, GSAP + ScrollTrigger + SplitText + Lenis + Three.js, 12 animasi (1.1–1.12), halaman error traceroute 6 hop. **Digantikan v4 (r2-3+)**; K1 tetap ada di riwayat git (`git show 47bbc11:docs/design.md` = versi K1 terakhir sebelum v4).
- **v4 — 2026-12-28** (dokumen ini, `t_8077826e`): **TERANG CAIR+ (r2-3+)** — palet gading + teal/amber, kanvas medan cair WebGL mentah (bukan Three.js), Space Grotesk + IBM Plex Mono, 20 interaksi, halaman error traceroute 5 hop, GSAP trio saja (Lenis + Three dilepas). Menggantikan K1 (ADR-14). Dasar: `desain-r2.md` §4 (r2-3) + `desain-r2-plus.md` (r2-3+).
- **v4 — revisi pasca-audit, 2026-12-28** (`t_2016b7df`): B1/B2/C1/C2/C5/C6/C8 ditutup `2ced028` (audit ulang `t_80f29b59`: LULUS DENGAN CATATAN, 0 bloker); U-1 `.skl` baris 44 px + gap 4 px (pitch 48 px) & U-2 `.prj.dim` .72 + token naik ditutup `1191826`; interaksi **#17 kursor cincin dicabut** `4d857d7` atas perintah Sir 28 Des 2026 → 19 interaksi.
