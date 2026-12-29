# Desain Interaktif — 3 Kandidat untuk dasril.my.id

| | |
|---|---|
| Versi | v1 — 2026-12-28 |
| Penulis | rupa (kartu `t_c1efbac8`), input `docs/riset-interaktif.md` (v2, `t_8b1dcb17`) + `docs/design.md` |
| Status | **Menunggu pilihan Sir.** Belum ada yang diimplementasikan ke situs live (`index.html`, `assets/`, VM app tidak disentuh). |
| Mockup | `docs/mockup/interaktif-1.html`, `-2.html`, `-3.html` + `interaktif-<n>-error.html` (6 file) |
| Screenshot | `docs/mockup/shots/interaktif-<n>-desktop.png` (1280×800), `interaktif-<n>-mobile.png` (390×844), `interaktif-<n>-404.png` (1280×800) |
| Alat | Chromium 145.0.7632.6 headless (`--use-angle=swiftshader --enable-unsafe-swiftshader`), puppeteer-core 26, sloplint (hallmark) |

## 0. Brief, ditulis ulang 8 baris

1. Situs portofolio statis dasril.my.id (nginx di VM app + Cloudflare Tunnel); semua halaman: Home ID/EN, Proyek ID/EN, CV ID/EN, plus 404/403/410/500/502/503.
2. Sir minta situs **lebih interaktif**; batasan lama (0 request eksternal, tanpa library, ≤100 KB, tanpa foto) sudah dicabut.
3. Deliverable kartu ini: **3 kandidat bernama** — beda visual DAN beda interaksi — untuk dipilih Sir; implementasi menyusul di kartu lain.
4. Syarat mutlak: mockup **benar-benar jalan** di browser (boleh CDN) dan bisa dirender jadi PNG.
5. Isi = konten nyata situs sekarang (nama, ringkasan, Prima Karya, 6 proyek, 5 sertifikasi, 4 grup keahlian, pendidikan, bahasa) — tanpa metrik karangan.
6. Foto profil `profil-2026-12.jpeg` (1,65 MB) dipakai di kandidat 2 & 3 dan di-resize ke 440×519 px / 16,4 KB.
7. Halaman error memakai **sistem desain kandidat yang sama** (token, font, header, footer, gerak) — satu templat, satu aksen traceroute, pemilih kode.
8. Keputusan rasa ada di Sir; dokumen ini menyediakan 3 pilihan jelas berbeda + angka terukur.

## 1. Tiga kandidat — ringkasan satu baris

| # | Nama | 1 baris | Palet | Interaksi utama | Library |
|---|---|---|---|---|---|
| 1 | **KONSTELASI HOP** | Topologi jadi dunia 3D: 12 node ringkas di kanvas WebGL, kursor mengarahkan kamera, gulir mendorong kamera dan menyalakan hop satu per satu. | Gelap (P4 Charcoal Ivory) | WebGL Three.js, pin+scrub GSAP, Lenis, kursor cincin, SplitText | Three.js 0.188.0, GSAP 3.15.1 (core+ScrollTrigger+SplitText), Lenis 1.3.32 |
| 2 | **TEROWONGAN PAKET** | Cerita gulir lima bab: foto profil berbingkai, tipografi serif raksasa dengan SplitText, bab Keahlian ber-scrub horizontal, penanda paket di rel bab bawah. | Terang (P1 Editorial Ivory) | Scroll storytelling GSAP ScrollTrigger (pin), horizontal scrub, SplitText, magnet CTA | GSAP 3.15.1 (core+ScrollTrigger+SplitText) |
| 3 | **MEJA OPERATOR** | Situs terasa seperti alat: papan jack 6 port proyek, kabel yang bisa ditarik dan nyambung magnetis ke port lalu membuka drawer, kursor berlabel, suara klik setelah dinyalakan. | Terang (P1) + permukaan mesin | Drag-snap kabel, drawer, kursor berlabel, audio WebAudio, preloader ≤1 dtk, View Transitions API | GSAP 3.15.1 (core+ScrollTrigger) |

Ketiganya memakai font yang sama dengan situs sekarang: Fraunces 600 (display), Inter 400 (body), IBM Plex Mono 400 (label teknis), ter-embed WOFF2 (OFD/OFL, 56.408 B total, sama dengan `assets/fonts/`).

### Tabel perbandingan

