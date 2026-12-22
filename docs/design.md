# Design — Situs Portofolio Muhammad Dasril Asdar

| | |
|---|---|
| Versi | v2 — 2026-12-22 (redesign premium) |
| Penulis | rupa — v1 `t_ca658ba8` (ditolak Sir), v2 `t_28d2d6fb` |
| Sumber kebenaran isi | `docs/spec.md` (v1.1), `docs/adr.md`, CV `/home/liinz/vault/Projects/karier/cv/cv-dasril-2026-11.md` (draf 2026-12-03), `docs/riset-desain.md` (t_0b8ae991), daftar 6 proyek dari Sir (via direktur, 2026-12-22 21:15) |
| Status | **P4 · Charcoal Ivory dipilih Sir (20:35) sebagai dasar.** P1–P3 tetap tersedia sebagai pembanding. |
| Mockup v2 | `docs/mockup/premium-1.html` … `premium-4.html` |
| Screenshot v2 | `docs/mockup/shots/premium-N-1440.png`, `premium-N-390.png` (N=1..4) |
| Rekaman scroll v2 | `docs/mockup/shots/premium-N-scroll.mp4` (1280×720, 25 fps, 16–17 dtk, tanpa audio) |
| Mockup v1 | `docs/mockup/varian-1-topologi.html`, `varian-2-log-lapangan.html`, `varian-3-papan-sistem.html` — **ditolak Sir**, disimpan sebagai riwayat review |

## 0. Brief, ditulis ulang 8 baris

1. Pembaca: perekrut HRD (10–30 dtk: nama, posisi, lokasi, unduh CV) dan lead IT/infra (butuh bukti: sertifikasi, angka lapangan, proyek).
2. Nilai jual: teknisi jaringan & infrastruktur bersertifikat MTCNA yang juga menulis kode.
3. Isi dari CV apa adanya: 100+ titik CCTV, 20–40 kasus PC, IPK 3.61, MTCNA 2602NA6309; 6 proyek dari daftar Sir — angka tidak dibulatkan, tidak ada metrik karangan.
4. Dua bahasa ID/EN (default ID) lewat toggle JS yang berfungsi; di situs final jadi dua halaman (ADR-03).
5. Tanpa foto, tanpa request ke domain luar saat dimuat; font sistem/ter-embed (WOFF2 base64 di dalam HTML).
6. Arahan Sir: **mewah, memanjakan mata, bukan template** — tipografi display besar, ruang kosong luas, palet tenang + satu aksen metalik, garis rambut, grain halus, gerak lambat sinematik. Hindari: grid kartu seragam, neon, badge kapsul, emoji, gradient ungu-biru.
7. Animasi kini **diminta** (non-goal "animasi berat" di spec diamandemen di kartu terpisah): JS vanilla sendiri, progressive enhancement — konten terbaca penuh tanpa JS; `prefers-reduced-motion` mematikan semua animasi.
8. Keputusan rasa visual ada di Sir — dokumen ini menyediakan pilihan + angka, bukan selera penulis.

## 1. Arah visual

### 1.1 Premium v2 (kartu `t_28d2d6fb`)

Keempat varian memakai isi yang sama (satu sumber: `common.py` — pasangan string ID/EN, termasuk 6 proyek), engine animasi yang sama (`ENGINE_JS`), dan gerbang yang sama. Yang berbeda adalah rasa, permukaan, dan kombinasi font.

