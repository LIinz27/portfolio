# Design — Situs Portofolio Muhammad Dasril Asdar

| | |
|---|---|
| Versi | **v3 — 2026-12-28 (KONSTELASI HOP · K1)**. Kartu `t_7ec1c1a6` menyebut "v2"; berkas ini sudah v2 sejak 2026-12-22 (redesign premium) → KONSTELASI HOP dicatat sebagai v3. |
| Penulis | karta (`t_7ec1c1a6`). Desain K1: rupa (`t_c1efbac8`, `desain-interaktif.md` v1, 2026-12-28); riset: nara (`t_8b1dcb17`, `riset-interaktif.md` v2); implementasi: laras (`t_e761c8c2`, commit `83597c0` + `2afd13c`). |
| Sumber kebenaran isi | `docs/spec.md` (v1.4), `docs/adr.md` (v1.4), CV vault `/home/liinz/vault/Projects/karier/cv/cv-dasril-2026-12.md` — **angka CV tidak diubah**. |
| Detail penuh K1 | [`desain-interaktif.md`](desain-interaktif.md) §2 (token, 12 animasi, library, ongkos byte), §6 (halaman error), §9 (catatan jujur). Dokumen ini ringkasan + apa yang benar-benar dibangun — bukan salinan 300 baris. |
| Status | **K1 KONSTELASI HOP dipilih Sir (2026-12-28), diimplementasikan.** Mode gelap saja (P4 Charcoal Ivory). P1/P5 dua mode digantikan (ADR-10). |
| Mockup | `docs/mockup/interaktif-1.html` + `docs/mockup/interaktif-1-error.html` |
| Screenshot mockup | `docs/mockup/shots/interaktif-1-desktop.png`, `-1-mobile.png`, `-1-404.png` |
| Audit | **menunggu audit** `t_8f0b0aec` (sela). Angka yang belum diukur ditandai eksplisit di §5. |

## 0. Brief, 8 baris (2026-12-28)

1. Pembaca: perekrut HRD (10–30 dtk: nama, posisi, lokasi, unduh CV) dan lead IT/infra (butuh bukti: sertifikasi, angka lapangan, proyek).
2. Nilai jual: teknisi jaringan & infrastruktur bersertifikat MTCNA yang juga menulis kode — kini ditampilkan sebagai topologi 3D yang bereaksi terhadap kursor dan gulir.
3. Isi dari CV apa adanya: 100+ titik CCTV, 20–40 kasus PC, IPK 3.61, MTCNA 2602NA6309; 6 proyek dari daftar Sir — angka tidak dibulatkan, tidak ada metrik karangan.
4. Dua bahasa ID/EN sebagai dua halaman statis per bahasa (ADR-03), default ID — bukan toggle JS.
5. Tema: **gelap saja**, satu palet P4 Charcoal Ivory (ADR-10). Toggle terang/gelap v1.3 dilepas.
6. Arahan Sir 24 Des 2026: situs dibuat **lebih interaktif**; batasan lama (0 request eksternal, tanpa library/CDN, ≤100 KB, tanpa foto) **dicabut** (ADR-11).
7. Konten terbaca penuh tanpa JS (HTML pra-render); animasi hanya lapisan; fallback `prefers-reduced-motion` dan SVG <980 px tetap dipasang.
8. Keputusan rasa ada di Sir: tiga kandidat dinilai, **K1 KONSTELASI HOP** dipilih; K2/K3 ditolak (ADR-10).

## 1. Arah visual — KONSTELASI HOP

**Arah (satu kalimat, `desain-interaktif.md` §2):** topologi jaringan yang selama ini cuma SVG garis — inti identitas "teknisi jaringan yang juga menulis kode" — dijadikan dunia 3D yang bereaksi terhadap kursor dan gulir, sehingga bukti kompetensi sekaligus jadi pengalaman pertama.

### 1.1 Token warna — P4 Charcoal Ivory (dipakai `assets/css/site.css`)

Daftar lengkap + kolom "dipakai untuk" ada di [`desain-interaktif.md`](desain-interaktif.md) §2; ini ringkasannya.