| Kriteria | 1 · KONSTELASI HOP | 2 · TEROWONGAN PAKET | 3 · MEJA OPERATOR |
|---|---|---|---|
| Rasa | Gelap, sinematik-teknis, "wow" sejak pandangan pertama | Terang editorial cetak, hangat, bercerita | Terang densitas alat, taktil, seperti panel meja kerja |
| Pembaca HRD 10–30 dtk | Nama, role, CTA CV semua di lipatan; topologi di kanan | Nama, role, CTA CV, foto, 4 angka di lipatan | Nama, role, CTA CV, patch panel di lipatan |
| Interaksi khas | Kursor mengarahkan kamera 3D; gulir = hop topologi (hop 1/6 → 6/6) + panel fakta | 5 bab; bab 2 di-scrub horizontal; penanda paket bergerak di rel | Tarik kabel ke port → drawer proyek terbuka; suara opsional; kursor berlabel |
| Halaman Proyek / CV | View dalam file yang sama (lembar mockup), tema gelap sama | View yang sama, tema terang | View yang sama, tab di bar |
| Halaman error | Sama gelap, aksen traceroute SVG, 1 efek dash | Sama terang kertas, traceroute SVG | Sama terang meja, traceroute SVG kotak |
| JS library (gzip, terukur) | 477,5 KB via CDN (Three 420,4 + GSAP 50,1 + Lenis 7,0) · bisa turun ke ±190 KB kalau di-bundle tree-shake | 50,1 KB | 46,4 KB |
| JS sendiri (gzip) | 15,6 KB | 30,1 KB | 31,9 KB |
| Berat file mockup | 149,9 KB (77,3 KB gzip), tanpa foto | 160,2 KB (90,8 KB gzip), + foto 16,4 KB | 171,2 KB (93,4 KB gzip), + foto 16,4 KB |
| Media | tidak ada foto (topologi = medianya) | 1 foto profil | 1 foto profil (kartu operator) |
| Risiko (info) | GPU/baterai HP, WebGL gagal, byte CDN Three besar; fallback SVG wajib | Pin + scrub menyita gulir 2 layar; 49 KB JS | Banyak kontrol → a11y; drag butuh pointer; sediakan klik/keyboard |
| Paling cocok kalau Sir… | ingin kesan pertama "ini bukan template" | ingin bercerita bertahap dengan foto | ingin situs terasa seperti alat kerja |

## 2. Kandidat 1 — KONSTELASI HOP

**Arah + alasan (1 kalimat):** topologi jaringan yang selama ini cuma SVG garis — inti identitas "teknisi jaringan yang juga menulis kode" — dijadikan dunia 3D yang bereaksi terhadap kursor dan gulir, sehingga bukti kompetensi sekaligus jadi pengalaman pertama.

**Token warna (P4 Charcoal Ivory, sama dengan mode gelap situs):**

| Token | Nilai | Dipakai |
|---|---|---|
| `--bg` / `--bg-2` / `--surface` | `#0C0B09` / `#12110E` / `#16140F` | latar, pita, node topologi |
| `--fg` / `--fg-2` / `--muted` | `#F3EDE1` / `#C5BCA9` / `#A79E8D` | headline / body / label |
| `--rule` / `--rule-2` / `--stroke` | `rgba(243,237,225,.10)` / `.24` / `#8C8371` | garis dekoratif vs garis informasi (node, underline, border) |
| `--accent` / `--accent-strong` / `--accent-ink` | `#DCA96E` / `#EBC38D` / `#1B1206` | CTA, hop aktif, nomor seksi |
| `--glow` | `rgba(220,169,110,.12)` | cincin node, titik live |

**Token gerak:** `--ease: cubic-bezier(.16,1,.3,1)` (GSAP: `expo.out`); hover 120–250 ms; reveal 0,8–0,9 dtk; hero words 1,05 dtk; kamera lerp 0,055/frame (pointer) dan 0,08/frame (dolly); marquee 46 dtk linear; veil rute 0,28/0,36 dtk.

**Spesifikasi animasi:**

| # | Animasi | Pemicu | Durasi | Easing | Fallback `prefers-reduced-motion` |
|---|---|---|---|---|---|
| 1.1 | Nama hero 4 kata naik dari mask | load | 1,05 dtk, stagger 0,08, delay 0,10 | expo.out | langsung terlihat |
| 1.2 | Meta + role + CTA masuk | load | 0,8 dtk, stagger 0,06, delay 0,42 | expo.out | langsung terlihat |
| 1.3 | Pin hero 140% + dolly kamera `z 10,4→8,0`, `lookAt x 0,2→1,1` | ScrollTrigger `#stage`, `start top top`, `end +=140%`, scrub | — (scrub) | linear (scrub) | pin dilewati; SVG horizontal statis |
| 1.4 | Hop 1→6: node menyala berurutan mengikuti progres pin (warna `--stroke → --accent`, ring 1,42×, pulse sin 2,2 rad/s) | progres 1.3 | — | lerp 0,12/frame | node statis berwarna aksen |
| 1.5 | Hover/klik label node → node membesar 1,3×, panel "hop" menampilkan fakta CV node itu | pointer / klik label (`button`) | 0,15 lerp | expo.out | tetap bisa diklik (ganti teks) |
| 1.6 | Reveal seksi (`[data-reveal]` naik 18 px + fade) | ScrollTrigger `top 90%` | 0,9 dtk | expo.out | CSS `animation:none`, konten tampil |
| 1.7 | Judul seksi "Topologi yang saya pasang dan rawat." per kata (SplitText) | `top 84%` | 0,8 dtk, stagger 0,03 | expo.out | tampil |
| 1.8 | Tilt kartu proyek ±8°/±10° | pointermove di kartu | 0,6 dtk | expo.out | transform none |
| 1.9 | Kursor cincin 26 px, membesar 1,8× di atas tautan/tombol | pointermove, `(pointer:fine)` | 0,25 dtk (`scale`) | --ease | disembunyikan |
| 1.10 | Marquee stack 19 item | CSS animation, hover pause | 46 dtk loop | linear | animasi mati |
| 1.11 | Transisi antar view: veil `scaleY 0→1` dari bawah lalu `1→0` ke atas | klik lembar/nav | 0,28 + 0,36 dtk | expo.inOut / expo.out | ganti view instan |
| 1.12 | Jam WITA (sekali saat render) | render | — | — | teks "WITA" |