| | P1 · Editorial Ivory | P2 · Blueprint Charcoal | P3 · Swiss Atelier | **P4 · Charcoal Ivory (pilihan Sir)** |
|---|---|---|---|---|
| Rasa | editorial cetak di kertas gading, hangat | blueprint teknis di arang dingin, mono | Swiss poster: serif raksasa + vermilion di kertas | **arang hangat + serif gading + aksen ember; dasar P2 + lapisan P1** |
| Permukaan | `#F3EFE6` | `#0B0C0B` | `#F2EEE6` | `#0C0B09` |
| Tinta utama | `#191612` | `#ECE8DF` | `#16140F` | `#F3EDE1` |
| Aksen | `#8E4F22` (ember tua) | `#D8B26A` (champagne) | `#BE3D22` (vermilion) | `#DCA96E` (ember champagne) |
| Display / body / label | Fraunces 600 / Inter 400 / JetBrains Mono 400 | IBM Plex Mono 600 (display + label) / Manrope 500 / IBM Plex Mono 400 | Cormorant Garamond 500 / Manrope 500 / IBM Plex Mono 400+600 | Fraunces 600 / Inter 400 / IBM Plex Mono 400 |
| Navigasi | masthead + baris indeks + 5 anchor + toggle bahasa | bar sticky + 5 anchor bernomor + toggle + progress bar baca | bar aturan + 5 anchor bernomor + toggle + progress bar | bar sticky + 5 anchor + toggle + progress bar (dari P2) |
| Signature | nama serif raksasa + ledger angka di bawah garis rambut | diagram topologi digambar stroke demi stroke + spotlight kursor + jam WITA | nama Cormorant selebar halaman + segel monogram berputar + aksen vermilion | diagram topologi stroke-draw + spotlight + nama serif gading + ruang kosong luas |
| Hero | nama 2 baris, role, 2–3 CTA, plate data | split: mono name kiri / diagram berbingkai kanan | nama 2 baris + segel berputar + ledger | split: serif name kiri / diagram berbingkai kanan |
| Proyek | daftar baris (indeks · isi · tahun) | 3 kartu grid + tilt | 3 kartu grid + tilt | 3 kartu grid + tilt |
| Font embedded | 3 WOFF2 | 3 WOFF2 | 4 WOFF2 | 3 WOFF2 |
| Status | alternatif | alternatif | alternatif | **dipilih Sir** |

Catatan P4: dasar P2 (arang, mono untuk label, diagram topologi, spotlight kursor) + lapisan P1 (Fraunces untuk nama & headline, aksen hangat, ruang kosong lebih lega `--wrap:1200px`, `--gap-col:clamp(28px,5vw,72px)`).

### 1.2 Varian v1 — **ditolak Sir**

Ketiganya (V1 Topologi hijau sinyal `#5FE0A8`, V2 Log Lapangan amber `#FFB454`, V3 Papan Sistem biru `#6CC7FF`) ditolak Sir 2026-12-22: *"gak ada semua jelek terlalu template"*. File HTML + screenshot tetap di repo sebagai riwayat review; token & angka v1 tidak dipakai lagi (tersimpan di riwayat git dokumen ini).

## 2. Token per varian (v2)

Semua nilai diambil dari blok `:root` masing-masing file (`grep ':root' docs/mockup/premium-N.html`).

| Token | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| `--paper` / `--bg` | `#F3EFE6` | `#0B0C0B` | `#F2EEE6` | `#0C0B09` |
| `--paper-2` / `--bg-2` | `#ECE6D9` | `#101210` | `#EAE5DA` | `#12110E` |
| `--surface` | — | `#131613` | — | `#16140F` |
| `--ink` | `#191612` | `#ECE8DF` | `#16140F` | `#F3EDE1` |
| `--ink-2` | `#3F3A31` | `#B9B5AA` | `#3E3A32` | `#C5BCA9` |
| `--ink-3` | `#5B5447` | `#A8A192` | `#6C6658` | `#A79E8D` |
| `--line` | `rgba(25,22,18,.16)` | `rgba(236,232,223,.11)` | `rgba(22,20,15,.13)` | `rgba(243,237,225,.10)` |
| `--line-2` | `rgba(25,22,18,.34)` | `rgba(236,232,223,.26)` | `rgba(22,20,15,.32)` | `rgba(243,237,225,.24)` |
| `--accent` | `#8E4F22` | `#D8B26A` | `#BE3D22` | `#DCA96E` |
| `--accent-strong` | `#723C16` | `#E9C985` | `#9E3019` | `#EBC38D` |
| `--accent-ink` | `#F8F3E9` | `#191408` | `#F8F3E9` | `#1B1206` |
| `--wrap` | 1240px | 1240px | 1280px | 1200px |
| `--gap-col` | clamp(24px,4vw,56px) | clamp(24px,4vw,56px) | clamp(24px,4vw,56px) | clamp(28px,5vw,72px) |
| `--fs-6` (h1) | clamp(2.9rem,8.4vw,7.9rem) | clamp(2.55rem,6.4vw,5.9rem) | clamp(3rem,10.4vw,9.6rem) | clamp(2.8rem,7.6vw,7rem) |
| `--ease` | `cubic-bezier(.16,1,.3,1)` | sama | sama | sama |