| Token | Nilai | Dipakai |
|---|---|---|
| `--bg` / `--bg-2` / `--surface` | `#0C0B09` / `#12110E` / `#16140F` | latar, pita, node/kartu |
| `--fg` / `--fg-2` / `--muted` | `#F3EDE1` / `#C5BCA9` / `#A79E8D` | headline / body / label |
| `--rule` / `--rule-2` / `--stroke` | `rgba(243,237,225,.10)` / `.24` / `#8C8371` | garis dekoratif vs garis informasi (node, underline, border) |
| `--accent` / `--accent-strong` / `--accent-ink` | `#DCA96E` / `#EBC38D` / `#1B1206` | CTA, hop aktif, nomor seksi |
| `--glow` | `rgba(220,169,110,.12)` | cincin node, titik live |

- `color-scheme: dark` (`<meta name="color-scheme" content="dark">`), tanpa toggle, tanpa `localStorage` (ADR-10).
- Font tetap tiga keluarga yang sama: Fraunces 600 (display), Inter 400 (body), IBM Plex Mono 400 (label) — WOFF2 lokal di `assets/fonts/` (56.408 B total) + lisensi OFL.
- Signal gerak: `--ease: cubic-bezier(.16,1,.3,1)`; GSAP memakai `expo.out`; hover 120–250 ms; reveal 0,8–0,9 dtk; hero words 1,05 dtk; kamera lerp 0,055/frame (pointer) dan 0,08/frame (dolly); marquee 46 dtk linear; veil rute 0,28/0,36 dtk.

### 1.2 Spesifikasi animasi & fallback (12 butir; detail di `desain-interaktif.md` §2)

| # | Animasi | Pemicu | Durasi / easing | Fallback `prefers-reduced-motion` |
|---|---|---|---|---|
| 1.1 | Nama hero 4 kata naik dari mask | load | 1,05 dtk, stagger 0,08, delay 0,10 · `expo.out` | langsung terlihat |
| 1.2 | Meta + role + CTA masuk | load | 0,8 dtk, stagger 0,06, delay 0,42 · `expo.out` | langsung terlihat |
| 1.3 | Pin hero 140% + dolly kamera (`z 10,4→8,0`, `lookAt x 0,2→1,1`) | ScrollTrigger `#stage`, scrub | scrub linear | pin dilewati; SVG statis |
| 1.4 | Hop 1→6: node menyala berurutan (warna `--stroke → --accent`, ring 1,42×, pulse 2,2 rad/s) | progres 1.3 | lerp 0,12/frame | node statis berwarna aksen |
| 1.5 | Hover/klik label node → node 1,3× + panel "hop" berisi fakta CV | pointer / klik `button` | 0,15 lerp · `expo.out` | tetap bisa diklik (ganti teks) |
| 1.6 | Reveal seksi (`[data-reveal]` naik 18 px + fade) | ScrollTrigger `top 90%` | 0,9 dtk · `expo.out` | konten tampil |
| 1.7 | Judul seksi per kata (SplitText) | `top 84%` | 0,8 dtk, stagger 0,03 · `expo.out` | tampil |
| 1.8 | Tilt kartu proyek ±8°/±10° | pointermove di kartu | 0,6 dtk · `expo.out` | `transform: none` |
| 1.9 | Kursor cincin 26 px, membesar 1,8× di tautan/tombol | pointermove, `(pointer:fine)` | 0,25 dtk (scale) · `--ease` | disembunyikan |
| 1.10 | Marquee stack 19 item | CSS animation, hover pause | 46 dtk loop · linear | animasi mati |
| 1.11 | Veil transisi antar view (`scaleY 0→1` lalu `1→0`) | klik nav/lembar | 0,28 + 0,36 dtk · `expo.inOut`/`expo.out` | ganti view instan |
| 1.12 | Jam WITA | render | — | teks "WITA" |

Catatan: daftar ini spesifikasi desain; yang benar-benar terpasang di `assets/js/site.js` + `assets/css/site.css` belum diukur per animasi — **menunggu audit `t_8f0b0aec`**.

### 1.3 Kanvas 3D dan fallback