**Library (versi, lisensi, ukuran terukur 2026-12-28, [T]):**

| Library | Versi / URL | Lisensi | Raw → gzip-9 | Dipakai untuk |
|---|---|---|---|---|
| GSAP core | 3.15.1 `cdn.jsdelivr.net/npm/gsap@3.15.1/dist/gsap.min.js` | "Standard no-charge" — gratis untuk komersial (gsap.com/pricing) | 73.357 → 28.415 B (28,4 KB) | timeline, tween, quickTo, ticker |
| GSAP ScrollTrigger | 3.15.1 `.../ScrollTrigger.min.js` | sama | 44.683 → 18.034 B (18,0 KB) | pin, scrub, reveal |
| GSAP SplitText | 3.15.1 `.../SplitText.min.js` | sama | 7.955 → 3.657 B (3,7 KB) | judul seksi per kata |
| Lenis | 1.3.32 `cdn.jsdelivr.net/npm/lenis@1.3.32/dist/lenis.min.js` | MIT | 24.636 → 6.965 B (7,0 KB) | smooth scroll (`respectReducedMotion` default) |
| Three.js | 0.188.0 `cdn.jsdelivr.net/npm/three@0.188.0/build/three.module.js` + `three.core.js` | MIT | 2.176.000 → 430.447 B (420,4 KB) — modul penuh lewat CDN, tanpa tree-shake | kanvas topologi 3D |

**Catatan ongkos jujur:** lewat CDN Three.js memuat `three.module.js` + `three.core.js` sekaligus = **420,4 KB gzip** (bukan 134,8 KB; angka 134,8 KB di riset §11.1 adalah hasil bundle tree-shake). Untuk implementasi produksi, vendor + bundle esbuild → ±134,8 KB gzip, total JS libs turun dari 477,5 KB ke ±190 KB gzip. Kalau Sir pilih kandidat ini, build step wajib.

**Ongkos byte mockup:** 153.468 B (149,9 KB), gzip 77,3 KB; CSS+font inline 92,3 KB; JS sendiri 56,0 KB (15,6 KB gzip); 3 font WOFF2 ter-embed; tanpa foto.

**Apa yang ditolak:** preloader >1 dtk; audio; scroll-jacking (gulir native yang menggerakkan kamera); teks di dalam 3D; >2.000 partikel (dunia pakai 300 titik debu); WebGL di layar <980 px (diganti SVG vertikal); kursor kustom di layar sentuh; tilt kartu di reduced-motion.

## 3. Kandidat 2 — TEROWONGAN PAKET

**Arah + alasan (1 kalimat):** situs dibaca seperti lima bab majalah — profil, keahlian, pengalaman, proyek, sertifikasi — dengan gulir yang menggerakkan cerita dan tipografi serif Fraunces yang menjadi pemeran utama, foto profil hanya muncul sekali sebagai pembuka.

**Token warna (P1 Editorial Ivory):**

| Token | Nilai | Dipakai |
|---|---|---|
| `--bg` / `--bg-2` / `--surface` | `#F3EFE6` / `#ECE6D9` / `#E7E0D1` | kertas, pita, panel |
| `--fg` / `--fg-2` / `--muted` | `#191612` / `#3F3A31` / `#5B5447` | headline / body / label |
| `--rule` / `--rule-2` / `--stroke` | `rgba(25,22,18,.16)` / `.34` / `#6B6355` | garis dekoratif / informasi |
| `--accent` / `--accent-strong` / `--accent-ink` | `#8E4F22` / `#723C16` / `#F8F3E9` | CTA, bab aktif, marker |

**Token gerak:** `--ease: cubic-bezier(.16,1,.3,1)`; hero 1,05 dtk; pin 110%; horizontal scrub `scrub:1`; chapter reveal 0,95 dtk; marquee 52 dtk; veil 0,28/0,36 dtk.

**Spesifikasi animasi:**