Aturan pakai:
- Satu aksen per halaman. Aksen hanya untuk: tombol primer, toggle bahasa aktif, nomor seksi/indeks, garis aturan & node diagram, tautan repo/underline, penanda daftar, cincin fokus.
- Font ter-embed sebagai `data:font/woff2` (3–4 file per varian, lisensi OFL disalin di `fonts/OFL-*.txt` kerja). Tanpa Google Fonts/CDN.
- `overflow-x: clip` di `html`+`body`; `:focus-visible{outline:2px solid var(--accent);outline-offset:3px}`; grain overlay `body::before` (SVG feTurbulence data URI, opacity ≤ .05).
- Spacing hanya dari skala 4px (sloplint gate 24b).

## 3. Komponen inti (v2)

Kelas stabil yang dipakai keempat varian (P4 = acuan implementasi):

| Komponen | Kelas | State | Catatan |
|---|---|---|---|
| Tombol aksi | `.btn.btn-primary` | default · hover (`--accent-strong`) · active (turun 1px) · focus-visible · disabled (opacity .45) | ≥48px tinggi |
| Toggle bahasa | `.lang > button[data-lang-btn]` | default `--ink-3` · hover `--ink` · `[aria-pressed=true]` latar `--accent` · focus-visible | 44×44 px; klik tukar `html lang` + `aria-label` `data-en-aria` |
| Nav anchor | `.nav a` | default `--ink-3` · hover `--ink` · focus-visible | ≥44px tinggi; mobile wrap 2 baris ≤720px |
| Tautan teks | `.ul-link`, `.proj-link`, `.contact-mail`, `.contact-links a` | underline animasi (scaleX) / border-bottom · hover aksen | ≥44px tinggi |
| Kartu proyek | `.proj-row` (+`data-tilt`) | hover 3D tilt halus (`--rx/--ry`), border-top aksen | 6 proyek dari daftar Sir, tautan repo publik |
| Metrik | `.stat` (`data-count`) | angka naik saat terlihat (`tabular-nums`) | 4 kolom desktop, 2×2 ≤720px |
| Diagram topologi | `.topo` + `.topo-m` (mobile) | path `stroke-dashoffset` draw + node stagger | SVG inline, label dua bahasa via `<tspan class=l-id/l-en>` |
| Pita stack | `.marquee .mq-track` | scroll 48–56 dtk linear, pause saat hover | `aria-hidden`, duplikat grup untuk loop |
| Data sheet | `.sheet` (P2/P3/P4) | statis | 6 baris fakta dari CV |

## 4. Matriks animasi

Engine: `ENGINE_JS` (vanilla, tanpa library) — `IntersectionObserver` (`threshold .18`), `requestAnimationFrame`, `matchMedia('(prefers-reduced-motion: reduce)')`. Easing semua `cubic-bezier(.16,1,.3,1)` (`--ease`); durasi 0.6–1.3 s; tanpa bounce. Setiap animasi adalah lapisan di atas konten yang sudah ada di DOM (progressive enhancement): tanpa JS, `html.js` tidak ada sehingga transform/opacity awal tidak berlaku.