- Kanvas Three.js hanya di beranda, hanya **≥980 px**, hanya bila `prefers-reduced-motion` tidak aktif dan WebGL hidup. Three.js dimuat lazy (`/assets/vendor/three.topo.min.js`) — tidak diunduh di <980 px / reduced-motion.
- Isi: 6 node topologi + 300 titik debu (README repo); kursor mengarahkan kamera.
- Fallback ke **SVG statis** topologi: layar <980 px (vertikal), `prefers-reduced-motion`, WebGL gagal, atau JS mati. Semua konten tetap tampil karena HTML pra-render.
- Guard yang ada di `assets/js/site.js`: `matchMedia('(min-width:980px)')` + variabel `RM` (`prefers-reduced-motion`).

### 1.4 Kursor kustom

- Cincin 26 px (`.ring`), membesar 1,8× di atas tautan/tombol; hanya `(pointer:fine)`.
- Layar sentuh: disembunyikan lewat `@media(hover:none),(pointer:coarse){.ring{display:none}}`.

### 1.5 Halaman error — satu templat, 6 kode

- 6 file statis di path akar: `403.html` `404.html` `410.html` `500.html` `502.html` `503.html`; satu templat: header/nav → label status (`404 · Not Found`) → kode besar → `<h1>` satu kalimat → paragraf → tautan pulih (beranda, CV, proyek, bahasa lain) → kotak traceroute 6 hop → tombol **Matikan efek** → footer copyright. `meta robots noindex`. Dua bahasa dalam satu file (`data-elang-body`, ID default; tanpa JS blok ID tampil). Semua path absolut (`/assets/…`, `/cv/`, `/proyek/`).
- **Satu aksen:** garis rute 6 hop (SVG); dash berjalan dari hop 1 dan berhenti di hop sesuai kode.

| Kode | Judul ID | Hop berhenti | Penanda |
|---|---|---|---|
| 404 | Tidak ada rute ke alamat ini. | 4 | `×` |
| 403 | Firewall menolak permintaan ini. | 3 | `‖` |
| 410 | Alamat ini sudah dihapus. | 3 | `∅` |
| 500 | Proses gagal di server. | 5 | `↩` |
| 502 | Gateway tidak mendapat jawaban dari hulu. | 5 | `○` |
| 503 | Layanan sedang tidak tersedia. | 4 | `‖` |

(judul EN + label akhir: `desain-interaktif.md` §6.)

- **nginx `error_page`:** terpasang 2026-12-28 oleh bumi (`t_54af6583`, commit `fcf8faa`, dicatat di `docs/DEPLOY.md`): `error_page 403/404/410/500/502/503` → file masing-masing; tiap `location = /<kode>.html { internal; include portofolio-headers; X-Robots-Tag: noindex }`; akses langsung ke `/403.html` → 404 halaman 404. Uji lokal: 403 9.150 B, 410 9.108 B, 500 9.204 B, 502 9.192 B, 503 9.232 B, 404 9.219 B — status HTTP sesuai kode. Uji lewat edge: 403/410/500/503/404 lolos; **502 dari origin diganti halaman Cloudflare (16 B)** — batas paket Free, bukan salah konfigurasi.
- **Batas Cloudflare Free:** 502/503 yang lahir di edge Cloudflare (tunnel mati) tidak bisa memakai halaman kita di paket Free — pengunjung melihat halaman Cloudflare 1033. Yang bisa memakai templat kita: 404/403/410, 500 (uji), dan 503 yang dikeluarkan nginx sendiri. Batas paket, bukan pilihan desain (ADR-13).

## 2. Apa yang dibangun (implementasi `t_e761c8c2`, commit `83597c0` + `2afd13c`)

Sumber kebenaran sekarang `tools/gen.py` (menulis ulang 12 file dari satu sumber) + `assets/css/site.css` + `assets/js/site.js` + `assets/vendor/`. **Jangan sunting HTML hasil generate.**