| # | Animasi | Pemicu | Durasi | Easing | Fallback RM |
|---|---|---|---|---|---|
| 2.1 | Nama hero 4 kata naik dari mask | load | 1,05 dtk, stagger 0,07, delay 0,10 | expo.out | tampil |
| 2.2 | Kicker + role + CTA | load | 0,85 dtk, stagger 0,07, delay 0,42 | expo.out | tampil |
| 2.3 | Foto berbingkai: fade + naik 24 px | load | 1,1 dtk, delay 0,35 | expo.out | tampil |
| 2.4 | Pin hero 110%: foto `scale 1→1,06`, nama `yPercent 0→-6` | ScrollTrigger `.ch1`, pin `.ch1-in`, scrub | — | linear (scrub) | pin dilewati |
| 2.5 | Bab 2 Keahlian: 4 panel di-scrub horizontal `x → -(scrollWidth - innerWidth + 40)`; isi panel masuk saat `containerAnimation` | `matchMedia('(min-width:900px)')`, pin `.ch2-in`, scrub 1 | — | linear (scrub) | ≤899 px: panel menumpuk vertikal |
| 2.6 | Judul bab & "Mari bicara." per baris (SplitText) | `top 86%` | 0,95 dtk, stagger 0,06 | expo.out | tampil |
| 2.7 | Reveal seksi (daftar keahlian, job, proyek, sertifikat) | `top 90%` | 0,9 dtk | expo.out | tampil |
| 2.8 | Pelacak bab: label `bab 0N / 05 · Nama` + titik rel `aria-current` | ScrollTrigger `top 45%` per seksi | — | — | tetap `bab 01`, rel bisa diklik |
| 2.9 | Penanda paket di rel bawah: `x = 0 → lebar garis rel` | scrub 0,4, `#profil top` → `.ch5 bottom` | — | linear (scrub) | diam di awal |
| 2.10 | Tombol magnet: ikut kursor maks ±18/±10 px | pointermove `(pointer:fine)` | tanpa transisi (langsung) | — | tidak aktif |
| 2.11 | Marquee 19 item | CSS, hover pause | 52 dtk loop | linear | mati |
| 2.12 | Veil transisi view | klik nav/lembar | 0,28 + 0,36 dtk | expo.inOut / expo.out | instan |

**Library:** GSAP 3.15.1 core + ScrollTrigger + SplitText = 50,1 KB gzip, lisensi sama dengan kandidat 1. Tanpa WebGL, tanpa smooth-scroll library (gulir native).

**Ongkos byte mockup:** 164.041 B (160,2 KB), gzip 90,8 KB; CSS+font 91,7 KB; JS sendiri 67,0 KB (30,1 KB gzip); foto 16,4 KB (JPEG 440×519, q76, dari `profil-2026-12.jpeg` 1,65 MB).

**Apa yang ditolak:** video >5 MB; autoplay bersuara; scroll-hijack (gulir tetap native, hanya di-pin); teks terpecah di paragraf (SplitText hanya judul); horizontal scrub di bawah 900 px; pin di reduced-motion; foto stok.

## 4. Kandidat 3 — MEJA OPERATOR

**Arah + alasan (1 kalimat):** membuat situs terasa seperti meja kerja teknisi — papan jack berisi enam proyek yang bisa "dicolok" dengan kabel, kartu operator berisi identitas dan angka, panel terminal untuk kontak — sehingga interaksi menjelaskan isi (enam proyek sebagai enam port), bukan hiasan.

**Token warna (P1 terang + bayangan alat):** sama dengan kandidat 2 untuk `--bg…--accent-ink`, ditambah `--shadow-1: rgba(25,22,18,.22)`, `--shadow-2: rgba(25,22,18,.3)` (bayangan plug). `--scrim: rgba(25,22,18,.45)` (latar drawer).

**Token gerak:** `--ease: cubic-bezier(.16,1,.3,1)`; hover 0,25–0,3 dtk; drawer 0,42 dtk; snap kabel 0,28 dtk; boot 0,9 dtk (auto) + fade 0,3 dtk; tape 44 dtk.

**Spesifikasi animasi:**

| # | Animasi | Pemicu | Durasi | Easing | Fallback RM |
|---|---|---|---|---|---|
| 3.1 | Preloader: bar 0→100%, teks "memuat antarmuka…", tombol "lewati", auto tutup 900 ms, sekali per sesi (`sessionStorage`) | load | 0,9 dtk + fade 0,3 | --ease | overlay tidak dirender; CSS fallback menyembunyikan sendiri di 1,25 dtk walau JS mati |
| 3.2 | Nama hero 3 kata + meta/role/CTA + papan jack + kartu operator | load | 0,95 / 0,85 / 1,0 dtk | expo.out | tampil |
| 3.3 | Reveal seksi | `top 92%` | 0,85 dtk | expo.out | tampil |
| 3.4 | Kabel drag: plug mengikuti pointer (`translate3d`), kabel kubik Bezier digambar ulang tiap gerak; port terdekat (<54 px) menyala `hot`; lepas → snap 0,28 dtk lalu drawer terbuka | pointerdown/move/up pada `#plug` (`setPointerCapture`) | 0,28 dtk (snap) | --ease | kabel tetap bisa diklik port (tombol) |
| 3.5 | Drawer proyek: `translateX 101%→0` + scrim opacity | klik port / snap kabel / Enter di port | 0,42 dtk (drawer), 0,3 dtk (scrim) | --ease | drawer langsung tampil |
| 3.6 | Tutup drawer: Escape, tombol ×, klik scrim (klik dalam 420 ms pertama diabaikan agar klik sintetis setelah drag tidak menutup) | event | 0,42 dtk | --ease | instan |
| 3.7 | Kursor cincin berlabel: "tarik" di plug, "buka" di port, "lepas" saat drag; membesar 1,75× di tautan/tombol | pointermove `(pointer:fine)` | 0,22 dtk (`scale`) | --ease | disembunyikan |
| 3.8 | Suara klik: WebAudio triangle 520–760 Hz, 40–70 ms, gain 0,02–0,035 | snap/klik setelah toggle "suara" dinyalakan (default mati) | ≤0,07 dtk | — | tidak ada audio |
| 3.9 | Transisi view: `document.startViewTransition()` native | klik tab | default browser (±0,25 dtk) | bawaan | ganti view instan |
| 3.10 | Jam WITA | `setInterval` 30 dtk | — | — | teks "WITA" |
| 3.11 | Tape stack berjalan | CSS, hover pause | 44 dtk loop | linear | mati |