| # | Animasi | Trigger | Durasi | Easing | Fallback reduced-motion | Varian |
|---|---|---|---|---|---|---|
| A1 | Hero staggered reveal: eyebrow → h1 (kata naik dari mask `.w > .wi`) → role → CTA | saat load (`[data-hero].is-in`, delay `--rd` .08–.56s) | 1.05–1.15 s per kata | `--ease` | transform none, opacity 1 | P1 P2 P3 P4 |
| A2 | SVG topologi: garis gambar diri (`pathLength=1`, `stroke-dashoffset 1→0`) lalu node muncul berurutan (`translateY 7px → 0`) | `is-in` saat plate masuk viewport (IO) | 1.25–1.3 s + node .8–.85 s, delay .05–1.2 s | `--ease` | dashoffset 0, opacity 1 | P1 P2 P3 P4 |
| A3 | Scroll reveal per seksi (`[data-reveal]` naik 18–20px + fade) | IO, sekali jalan (`unobserve`) | .9–1.0 s | `--ease` | transform none, opacity 1 | P1 P2 P3 P4 |
| A4 | Garis aturan menggambar (`[data-rule] scaleX 0→1`) | `is-in` seksi | 1.1–1.2 s | `--ease` | scaleX 1 | P1 P2 P3 P4 |
| A5 | Counter angka (100+, 20–40, 3.61, MTCNA) | `[data-counts]` masuk viewport | 1.4 s rAF | ease-out quad | angka final langsung | P1 P2 P3 P4 |
| A6 | Parallax halus (plate diagram & segel, ≤10–16px) | scroll rAF (passive) | — | linear ter-clamp | Elemen diam | P1 P2 P3 P4 |
| A7 | Hover tilt kartu proyek (`perspective(900px) rotateX/Y ≤ ±6°`) | pointermove di kartu | .6 s | `--ease` | transform none | P1 P2 P3 P4 |
| A8 | Underline tautan (scaleX / border-bottom) | hover / focus-visible | .5–.62 s | `--ease` | langsung | P1 P2 P3 P4 |
| A9 | Marquee pita stack/sertifikasi (translateX -50%, loop) | CSS animation, otomatis | 48–56 s loop | linear | animasi mati | P1 P2 P3 P4 |
| A10 | Progress bar baca (scaleX mengikuti scroll) | scroll rAF | — | linear | disembunyikan | P2 P3 P4 |
| A11 | Spotlight kursor (radial gradient mengikuti pointer) | pointermove | .9 s fade | `--ease` | disembunyikan | P2 P4 |
| A12 | Jam WITA (`data-clock`, "21:05 WITA") | setInterval 30 dtk | — | — | tetap teks awal | P2 P3 P4 |
| A13 | Segel monogram berputar 360° | CSS animation | 64 s loop | linear | animasi mati | P3 |
| A14 | Drift glow/aurora latar (radial, translate 2–3% + scale 1.05) | CSS animation alternate | 38–44 s | ease-in-out | animasi mati | P2 P3 P4 |

Total per varian: P1 = A1–A9 (9), P2 = A1–A12 + A14 (13), P3 = A1–A10, A12–A14 (13), P4 = A1–A12 + A14 (13) — semuanya ≥ 6.

Catatan kejujuran: `data-clock` memperbarui teks jam WITA pakai `toLocaleTimeString('id-ID',{timeZone:'Asia/Makassar'})`; tanpa JS tetap terbaca "WITA" (teks statis dari server). Semua `transition`/`animation` juga dimatikan lewat blok `@media (prefers-reduced-motion: reduce)` di CSS, bukan hanya di JS.

## 5. Viewport & breakpoint

| | P1 | P2 | P3 | P4 |
|---|---|---|---|---|
| Grid hero → 1 kolom | ≤980 | ≤980 | ≤980 | ≤980 |
| Nav mobile | ≤720 (wrap) | ≤720 (wrap) | ≤720 (wrap) | ≤720 (wrap) |
| Diagram mobile (`.topo-m` vertikal) | ≤640 | ≤640 | ≤640 | ≤640 |
| Grid proyek → 1 kolom | ≤980 | ≤980 | ≤980 | ≤980 |
| Metrik 2×2 | ≤720 | ≤720 | ≤720 | ≤720 |