| Berkas | Ukuran mentah | gzip-9 |
|---|---|---|
| `index.html` | 21.862 B | 5.410 B |
| `en/index.html` | 21.909 B | 5.349 B |
| `cv/index.html` | 11.563 B | 3.653 B |
| `proyek/index.html` | 7.336 B | 2.560 B |
| `404.html` | 9.219 B | 2.101 B |
| `assets/css/site.css` | 19.951 B | 4.856 B |
| `assets/js/site.js` | 13.459 B | 4.975 B |
| `assets/vendor/` — gsap 73.357 · ScrollTrigger 44.683 · SplitText 7.955 · lenis 24.636 · three.topo 555.610 | 706.241 B | 195.358 B |
| `assets/fonts/` — 3 WOFF2 | 56.408 B | (sudah terkompresi) |

Catatan ukuran: total JS (vendor + `site.js`) = **200.333 B gzip-9**. Hitung cepat transfer beranda ≥980 px = HTML 5.410 + CSS 4.856 + JS 200.333 + font 56.408 = **±267.007 B**, di atas target `spec.md` G-09 (250 KB) tetapi di bawah batas keras (400 KB); di <980 px / reduced-motion Three tidak diunduh → **±128.720 B**. Angka ini hitungan dari ukuran file di repo, **belum diukur di browser — audit**.

## 3. Perbedaan mockup K1 → implementasi

| Hal | Mockup (`interaktif-1.html`) | Implementasi |
|---|---|---|
| Konten | dirender lewat JS dari objek data | **HTML pra-render statis** per bahasa (`desain-interaktif.md` §9.1) |
| Library | CDN jsDelivr (Three 420,4 KB gzip) | **vendor lokal + bundle esbuild** (ADR-12) |
| Bahasa | dua bahasa di satu file via JS | dua halaman per bahasa (ADR-03) |
| Halaman error | pemilih kode `?code=403…503` | 6 file terpisah (tanpa pemilih kode) |
| Lembar mockup | chrome review (Beranda/Proyek/CV) | tidak ikut ke situs final |

## 4. Viewport & breakpoint (terukur dari `assets/css/site.css`)

| Aturan | Ambang |
|---|---|
| Kanvas 3D | ≥980 px, tanpa reduced-motion, WebGL hidup |
| Fallback SVG topologi | <980 px (vertikal) / reduced-motion / WebGL gagal / tanpa JS |
| Kursor cincin | `(pointer:fine)` saja |
| Grid 2 kolom → 1 kolom | ≤980 px |
| Navigasi tab disembunyikan | ≤860 px |
| Metrik 2×2 | ≤720 px |
| Kartu proyek 1 kolom | ≤640 px |
| Error hero 1 kolom | ≤900 px |
| `@media print` | sembunyikan `.bar`, `.ring`, `.veil`, `.fxbar` |

Rentang wajib 360–1920 px.

## 5. Angka terukur 2026-12-28 — terbukti vs belum

| Klaim | Angka / hasil | Sumber |
|---|---|---|
| 6 halaman utama 200 | `/` 21.862 · `/en/` 21.909 · `/proyek/` 7.336 · `/en/projects/` 7.407 · `/cv/` 11.563 · `/en/cv/` 11.590 B | handoff `t_e761c8c2` (verifikasi edge) |
| 404 kustom untuk path asing | 9.219 B (status 404) | idem |
| File 403/410/500/502/503 ada | 200 saat handoff `t_e761c8c2`; setelah `error_page` terpasang (28 Des) file-nya `internal` — akses langsung → 404 | handoff `t_e761c8c2` + `t_54af6583` |
| nginx `error_page` 6 kode | terpasang 28 Des (`fcf8faa`); lokal: 403 9.150 · 410 9.108 · 500 9.204 · 502 9.192 · 503 9.232 B status sesuai kode; edge: 403/410/500/503/404 lolos, **502 dari origin diganti halaman Cloudflare (16 B)** | handoff `t_54af6583` |
| Terbaca tanpa JS | 5.345 char teks: nama, Kedaiin, MTCNA | idem |
| canonical + hreflang | absolut (`https://dasril.my.id/…`), `id`/`en`/`x-default` | idem + repo |
| Footer | hanya `© 2026 Muhammad Dasril Asdar` | idem + repo |
| Tautan sertifikat PDF | 6 tautan, 200; CV PDF 71.039 B | idem |
| CDN runtime | 0 — 5 file JS vendor + 3 lisensi di `assets/vendor/` | idem + repo |
| JS total gzip | 200.333 B (vendor 195.358 + site.js 4.975) | ukur `gzip -9` di VM103, 2026-12-28 |
| Transfer beranda (hitungan) | ±267 KB ≥980 px · ±129 KB <980 px | §2, belum audit |
| `prefers-reduced-motion` | blok `@media (prefers-reduced-motion: reduce)` ada (`site.css:255`) | repo |
| Kontras teks 4.5:1 | **belum diukur di K1** | menunggu audit `t_8f0b0aec` |
| Target 44 px | CSS: mayoritas `min-height:44px`; **`.lang a` `min-height:40px`** → perlu diukur | repo |
| Console error, overflow, Lighthouse | **belum diukur** | menunggu audit |