**Library:** GSAP 3.15.1 core + ScrollTrigger = 46,4 KB gzip. Tanpa Lenis (gulir native). View Transitions API native 0 KB (Chrome/Edge 111+, Safari 18+, Firefox 144+).

**Ongkos byte mockup:** 175.254 B (171,1 KB), gzip 93,4 KB; CSS+font 96,2 KB; JS sendiri 73,4 KB (31,9 KB gzip); foto 16,4 KB.

**Apa yang ditolak:** preloader tanpa tombol lewati; kursor kustom di layar sentuh; audio autoplay; drag-only (semua port juga tombol yang bisa diklik + Enter); `transition: all`; memindahkan kabel dengan `left/top` (pakai `transform`).

## 5. Cakupan halaman — Home, Proyek, CV (ID + EN)

Karena satu kandidat = satu file HTML mandiri, keenam halaman hidup sebagai **tiga view × dua bahasa** di file yang sama, diganti lewat `lembar mockup` (tiga tombol) dan toggle `ID/EN`:

| Halaman di situs | View di mockup | URL mockup | Isi (konten nyata, 100%) |
|---|---|---|---|
| `/` | Beranda ID | `interaktif-<n>.html` | hero, 4 angka, ringkasan + 6 baris data CV, 4 grup keahlian, 2 pengalaman (Prima Karya, Sinar Galesong), 6 proyek, 5 sertifikat + pendidikan + bahasa, marquee, kontak |
| `/en/` | Beranda EN | `?lang=en` | terjemahan EN yang sama (dari `en/index.html`) |
| `/proyek/` | Proyek ID | `?view=proyek` | 6 proyek dengan paragraf panjang (dari `proyek/index.html`) |
| `/en/projects/` | Proyek EN | `?view=proyek&lang=en` | terjemahan (dari `en/projects/index.html`) |
| `/cv/` | CV ID | `?view=cv` | ringkasan, keahlian, pengalaman, 4 proyek CV (judul + angka dari `cv/index.html`), sertifikat, pendidikan, bahasa |
| `/en/cv/` | CV EN | `?view=cv&lang=en` | terjemahan (dari `en/cv/index.html`) |

Catatan implementasi: di situs final ini tetap **file statis terpisah** (Home, Proyek, CV masing-masing di `/`, `/proyek/`, `/cv/` + `/en/…`), bukan SPA; view switcher di mockup hanya alat review. Tiap kandidat memakai transisi antar-halaman: kandidat 1 & 2 veil 0,28/0,36 dtk, kandidat 3 View Transitions native.

## 6. Halaman error HTTP — 403, 404, 410, 500, 502, 503

**Aturan yang dipegang (dari Sir):** halaman error **wajib memakai sistem desain kandidat yang sama** — token, font, header/nav, footer, gerak — bukan konsep terpisah. Efek khas 404 cukup **satu aksen** di dalam sistem itu.

**Templat (sama untuk 6 kode, 3 kandidat):** header kandidat (brand, nav, toggle bahasa) → label status (`404 · Not Found`) → kode raksasa Fraunces → `<h1>` satu kalimat penyebab jujur → paragraf satu baris → 2–4 tautan pulih (Beranda, CV, Proyek, bahasa lain) → kotak rute `traceroute · 6 hop` → pemilih kode (mockup) + tombol **Matikan efek / Nyalakan efek** → catatan kecil → footer kandidat. `meta robots noindex`, `lang` mengikuti bahasa.

**Satu aksen:** garis rute 6 hop (SVG). Satu paket (dash `pathLength="100"`, `stroke-dasharray:14 86`) berjalan dari hop 1 dan **berhenti** di hop sesuai kode; hop setelahnya tetap titik kosong; ada penanda `× ‖ ∅ ↩ ○` dan label akhir. Durasi 2,8–3 dtk, linear, loop. Tombol "Matikan efek" menambah `.fx-off` → `animation:none`, garis penuh statis; `prefers-reduced-motion: reduce` melakukan hal sama.