Rentang wajib 360–1920 px; screenshot serah 1440×900 + 390×844; rekaman 1280×720.

## 6. Checklist audit angka (terukur, Chromium headless, file lokal)

Alat: `node audit.js premium-N.html` (puppeteer-core + chrome-nosandbox), `sloplint … --scope page`, `ffprobe`. Output mentah: `shots/audit-premium-N.json` di workspace kerja (tidak di-commit).

### 6.1 Gerbang angka

| Gerbang | Target | P1 | P2 | P3 | P4 |
|---|---|---|---|---|---|
| Request ke domain luar saat muat | 0 | 0 | 0 | 0 | 0 |
| Overflow horizontal 360/390/768/1024/1440/1920 | 0 px | 0 | 0 | 0 | 0 |
| Teks kontras < AA (WCAG 2.x) | 0 elemen | 0 | 0 | 0 | 0 |
| Kontras terendah terukur | ≥4.5:1 | 5.13 | 7.33 | 4.54 | 7.12 |
| Target sentuh <44 px (1440 & 390) | 0 | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 |
| Terbaca tanpa JS (elemen tersembunyi CSS) | 0 | 0 (623 kata) | 0 (651) | 0 (651) | 0 (646) |
| Animasi/transisi aktif saat reduced-motion | 0 | 0 | 0 | 0 | 0 |
| `stroke-dashoffset` saat reduced-motion | 0 | 0 | 0 | 0 | 0 |
| Berat beranda (target mockup ≤400 KB) | ≤400 KB | 141.259 B | 117.118 B | 147.546 B | 132.071 B |
| sloplint FAIL / REFLEX | 0 FAIL | 0 / 0 | 0 / 0 | 0 / 2 | 0 / 0 |
| sloplint WARN | dicatat | 3 | 3 | 3 | 3 |

WARN sloplint ketiga varian = gate floor 58 (jumlah kata halaman >450 karena isi CV dua bahasa dalam satu DOM; paragraf hero 14 kata). Tidak ditutup tanpa memotong isi CV; di situs final (satu bahasa per halaman) diukur ulang. REFLEX P3 (2): label mono pada `.hero-kicker`/`.idx` — disengaja sebagai suara teknis Swiss; bukan FAIL.

### 6.2 Uji tanpa JS

Salinan tiap HTML dengan `<script>` dibuang, dimuat ulang: 0 elemen `[data-reveal]`/`.wi`/`[data-rule]` tertinggal transparan, nama "Muhammad … Asdar", email, dan daftar proyek (Kedaiin, Code-Turnitin) ada di teks. Semua konten terlihat karena aturan awal hanya berlaku di bawah `html.js`.

### 6.3 Uji `prefers-reduced-motion: reduce` (emulasi media)

42–43 elemen sampel per varian: `animationName` = none (0 aktif), `transitionDuration` = 0s (0 aktif), opacity < 1 = 0, `stroke-dashoffset` = 0px (garis penuh). Ditambah CSS `@media (prefers-reduced-motion: reduce)` mematikan `animation`/`transition` dan `scroll-behavior:auto`.

### 6.4 Rekaman scroll

| File | Durasi | Resolusi | FPS | Ukuran | Audio |
|---|---|---|---|---|---|
| `premium-1-scroll.mp4` | 16.9 s | 1280×720 | 25 | 1.32 MB | tidak ada |
| `premium-2-scroll.mp4` | 16.9 s | 1280×720 | 25 | 1.40 MB | tidak ada |
| `premium-3-scroll.mp4` | 16.9 s | 1280×720 | 25 | 1.29 MB | tidak ada |
| `premium-4-scroll.mp4` | 17.0 s | 1280×720 | 25 | 1.33 MB | tidak ada |

Cara: CDP `Page.startScreencast` (JPEG q70) + scroll rAF halus 16 dtk, lalu `ffmpeg` h264 CRF 27 `yuv420p` `+faststart`. Semua ≤3 MB. Frame sampel 1/5/10/15 dtk diperiksa visual: hero → seksi tengah → proyek → kontak, tanpa frame kosong.