## 6. Isi proyek (daftar Sir, 2026-12-22 21:15)

Enam proyek, fakta dari CV + deskripsi repo; tanpa metrik karangan; tautan ke repo publik:

| # | Proyek | Peran / tahun | Tautan | Stack |
|---|---|---|---|---|
| 1 | Kedaiin POS | Pembuat produk POS · 2026 | `github.com/LIinz27/Kedaiin-release` (feed rilis; kode privat) | POS / Kedaiin-release |
| 2 | PC Monitor | Pemantau PC & server · 2026 | `github.com/LIinz27/pc-monitor` | TypeScript |
| 3 | Sceatt | Aplikasi keuangan pribadi Android · 2026 | `github.com/LIinz27/sceatt` | Rust / WebView |
| 4 | Race Engineer | Tool Python · tahun tidak dicantumkan | `github.com/LIinz27/race-engineer` | Python |
| 5 | Hyundai MKS | Magang PT Sinar Galesong Pratama · 2024 | `github.com/LIinz27/hyundaimks` | PHP / Laravel |
| 6 | Code-Turnitin | Fullstack developer, skripsi · 2025-2026 | `github.com/LIinz27/Code-Turnitin` | Python / Flask / Tailwind CSS / Alpine.js |

Catatan: proyek 1–4 belum ada di CV tertulis (sumber: daftar Sir); proyek 5–6 dari CV.

## 7. Terbuka

- **Audit `t_8f0b0aec` sedang berjalan** (mulai 2026-12-28). Semua butir "belum diukur" di §5 ditutup oleh kartu itu.
- `.lang a` `min-height:40px` — di bawah target 44 px; ukur di audit sebelum diperbaiki.
- Beranda ≥980 px di atas target G-09 (hitungan ±267 KB, target 250 KB, batas keras 400 KB). Keputusan naik/tidak dicatat dengan angka audit.
- 502 dari origin lewat edge Cloudflare diganti halaman Cloudflare (paket Free) — ADR-13; 502/503 yang lahir di edge juga.
- Foto profil: K1 tidak memakai foto (media utamanya topologi 3D); `profil-2026-12.jpeg` tetap ada di vault bila nanti perlu.
- Klaim di tabel 1.2 (per animasi) belum diuji satu per satu.

## 8. Sejarah versi (ringkas)

- **v1 — 2026-12-22** (commit `ab70583`): 3 varian — V1 Topologi (`#5FE0A8`), V2 Log Lapangan (`#FFB454`), V3 Papan Sistem (`#6CC7FF`). **Ditolak Sir** ("gak ada semua jelek terlalu template"); file `docs/mockup/varian-*.html` disimpan sebagai riwayat review.
- **v2 — 2026-12-22** (commit `2790109`, lalu `446bbcf`): 4 varian premium P1 Editorial Ivory, P2 Blueprint Charcoal, P3 Swiss Atelier, P4 Charcoal Ivory (dipilih Sir) → lalu P5 dua mode terang P1 / gelap P4 dengan toggle + `localStorage` (`mockup/premium-5.html`, `build_p5.py`). **Digantikan v3**; isi lengkap + matriks 14 animasi A1–A14 lama: `git show 446bbcf:docs/design.md`.
- **v3 — 2026-12-28** (dokumen ini): KONSTELASI HOP (K1), mode gelap saja, library vendor + build step (ADR-12), halaman error 6 kode (ADR-13).