| Kode | Arti | Judul ID / EN | Hop berhenti | Penanda | Label akhir ID / EN |
|---|---|---|---|---|---|
| **404** | Not Found | "Tidak ada rute ke alamat ini." / "There is no route to this address." | 4 | `×` | berhenti di hop 4 / stops at hop 4 |
| **403** | Forbidden | "Firewall menolak permintaan ini." / "The firewall refused this request." | 3 | `‖` | ditahan di gerbang / held at the gate |
| **410** | Gone | "Alamat ini sudah dihapus." / "This address has been removed." | 3 | `∅` | node dimatikan / node decommissioned |
| **500** | Internal Server Error | "Proses gagal di server." / "The process failed on the server." | 5 | `↩` | paket berbalik / packet returned |
| **502** | Bad Gateway | "Gateway tidak mendapat jawaban dari hulu." / "The gateway got no answer from upstream." | 5 | `○` | hulu diam / upstream silent |
| **503** | Service Unavailable | "Layanan sedang tidak tersedia." / "The service is unavailable right now." | 4 | `‖` | menunggu maintenance / waiting for maintenance |

Paragraf tiap kode ada di `interaktif-<n>-error.html` (pemilih kode menukar kode, judul, paragraf, akhir rute, dan penanda). Mockup menampilkan 404 saat dibuka; `?code=503` untuk kode lain; toggle `ID/EN` ada.

**Perbedaan aksen per kandidat (tetap 1 efek):**
- Kandidat 1 (gelap): hop = lingkaran, penanda di atas rel, garis aksen `#DCA96E`, kotak `--bg-2`.
- Kandidat 2 (terang kertas): hop = lingkaran kecil, penanda Fraunces (bukan mono), kotak bergaris `--rule-2`, dash 3 dtk.
- Kandidat 3 (meja): hop = kotak (jack), garis `stroke-linecap:butt`, penanda mono, kotak `--bg-2` bergaris.

**Catatan nginx (dipasang nanti, kartu implementasi):**

```nginx
error_page 400 /404.html;
error_page 403 /403.html;
error_page 404 /404.html;
error_page 410 /410.html;
error_page 500 502 503 /503.html;   # atau file per kode: /500.html /502.html /503.html
location = /404.html { internal; }
location = /403.html { internal; }
location = /410.html { internal; }
location = /500.html { internal; }
location = /502.html { internal; }
location = /503.html { internal; }
# uji 403/410/503 tanpa menunggu insiden:
# location = /uji-403 { return 403; }
# location = /uji-503 { return 503 "maintenance"; }
```

- `error_page 404` sudah jalan sekarang (nginx di VM app); kode lain ditambah per baris di atas — file statis biasa (`/404.html`, `/403.html`, …) dirender dari templat, **tanpa JS wajib** (HTML jadi memuat kode, judul, paragraf, rute statis).
- **Status HTTP harus benar**: 404 mengembalikan 404, bukan 200 (riset §12.1: 3 dari 12 referensi salah soft-404). Jangan menaruh halaman error di route yang di-`rewrite` ke 200.
- **Batas Cloudflare Free** (riset §12.3): 502/503 yang lahir di edge Cloudflare (tunnel mati) tidak bisa memakai halaman kita di paket Free — pengunjung melihat halaman Cloudflare 1033. Yang bisa memakai templat kita: 404/403/410, 500 (uji), dan 503 yang dikeluarkan nginx sendiri (mis. `return 503` saat maintenance). Itu batas paket, bukan pilihan desain.
- Header/footer halaman error memakai path absolut (`/assets/…`, `/cv/`, `/proyek/`) karena file error dilayani dari path apa pun.

## 7. Bukti angka (terukur, 2026-12-28)

Alat: `tools/shot.cjs` + `tools/check.cjs` + `tools/act.cjs` (puppeteer-core 26, Chromium 145 headless, `--use-angle=swiftshader --enable-unsafe-swiftshader`), `sloplint --scope page`, di VM otak.

**Berkas & screenshot**

| Berkas | Ukuran | gzip-9 | CSS+font inline | JS sendiri (gzip) | Media |
|---|---|---|---|---|---|
| `interaktif-1.html` | 153.468 B (149,9 KB) | 77,3 KB | 92,3 KB | 56,0 KB (15,6 KB) | — |
| `interaktif-2.html` | 164.041 B (160,2 KB) | 90,8 KB | 91,7 KB | 67,0 KB (30,1 KB) | foto 16,4 KB |
| `interaktif-3.html` | 175.254 B (171,1 KB) | 93,4 KB | 96,2 KB | 73,4 KB (31,9 KB) | foto 16,4 KB |
| `interaktif-1-error.html` | 130.998 B | 71,3 KB | 94,5 KB | 32,7 KB (9,5 KB) | — |
| `interaktif-2-error.html` | 130.272 B | 71,2 KB | 93,8 KB | 32,7 KB (9,5 KB) | — |
| `interaktif-3-error.html` | 134.755 B | 71,8 KB | 98,2 KB | 32,7 KB (9,5 KB) | — |

PNG (Chromium, viewport persis): `interaktif-1-desktop.png` 286,9 KB · `-1-mobile.png` 197,7 KB · `-1-404.png` 258,7 KB · `interaktif-2-desktop.png` 458,3 KB · `-2-mobile.png` 273,4 KB · `-2-404.png` 283,5 KB · `interaktif-3-desktop.png` 438,4 KB · `-3-mobile.png` 220,8 KB · `-3-404.png` 268,8 KB. Semua 1280×800 atau 390×844.

**Gerbang geometri (DOM rect, Chromium)**