### 6.5 Screenshot

| File | Viewport | Ukuran |
|---|---|---|
| `premium-1-1440.png` / `premium-1-390.png` | 1440×900 / 390×844 | 414 KB / 132 KB |
| `premium-2-1440.png` / `premium-2-390.png` | sama | 241 KB / 140 KB |
| `premium-3-1440.png` / `premium-3-390.png` | sama | 204 KB / 121 KB |
| `premium-4-1440.png` / `premium-4-390.png` | sama | 224 KB / 140 KB |

## 7. Isi proyek (daftar Sir, 2026-12-22 21:15)

Enam proyek, fakta dari CV + deskripsi repo; tanpa metrik karangan; tautan ke repo publik:

| # | Proyek | Peran / tahun | Tautan | Stack |
|---|---|---|---|---|
| 1 | Kedaiin POS | Pembuat produk POS · 2026 | `github.com/LIinz27/Kedaiin-release` (feed rilis; kode privat) | POS / Kedaiin-release |
| 2 | PC Monitor | Pemantau PC & server · 2026 | `github.com/LIinz27/pc-monitor` | TypeScript |
| 3 | Sceatt | Aplikasi keuangan pribadi Android · 2026 | `github.com/LIinz27/sceatt` | Rust / WebView |
| 4 | Race Engineer | Tool Python · tahun tidak dicantumkan | `github.com/LIinz27/race-engineer` | Python |
| 5 | Hyundai MKS | Magang PT Sinar Galesong Pratama · 2024 | `github.com/LIinz27/hyundaimks` | PHP / Laravel |
| 6 | Code-Turnitin | Fullstack developer, skripsi · 2025-2026 | `github.com/LIinz27/Code-Turnitin` | Python / Flask / Tailwind CSS / Alpine.js |

Catatan: proyek 1–4 belum ada di CV tertulis (sumber: daftar Sir); proyek 5–6 dari CV. Semua tautan publik saat kartu ini dikerjakan.

## 8. Serah terima ke implementer

1. Acuan implementasi: **`docs/mockup/premium-4.html`** (pilihan Sir). Ambil blok `:root` dan aturannya apa adanya; jangan menulis ulang nilai hex/px.
2. Kelas komponen stabil: `.btn.btn-primary`, `.lang button[data-lang-btn]`, `.nav a`, `.ul-link`, `.proj-row[data-tilt]`, `.proj-link`, `.stat[data-count]`, `.topo`/`.topo-m`, `.sheet`, `.marquee/.mq-track`, `.foot`.
3. Di situs final (ADR-03): dua halaman per bahasa, bukan toggle JS. Pertahankan `ENGINE_JS` hanya bila tetap vanilla & progressive enhancement; hapus blok toggle bahasa, pakai `html lang="en"` + `hreflang`.
4. Animasi hanya lapisan: jangan pernah menaruh konten dalam keadaan `opacity:0` di CSS dasar tanpa guard `html.js`. Jaga `@media (prefers-reduced-motion: reduce)` dan blok `@media (max-width:640px)` untuk `.topo-m`.
5. Font: embed WOFF2 OFL seperti di mockup (atau self-host); jangan ganti ke Google Fonts CDN.
6. Path CV di CTA: `assets/cv/cv-dasril-2026-11.pdf` (sesuai `docs/spec.md` §2). Mockup memakai path ini; file PDF belum ada di repo.
7. Foto belum ada; jangan tambah stok/avatar.
8. Target situs final tetap ≤250 KB beranda (spec). Mockup 117–148 KB karena font ter-embed; di situs final font bisa di-cache terpisah.

## 9. Terbuka

- Pilihan final sudah P4; P1–P3 tetap ada bila Sir ingin membandingkan detail.
- Halaman `/cv/` dan `/proyek/` belum dimockup (tunggu implementasi).
- `docs/spec.md` non-goal "animasi berat" perlu diamandemen di kartu terpisah (bukan di sini).
- Tahun Race Engineer belum ada di sumber — ditampilkan tanpa tahun di mockup.