| Gerbang | 1 | 2 | 3 |
|---|---|---|---|
| Overflow horizontal 1280 & 390 (`scrollWidth == innerWidth`) | 0 px / 0 px | 0 / 0 | 0 / 0 |
| `h1` + CTA utama di lipatan 1280×800 | ya (h1 284–471, CTA 577–625) | ya (200–499, 585–633) | ya (129–264, 353–401) |
| Tumpang-tindih blok utama 1280 (h1 × topologi/foto/kartu, panel × lembar) | 0 | 0 | 0 |
| Tumpang-tindih blok utama 390 | 0 | rail bab fixed memang menimpa konten saat menggulir (by design); padding bawah 44 px | 0 |
| Foto dimuat (`naturalWidth > 0`) | — | 440 px | 440 px |
| `prefers-reduced-motion` (media emulasi) | pin & WebGL dilewati, `scrollHeight` 6.632 → 5.512 | scrub dibatalkan, 8.180 → 5.420 | boot dilewati, 4.924 |

**Gerbang interaksi (dijalankan, bukan klaim)**

| Uji | Hasil terukur |
|---|---|
| K1: gulir 1.000 px di pin hero | `hop 1/6` → `hop 5/6`, node menyala 1 → 5, panel teks berganti ke "pc / workstation · 20-40 kasus perbaikan PC di lokasi klien" |
| K1: WebGL | `canvas` ada, konteks WebGL2 hidup (`gl: true`), 6 label node posisi ter-proyeksi (`.labels button.on` = 6) |
| K2: gulir ke bab Keahlian +500 px | track bergeser `translate3d(-446.808px, 0px, 0px)`; header `bab 04 / 05 · Proyek`; rel `aria-current` = 1 |
| K2: foto | `naturalWidth` 440, tampil 350×412 di 1280 |
| K3: drag plug ke port 3 (`Sceatt`) | port `hot` = 1, panel baca "Sceatt", drawer terbuka (`open: true, hidden: false`), judul "Sceatt", 1 port `linked` |
| K3: Escape / × / scrim | drawer tertutup (`open: false, hidden: true`) |
| K3: keyboard | fokus port 0 + Enter → drawer "Kedaiin POS" terbuka |
| K3: toggle suara | `aria-pressed` false → true, label "suara nyala" |
| K3: preloader | hilang setelah 900 ms (`#boot` sudah tidak ada di DOM saat screenshot 2,6 dtk) |
| Error: pilih 503 | kode `503`, judul "Layanan sedang tidak tersedia.", label akhir "menunggu maintenance", 6 hop |
| Error: Matikan efek | `.fx-off` aktif, `animation-name: none` pada `.run`, tombol berubah "Nyalakan efek" |
| Error: toggle EN | `lang=en`, judul "The service is unavailable right now." |
| Navigasi semua kandidat | tab Proyek → view `proyek` + teks "97 repositori/97 repositories" ada; tab CV → view `cv`; EN → `lang=en`; link repo eksternal tidak dicegat (`defaultPrevented: false`); 0 error konsol |

**sloplint** (`sloplint <file> --scope page`, tier teks — versi yang sama dengan mockup premium sebelumnya):

| File | FAIL | REFLEX | WARN |
|---|---|---|---|
| `interaktif-1.html` | 0 | 0 | 3 |
| `interaktif-2.html` | 0 | 0 | 3 |
| `interaktif-3.html` | 0 | 0 | 4 |
| `interaktif-1-error.html` | 0 | 0 | 4 |
| `interaktif-2-error.html` | 0 | 0 | 3 |
| `interaktif-3-error.html` | 0 | 0 | 5 |

WARN yang tersisa adalah informasi, bukan pelanggaran Floor: gate 41 (`--accent-ink ~ --bg` positif palsu berbasis nama token; pasangan nyata `--accent`/`--accent-ink` terpakai), gate 41 kedua untuk `.dot` (lingkaran 7 px dekoratif, bukan teks), F6 tabular-nums pada elemen label (bukan angka), F15 tiga gap kolom berbeda di kandidat 3 (grid 3/2/1 kolom sengaja), F21 `h1 → h3` di view proyek kandidat 2 (judul kartu proyek). Tier render (`--render`) tidak dijalankan untuk keenam file — gerbang visual di kartu ini dipegang screenshot + ukur rect di atas.

## 8. Yang ditolak lintas kandidat

- Konsep terpisah untuk halaman error; enam palet untuk enam kode; metrik telemetri karangan ("CPU 97%"); game di 404; halaman error 200 (soft-404).
- Video/foto stok, logo wall, testimoni, angka karangan, emoji sebagai ikon, gradien ungu-biru, kartu di dalam kartu, kursor kustom di layar sentuh, audio autoplay.
- Scroll-jack (`wheel` dikunci), preloader tanpa tombol lewati, `transition: all`, animasi `width/height/left/top` (kecuali `scale`/`transform`), teks 3D, >2.000 partikel.
- Dua keluarga font lebih dari tiga; mono untuk label UI yang bukan data (label yang tadinya mono dipindah ke Inter setelah lint).
- `@font-face` dari Google Fonts (font tetap WOFF2 OFL ter-embed, sama dengan situs sekarang).

## 9. Catatan jujur & risiko

1. **Mockup merender konten lewat JS** (data `C[id|en]` di dalam file). Implementasi final wajib pra-render HTML statis per bahasa — kalau tidak, tanpa JS halaman kosong (situs sekarang justru terbaca penuh tanpa JS). `<noscript>` di mockup hanya ringkasan.
2. **Lib dari CDN** (jsDelivr, versi dipin). Untuk produksi disarankan vendor ke repo + bundle (esbuild) — terutama Three.js (420 KB → ±135 KB gzip tree-shake). Kalau Sir tidak mau build step, kandidat 2 atau 3 lebih murah (46–50 KB gzip).
3. **WebGL di headless** butuh `--use-angle=swiftshader --enable-unsafe-swiftshader`; di browser nyata (GPU) jalan tanpa flag. Fallback: layar <980 px dan `prefers-reduced-motion` memakai SVG statis (horizontal di desktop, vertikal di ponsel).
4. **Verifikasi visual:** screenshot desktop ketiga kandidat + halaman utama diperiksa dengan vision (`vision_analyze`) dan bersih setelah perbaikan (kandidat 1: topologi 3D dipindah dari balik headline; kandidat 2: pita angka diratakan ke grid; kandidat 3: plug pindah ke gutter bawah papan, baris kartu dipangkas agar tidak tertimpa lembar). Untuk screenshot **mobile dan 404** verifikasi vision pada ronde akhir gagal (timeout berulang dari backend vision, 8+ panggilan); yang dipakai sebagai bukti untuk keduanya adalah ukuran DOM rect (0 tumpang-tindih, 0 overflow) + angka di §7. Kalau Sir ingin, saya ulang cek vision-nya di kartu lanjutan.
5. **`lembar mockup`** (pengalih Beranda/Proyek/CV, pil di desktop, strip di bawah header pada mobile) adalah chrome review — tidak ikut ke situs final. Rail bab kandidat 2 dan kursor berlabel kandidat 3 adalah bagian desain.
6. **Foto** hanya di kandidat 2 dan 3. `profil-2026-12.jpeg` (1,65 MB, 1792×2400) dipotong ke rasio headshot 440×519 dan dikompres q76 → 16,4 KB; di kandidat 3 ditampilkan `grayscale(.25) sepia(.08)` agar menyatu dengan kartu.
7. **Lenis** mematikan smooth untuk keyboard (`smoothKeyboard` default false) dan menghormati reduced-motion — PageDown/AT tetap bekerja; pin ScrollTrigger punya `aria` tidak diubah, konten tetap urutan DOM biasa.
8. **Ongkos CDN Three.js** di mockup 420,4 KB gzip — angka ini harus disebut ke Sir sebelum memilih kandidat 1; di bundle turun ke ±134,8 KB.

## 10. Kalau Sir memilih…

| Pilihan | Langkah implementasi (kartu berikutnya) |
|---|---|
| **1 KONSTELASI HOP** | Vendor + bundle `gsap`, `ScrollTrigger`, `SplitText`, `lenis`, `three` (tree-shake) → ±190 KB gzip; port token P4 dari file ini ke `assets/css/`; pra-render Home/Proyek/CV ID+EN statis; kanvas hanya ≥980 px; SVG statis jadi markup dasar; 6 halaman error statis + `error_page` nginx. |
| **2 TEROWONGAN PAKET** | Vendor GSAP 3 file (50 KB gzip); pra-render 6 halaman statis; foto di `assets/img/profil-440.jpg` (+ srcset 2×); pin/scrub hanya desktop ≥900 px; 6 halaman error statis. |
| **3 MEJA OPERATOR** | Vendor GSAP core + ScrollTrigger; pra-render 6 halaman + drawer proyek sebagai elemen tersembunyi; patch panel tetap tombol (drag optional); 6 halaman error statis. |

Serah terima token: blok `:root` tiap kandidat ada di baris awal `<style>` masing-masing file (nama token sama dengan `docs/design.md` §2.1: `--bg --bg-2 --surface --fg --fg-2 --muted --rule --rule-2 --stroke --accent --accent-strong --accent-ink --glow --ease`), plus token tambahan `--shadow-1/--shadow-2/--scrim` di kandidat 3.

## 11. Cara membuka ulang

```bash
# file ada di repo: docs/mockup/interaktif-{1,2,3}.html dan -error.html
# buka langsung di browser (butuh internet untuk CDN jsDelivr)
# view & bahasa lewat query: ?view=proyek|cv &lang=en ; error: ?code=404|403|410|500|502|503
# render PNG (Chromium + swiftshader):
chrome --headless=new --no-sandbox --use-angle=swiftshader --enable-unsafe-swiftshader \
  --window-size=1280,800 --screenshot=out.png --virtual-time-budget=4000 \
  "file:///…/interaktif-1.html"
```

Generator di workspace kartu (tidak di-commit ke repo): `src/content.py` (konten ID/EN), `src/kit.py` (token, font base64, foto), `src/c1.py`–`c3.py`, `build.py`, `tools/*.cjs` (screenshot, ukur, uji interaksi).
