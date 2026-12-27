# Riset Interaktif — Referensi, Pola, dan Arah untuk dasril.my.id

| | |
|---|---|
| Versi | v1 — 2026-12-28 (WITA) |
| Penulis | nara (kartu kanban `t_8b1dcb17`) |
| Pembaca | `rupa` (kartu `t_c1efbac8`, desain + mockup) dan direktur |
| Repo | `LIinz27/portfolio`, file ini di `docs/riset-interaktif.md` |
| Masukan | `docs/spec.md` v1.3, `docs/adr.md` v1.3, `docs/design.md` v2, `docs/riset-desain.md` |
| Data mentah | `probe.json`, `browser1–3.json`, `cache/` di workspace kartu `t_8b1dcb17` (tidak di-commit) |
| Tanggal akses semua situs | **2026-12-28** |
| Lingkup | RISET saja — tidak ada kode situs yang diubah, tidak ada mockup dibuat |

**Batasan wajib yang dipakai sebagai saringan semua usulan** (dari kartu; sama dengan `spec.md`):
0 request ke domain luar saat load (F-08/G-02) · tanpa library/framework, JS vanilla (ADR-07/08) ·
terbaca dengan JS mati, animasi hanya lapisan (F-06/G-13) · wajib hormat `prefers-reduced-motion: reduce` (G-14) ·
beranda ≤ ~100 KB gzip · aksesibel (keyboard, fokus terlihat, target ≥44 px, teks ≥4.5:1, grafis ≥3:1, G-05/G-06/G-15) ·
tanpa foto.

**Label bukti yang dipakai di seluruh dokumen**

- **[T] terverifikasi** — diukur langsung hari ini: respons HTTP, CSS/JS yang benar-benar diunduh, `performance.getEntriesByType('resource')`, `document.getAnimations()`, `getComputedStyle`, atau klik nyata di browser.
- **[K] klaim pihak lain** — tidak dipakai untuk angka; hanya untuk kutipan pedoman resmi (Material, W3C, Apple).
- **[D] dugaan** — perkiraan/penilaian saya (ongkos byte usulan, pilihan arah). Bukan ukuran.

---

## 1. Metode, dan apa yang tidak bisa saya pastikan

**Tiga lapis pengukuran, semua 2026-12-28 dari VM100.**

1. **Statis** — unduh HTML + semua CSS same-origin + semua JS same-origin (`requests` 2.34, UA Chrome 131), lalu hitung: deklarasi `transition`/`animation`, nilai durasi, sebaran `cubic-bezier()`, nama `@keyframes`, pola di JS (`IntersectionObserver`, `requestAnimationFrame`, `pointermove`, `matchMedia`, `prefers-reduced-motion`, `animation-timeline`, nama library). [T]
2. **Browser** — Chromium headless (browser-use), viewport **780×437**, tunggu 2,5 detik setelah load: jumlah & `transferSize` resource (`performance.getEntriesByType('resource')`), origin luar, animasi yang sedang berjalan (`document.getAnimations()`), jumlah elemen ber-`transition` (`getComputedStyle`), kontrol interaktif (`button`, `a[href]`, `details`, `input`, `[aria-expanded]`, `canvas`, `video`), dan aturan CSS same-origin (`document.styleSheets`). [T]
3. **Uji interaksi** — event sintetis (klik, `mousemove`) di beberapa situs. Dua hasil yang bisa dipercaya: tombol "Copy email" rauno.me → region `aria-live` berubah menjadi `"Copied email to clipboard"`; klik chip "Web" di ryodgie.com → tautan tampak 28 → 15. [T]
   Catatan kejujuran: event sintetis **tidak selalu** memicu handler (spotlight brittanychiang tidak berubah pada uji `mousemove` sintetis) — untuk situs itu buktinya adalah **kode sumber yang dibaca**, bukan hasil tes.

**Yang tidak bisa saya pastikan dari luar**

- Saya tidak merekam video per situs. "Yang bergerak" = jejak yang terukur (keyframe, durasi, handler, `getAnimations`), bukan klaim "saya menonton seluruh animasinya".
- Angka **KB = `transferSize` saat load di viewport 780×437**; bisa berbeda karena cache/CDN dan karena lebar layar. "JS mentah" = byte file yang diunduh sebelum gzip.
- CSS/JS dari CDN lintas-origin tidak bisa dibaca lewat `document.styleSheets` (linear.app, stripe.com, tailscale.com) — situs itu diukur lewat browser, sisanya lewat kombinasi.
- Apakah sebuah gerak *terasa* enak — itu penilaian saya, ditandai [D].

---

## 2. Dua puluh situs nyata, dan apa yang benar-benar bereaksi

Semua URL di bawah **diakses 2026-12-28**; semua baris **[T]** kecuali ditandai lain.
"KB" = total `transferSize` saat load (viewport 780×437). Kolom "Bukti" menyebut teknik + angka yang terukur, bukan kesan.

### 2.1 Portofolio developer (6)

| # | Situs (URL) | Yang bereaksi | Bukti terukur |
|---|---|---|---|
| A1 | **rauno.me** — https://rauno.me/ | Tombol salin email: label `Email`/`Copied`, pengumuman untuk pembaca layar; state hover berbasis opacity | Klik terukur → `aria-live` berisi "Copied email to clipboard". 15 req / 235 KB / 0 origin luar. 7 animasi `index_fadeFrames` 350 ms saat load; 24 elemen `transition` (20× `opacity .15s ease-in-out`); `IntersectionObserver` 4×, `pointermove` 3×, `matchMedia` 8×, JS menyebut `prefers-reduced-motion`. CSS punya kelas `.cursor-none *{cursor:none}` — bukan global. |
| A2 | **paco.me** — https://paco.me/ | Tooltip/popover skala kecil → penuh; underline tautan | 20 req / 310 KB / 0 luar. 7 animasi `enter` 600 ms saat load; keyframe `tooltipIn` (`scale(.9)→1`), `tooltipOut`; 13 tautan `text-decoration-color .24s ease`; 9 elemen sticky; 48 deklarasi transition, 29 animation, 20 keyframe. Token easing lengkap: `--ease-out-quint cubic-bezier(.23,1,.32,1)`, `--ease-out-quart (.165,.84,.44,1)`, `--ease-out-expo (.19,1,.22,1)`, `--ease-in-out-quad (.455,.03,.515,.955)`. |
| A3 | **emilkowal.ski** — https://emilkowal.ski/ | Popover muncul/menghilang dengan skala; animasi transien (0 animasi berjalan saat diukur 2,5 dtk setelah load) | 21 req / 857 KB / 0 luar. Keyframe `popoverEnter` (`scale(.9)→1`), `popoverEnterLong` (`scale(.7)→1`), `popoverExit`; 12× `cubic-bezier(.4,0,.2,1)`; 11 animation (3 `infinite`), 5 transition; ada blok `prefers-reduced-motion`. |
| A4 | **brittanychiang.com** — https://brittanychiang.com/ | **Spotlight kursor** di kartu; indikator nav garis | Sumber terbaca: pembungkus `group/spotlight relative` + `onMouseMove`, dengan **guard `if(window.innerWidth<1024) return`**, lalu div `pointer-events-none fixed inset-0 z-30 transition duration-300` (300 ms). 112 elemen transisi `.15s cubic-bezier(.4,0,.2,1)`; 4 sticky; 28 req / 1.317 KB; **4 origin luar** (googletagmanager, google-analytics, api.github.com, vitals.vercel-insights) → tidak boleh ditiru. 1 button "Click to time travel". |
| A5 | **joshwcomeau.com** — https://www.joshwcomeau.com/ | SVG menggambar diri (`selfDraw`), pop kontekstual, playground di artikel | 21 animasi berjalan saat load: `pop` 500 ms ×16, `selfDraw` 150–600 ms, `scooch` 300 ms; 94 elemen transisi; 55 keyframe; **28 blok `prefers-reduced-motion`**; 11 aturan `view-transition`; spring easing `linear(...)` `--spring-duration: 833ms` / `1.167s`; 13 button, 2 input; 63 req / 573 KB; 1 origin luar (usefathom). |
| A6 | **aitormurillo.com** — https://aitormurillo.com/ | Reveal berjenjang, transisi halaman, menu `+` | Keyframe `stagger-rise`; token `--ease-reveal cubic-bezier(.76,0,.24,1)`, `--ease-settle cubic-bezier(.2,.7,.2,1)`, `--page-transition-duration: .3s`; `@starting-style` 1×; 3 canvas; 6 button (`+ Menu`, `Settings`, `Accept/Reject`); 3 blok reduced-motion. File: HTML 23,7 KB, CSS 40,5 KB, JS 341 KB (mentah). |

### 2.2 Desainer & studio (9)

| # | Situs (URL) | Yang bereaksi | Bukti terukur |
|---|---|---|---|
| B1 | **maggieappleton.com** — https://maggieappleton.com/ | Hover mikro dengan spring; ilustrasi SVG tanaman berayun; transisi antar–halaman | 17 req / 306 KB / 0 luar. Token `--ease-out cubic-bezier(.23,1,.32,1)`, `--ease-spring cubic-bezier(.34,1.36,.64,1)`, `--dur-micro .12s` / `--dur-quick .18s` / `--dur-base .24s` / `--dur-page .38s`; 46 elemen `transform .24s cubic-bezier(.34,1.36,.64,1)`; keyframe `growthSprout`, `growthSway`, `leafBreathe` (SVG); 14 `view-transition`; 8 blok reduced-motion; 3 animasi `mv-cascade-in` 260 ms; button "Toggle Garden menu". |
| B2 | **hardwareoperations.com** — https://hardwareoperations.com/ | **Kursor kustom "gizmo"** (sumbu X/Y 50 px + label koordinat `0000·0000` → `OPEN`/`WRITE`/`DISCUSS`), preloader, marquee | Diukur dari `styles.css` + HTML inline: CSS `* { cursor: none !important }`; skrip membungkus diri dengan `matchMedia('(pointer: fine)').matches`; label ganti via `data-cursor` / `closest('a,button')`. `#preloader` overlay + `preloader-spin 2s linear infinite`; animasi `fade-in .5s ease-out`, `fade-up .7s cubic-bezier(.16,1,.3,1) .1s`, `scroll 28s linear infinite`; 12 transition. File: HTML 9,2 KB, CSS 24 KB, JS 240 KB. (Browser gagal membuka — timeout navigasi — jadi tidak ada angka request total.) |
| B3 | **extrafazant.nl** — https://www.extrafazant.nl/ | Kursor gambar + **teks "Bekijk case →" yang menempel di kursor**; tombol dengan pegas (spring) | `cursor: url("…svg")` untuk pointer/text; `data-cursor` 27×; keyframe `translateXCursor` 10 dtk (2 berjalan); `cursor-marquee-text="Bekijk case →"`; `transition: translate .8s linear(…spring)`, `scale .15s` overshoot; **GSAP + ScrollTrigger + SplitText**; 7 `<video>`; 55 req / 574 KB / **16 origin luar**; 2 blok reduced-motion. |
| B4 | **flayks.com** — https://flayks.com/ | Kinetic type (kata besar berpindah/potong), kartu `flip-360` | 7 JS kecil (30 KB), HTML 215 KB; keyframe `jump-cut`, `flip-360`, `pulse`, `turnaround`; 32 transition (0,5 s ×8, 0,4 s ×6, 0,6 s ×3); 11 `<video>`; **tidak ditemukan** blok `prefers-reduced-motion` di CSS terbaca. |
| B5 | **108.supply** — https://108.supply/ | Reveal `settle` (skala 1,08 → 1), filter kategori, marquee | `[data-reveal=settle]{animation:rv-settle 1.6s var(--ease-out) both}` (konteks lain 2,4 s), keyframe `0%{scale:1.08}`; token `--ease-smooth cubic-bezier(.32,.72,0,1)`, `--ease-out (.22,1,.36,1)`, `--ease-in-out (.65,0,.35,1)`; 622 elemen transisi; GSAP + ScrollTrigger; 17 blok reduced-motion; 92 button (Web/Motion/Mockups/Visuals/Tools); 74 req / 1.278 KB; 38 video. |
| B6 | **petrillo.studio** — https://petrillo.studio/ | **Jam interaktif** (tombol: "Shuffle the clock, drag…", "Volume: drag up and down"), marquee, border-radius berdenyut | 213 animasi berjalan saat diukur; 444 elemen transisi (`r .18s cubic-bezier(.32,.72,.16,1)` ×180; `opacity, translate .64s` ×62); marquee `26s`/`30s linear infinite`; `--ease cubic-bezier(.32,.72,.16,1)`, `--dur 560ms`, `--dur 120ms`; 32 req / 761 KB / 0 luar; 13 blok reduced-motion; **scroll di dalam kontainer** `.chapter-scroll` (absolute, scrollHeight 4.993 px di viewport 437 px). |
| B7 | **ntch.design** — https://ntch.design/ | Kanvas + gerak mengikuti pointer; `ntch-shake` | File: HTML 48 KB, CSS 17,4 KB, JS 853 KB (10 file). 1 keyframe `ntch-shake`; 1 canvas; JS: `pointermove` 8×, `pointerdown` 9×, `rAF` 14×, `wheel` 30×; 1 blok reduced-motion; 5 button. |
| B8 | **mariavasilyeva.com** — https://www.mariavasilyeva.com/ | Kanvas distorsi (4–5 canvas) + gerak pointer; transisi panjang 1,4 dtk | CSS: 22 transition, 13× `cubic-bezier(.16,1,.3,1)`, 11× durasi `1.4s`; JS: `pointermove` 12×, `rAF` 6×, `wheel` 9×; 15 button (nama proyek); file: HTML 45,7 KB, CSS 38 KB, JS 314 KB; **tidak ditemukan** blok reduced-motion di CSS terbaca. |
| B9 | **ryodgie.com** — https://ryodgie.com/ | **Filter chip**: All / Web / Live site / Tonal / Loud / Brand | Klik terukur "Web": tautan tampak 28 → 15. 5 req / **52 KB** / 0 luar; JS inline 4.680 B; keyframe `rise-in` 500 ms (×6) & 700 ms (×3); 80 elemen transisi (`opacity, transform .6s`); 1 blok reduced-motion. |

### 2.3 Situs produk/teknis (5)

| # | Situs (URL) | Yang bereaksi | Bukti terukur |
|---|---|---|---|
| C1 | **linear.app** — https://linear.app/ | Koreografi masuk berdurasi panjang (masuk, mengelupas, naik+blur) | 33 animasi berjalan saat diukur: `enter` 1000 ms (×10), `peel` 1200 ms (×3), `rise`/`riseBlur` 1600 ms, `introFade` 500 ms, `introShineSweep` 500 ms; 139 elemen transisi (`color .1s ease` ×38; `.15s cubic-bezier(.25,.46,.45,.94)`); 55 blok reduced-motion; 4 `@starting-style`; 250 req / 186 KB (banyak chunk kecil); 1 origin luar (static.linear.app); 35 button, 7 `[aria-expanded]`. |
| C2 | **stripe.com** — https://stripe.com/ | Gradien beranimasi di hero (canvas), transisi warna saat hover | 714 elemen dengan transisi; `color .3s cubic-bezier(.25,1,.5,1)` ×157; `transform .8s cubic-bezier(.165,.84,.44,1)` ×46; 4 animasi berjalan (`book-of-the-week-fade-in` 500 ms, `radar-bento-gradient-move`, `detect-scroll`); 1 canvas; 78 req / 1.231 KB; 31 button, 16 `[aria-expanded]`. |
| C3 | **fly.io** — https://fly.io/ | Interaksi hover cepat + **scroll-driven CSS** musiman tanpa JS | 196 elemen transisi (91× `.15s cubic-bezier(.23,1,.32,1)`); 80 keyframe; 32 blok reduced-motion; `@supports (animation-timeline: scroll(root)) …` (satu adegan); 3 `<details>` natif; 7 input; 35 req / 1.077 KB; 3 origin luar. |
| C4 | **vercel.com** — https://vercel.com/ | Marquee 40 dtk; banyak state CSS murni (`:has()`), animasi masuk `@starting-style` | `marquee` 40.000 ms; 164 elemen transisi; **142× `:has()`**; 3 `@starting-style`; 93 keyframe; 25 blok reduced-motion; 82 req / 1.189 KB; 3 origin luar; 11 button, 2 `<details>`. |
| C5 | **tailscale.com** — https://tailscale.com/ | Marquee sangat lambat; disclosure natif | 274 elemen transisi (`opacity .3s cubic-bezier(.4,0,.2,1)` ×106); keyframe `scroll` **150.000 ms** (150 dtk, linear); 5 `<details>` natif; 25 button; 61 req; **16 origin luar** (googletagmanager, clarity, bing, rudderstack, ketch, linkedin, reddit, …) → contoh yang wajib dihindari. |

### 2.4 Angka lintas situs (yang saya hitung sendiri dari 20 situs di atas)

- **Durasi yang paling sering muncul** (dari deklarasi `transition`/`animation` di 18 CSS yang terbaca): 0,3–0,6 s = 320×, 0,15–0,3 s = 181×, 0,6–1,0 s = 113×, <0,15 s = 70×, 1,0–2,0 s = 57×, ≥2 s = 10×. [T]
- **Easing yang paling sering**: `cubic-bezier(.32,.72,.16,1)` 33× · `cubic-bezier(.4,0,.2,1)` 29× · `cubic-bezier(.16,1,.3,1)` 20× · `cubic-bezier(0,0,.2,1)` 8× · `cubic-bezier(.32,.72,0,1)` 7×. [T]
- **Teknik "tanpa JS" yang sudah dipakai**: `:has()` di 8 situs · `@starting-style` di 3 (aitormurillo, vercel; linear 4 aturan terbaca di browser) · `view-transition` di 2 (joshwcomeau, maggieappleton) · `animation-timeline` di 2 (fly.io; vercel 1 aturan). [T, dari CSS terbaca]
- **API JS yang disebut di JS terbaca**: `IntersectionObserver` 14 situs, `requestAnimationFrame` 16, `pointermove`/`mousemove` 13, `matchMedia` 17. [T]
- **`prefers-reduced-motion`**: 13 dari 18 CSS terbaca punya blok `@media` sendiri; linear.app juga (55 blok, terbaca di browser); rauno.me menanganinya di JS; **tidak ditemukan** di CSS terbaca untuk 3 situs (mariavasilyeva, hardwareoperations, flayks). [T, dengan batas: CSS lintas-origin tidak terbaca]
- **Berat**: yang paling ringan tetap interaktif adalah ryodgie.com (5 req, 52 KB) dan rauno.me (15 req, 235 KB). Situs produk besar 35–250 req, 190 KB–1,3 MB, dan 1–16 origin luar. [T]
- **Kontrol yang benar-benar ada di halaman** (dihitung di browser): `<details>` natif dipakai 3 situs (fly.io 3, vercel 2, tailscale 5); `[aria-expanded]` di linear 7, stripe 16; input 2 di joshwcomeau & stripe; button terbanyak 108.supply (92) dan linear (35). [T]

---

## 3. Klasifikasi pola: murah / sedang / mahal

Ongkos byte di bawah adalah **perkiraan [D]** untuk implementasi vanilla di situs ini, ditambatkan ke ukuran nyata: `assets/js/site.js` sekarang 6.586 B mentah / 2.168 B gzip; ryodgie.com melakukan reveal + filter + lain-lain dengan JS inline 4.680 B.

### (a) Murah — CSS murni atau ≤ ±20 baris JS · 0–0,8 KB gzip

| Pola | Cara | Byte [D] | Risiko a11y/mobile |
|---|---|---|---|
| Hover/focus state (warna, underline, opacity) | CSS, transisi 120–180 ms | 0,1–0,4 KB | Jangan andalkan hover saja; `:focus-visible` tetap wajib terlihat; target ≥44 px |
| `:has()` / `:focus-within` untuk menyorot bagian terkait | CSS | 0,1–0,3 KB | Browser 2023+; jangan jadikan satu-satunya pembawa makna |
| `<details>` / `<summary>` (disclosure natif) | HTML | 0 | Gaya marker sendiri; pastikan tinggi baris ≥44 px; isi penting tetap di DOM |
| Salin email + status `aria-live` (pola rauno.me) | 12–15 baris | 0,3–0,5 KB | Butuh HTTPS/klik (ya); sediakan teks email yang bisa diseleksi; `aria-live="polite"` |
| Filter chip show/hide (`hidden` + `aria-pressed` + hitungan) | 18–25 baris | 0,5–0,8 KB | Tanpa JS semua item tampil (aman); jangan hapus tombol dari DOM agar fokus tidak hilang |
| Panel fakta "cek jaringan" (Performance API) | 10–14 baris | 0,3–0,5 KB | Resource Timing bisa terbatas; tulis teks fallback, jangan tampilkan kosong |
| Ketik setelah klik (type-on) — bukan saat load | 15–20 baris | 0,5–0,7 KB | Pembaca layar membaca per huruf → lapisan ketik `aria-hidden`, teks asli di DOM; reduced-motion = langsung tampil |
| Pulse/ripple satu kali (CSS keyframes) | CSS | 0,2–0,4 KB | ≤3 kedip/detik (WCAG 2.3.1); mati saat reduced-motion; jangan loop tanpa henti |
| Tombol pause untuk marquee (WCAG 2.2.2) | 8–10 baris | 0,2–0,4 KB | Tambah satu tombol nyata; `aria-pressed`; letakkan dekat pita |
| Smooth anchor + `scroll-margin-top` | CSS | 0 | Matikan `scroll-behavior: smooth` di `prefers-reduced-motion` |

### (b) Sedang — ±30–80 baris JS · 0,8–2,5 KB gzip

| Pola | Cara | Byte [D] | Risiko a11y/mobile |
|---|---|---|---|
| **Topologi interaktif**: node disorot → jalur menyala → panel detail | SVG inline (sudah ada 12 `data-node`, 10 `data-draw` di beranda) + 50–70 baris | 1,5–2,5 KB | Area klik node SVG harus ≥44 px (pakai tombol transparan atau daftar tombol pasangan); Enter/Space; panel `aria-live="polite"`; tap di mobile = toggle; tanpa JS daftar legenda tetap ada |
| Rail navigasi hop / traceroute (IntersectionObserver) | 35–50 baris | 1,0–1,6 KB | Urutan fokus ikut DOM; jangan sticky menutupi konten; sembunyikan <720 px |
| Selektor lapisan (L1–L7) untuk keahlian | 40–60 baris | 1,2–2,0 KB | Pakai `button[aria-pressed]` atau tab dengan panah kiri/kanan; semua konten ada tanpa JS |
| Terminal chip perintah (4 perintah) | 35–50 baris | 1,0–1,5 KB | Output ada di DOM sejak awal (`hidden`); fokus tetap di chip; tidak ada autoplay |
| Popover/toast mikro `scale(.9)→1`, 150–200 ms | 25–35 baris | 0,8–1,2 KB | Kembalikan fokus ke pemicu; Esc menutup; jangan andalkan timer untuk info penting |
| Filter proyek + animasi FLIP | 40–60 baris | 1,2–2,0 KB | Layout shift; reduced-motion = langsung; jangan animasi `height` |
| Highlight topologi mengikuti scroll | 30–45 baris | 0,8–1,4 KB | Hanya saat panel terlihat; matikan reduced-motion; jangan mendikte scroll |
| Spotlight/tilt (A7/A11 sudah ada) diperluas | 20–40 baris | sudah ada | Hanya `(hover:hover)`/`pointer:fine`; brittanychiang mematikan spotlight di <1024 px — tiru guard itu |

### (c) Mahal / berisiko — > ±80 baris, library, atau merusak a11y/mobile

| Pola | Contoh terukur | Byte [D] | Risiko |
|---|---|---|---|
| Kursor kustom pengganti (`cursor:none` global) | hardwareoperations: `*{cursor:none!important}` + gizmo; extrafazant: cursor SVG + marquee teks | 2–4 KB + CSS | Menghilangkan affordance klik; tidak ada di sentuh; label kursor tidak terbaca pembaca layar. Kalau mau: hanya `pointer:fine`, dan **jangan** sembunyikan kursor sistem |
| Drag knob/jam (drag-only) | petrillo.studio jam + volume | 3–6 KB | Butuh setara keyboard; bentrok dengan scroll di HP; `pointer capture` merepotkan |
| Kinetic type per huruf / scramble | flayks split-word; extrafazant SplitText | 2–5 KB + lib | Urutan baca pembaca layar; layout thrash; di 390 px rawan terpotong |
| Kanvas/WebGL latar | mariavasilyeva 4–5 canvas; aitormurillo 3; ntch 3 | 15–200 KB | GPU/baterai; tanpa fallback; tanpa JS kosong |
| Library timeline/scroll (GSAP + ScrollTrigger, Lenis) | extrafazant, 108.supply | lib 30–70 KB min | Melanggar ADR-07; Lenis merusak scroll keyboard & pembaca layar |
| Scroll container kustom / scroll-jacking | petrillo `.chapter-scroll` (4.993 px di dalam 437 px) | — | Navigasi keyboard/`PageDown`/pembaca layar rusak; jangan |
| Command palette (⌘K) | — (untuk 7 anchor) | 3–5 KB | Focus trap; overkill untuk satu halaman |
| View Transitions antar-dokumen | antfu.me, maggieappleton | 0,2–1 KB (CSS) | Bisa terasa memperlambat; bukan untuk toggle ID↔EN (dua halaman sudah punya URL sendiri) |

---

## 4. Pola khusus tema "Network & Infra" — ide yang bisa dibuat tanpa library

Semua ide memakai bahan yang sudah ada di situs: topologi SVG (12 node, 10 garis), angka CV (100+ titik CCTV, 20–40 kasus PC, 97, 10 ms, 3.61, MTCNA 2602NA6309), 6 kartu proyek, 6 sertifikat. **Tanda**: ✅ usul kuat · △ opsional · ✗ jangan.

| # | Ide | Cara tanpa lib | Kelas | A11y & reduced-motion | Status |
|---|---|---|---|---|---|
| 1 | **Topologi hidup** — hover/fokus node menyorot jalur + panel detail (mis. router → "MikroTik, MTCNA 2602NA6309") | Data detail disimpan sebagai `<dl>` tersembunyi di HTML; JS hanya mengganti `textContent` + kelas `is-active`; node SVG ditimpa tombol transparan ≥44 px atau dipasangkan daftar tombol di sebelah | b | Panel `aria-live="polite"`; Enter/Space; line highlight tanpa animasi saat reduced-motion; tanpa JS = daftar `<dl>` tetap terbaca | ✅ |
| 2 | **Cek jaringan** — tombol "Cek jaringan" menjalankan `performance.getEntriesByType('resource')` lalu menampilkan "N permintaan, 0 origin luar, ±X KB" | ~12 baris; hasil dihitung saat diklik, bukan angka karangan | a | Angka berasal dari browser pembaca sendiri; `aria-live`; sediakan fallback "tidak didukung" | ✅ (paling jujur untuk tema ini) |
| 3 | **Filter proyek per domain** — Semua / Infra / Web / Tooling; hitungan "3/6" | `hidden` + `aria-pressed`; ~20 baris (pola ryodgie: 28→15) | a | Tanpa JS semua tampil; tombol tidak dihapus | ✅ |
| 4 | **Salin email** dengan status "Email disalin" | `navigator.clipboard` + `aria-live`; ~12 baris (pola rauno) | a | `aria-live="polite"`; teks email bisa diseleksi manual | ✅ |
| 5 | **Disclosure `<details>`** "Cara situs ini dikirim": Cloudflare Tunnel → nginx → VM101 (homelab) | HTML natif; 0 JS | a | `summary` ≥44 px; semua teks di DOM | ✅ |
| 6 | **Peta lapisan (L1→L7)** — pilih lapisan → keahlian nyata di lapisan itu (fisik: crimping/CCTV; L2: MikroTik/MTCNA; L3: routing; L4–7: Linux/nginx/Laravel/Rust) | 7 tombol `aria-pressed` + 7 `<dl>`; JS show/hide; ~50 baris | b | Tanpa JS semua lapisan terbaca; panah kiri/kanan opsional | ✅ |
| 7 | **Prompt terminal** — 4 perintah: `profil`, `sertifikasi`, `proyek`, `kontak`; output = teks nyata dari CV | Chip `<button>` + output `<pre>` yang sudah ada di DOM (`hidden`); efek ketik hanya setelah klik; ~35 baris | b | Lapisan ketik `aria-hidden`; reduced-motion = output langsung; Esc tidak diperlukan karena bukan modal | ✅ |
| 8 | **Traceroute rail** — 5 hop (Profil → Pengalaman → Proyek → Sertifikasi → Kontak) menyala mengikuti scroll; klik = anchor | `IntersectionObserver` + 5 tautan nav; ~40 baris | b | `<nav aria-label>`; urutan DOM sama; sticky tidak menutupi judul (`scroll-margin-top`) | ✅ |
| 9 | **Packet pulse** — saat jalur aktif, satu titik berjalan di path (stroke-dashoffset), 600–800 ms | CSS keyframes pada `.is-active`; ~10 baris CSS | a | Reduced-motion = tanpa titik; satu kali, bukan loop | ✅ |
| 10 | **Ping ripple** — klik node memunculkan cincin 500 ms | CSS animation sekali; ~8 baris | a | Jangan berkedip; mati saat reduced-motion | △ |
| 11 | Jam WITA (A12 sudah ada) + label "waktu Makassar" | Sudah ada | a | Statis tanpa JS | ✅ (sudah) |
| 12 | **Log ticker** marquee berisi baris log | CSS animation | a | WCAG 2.2.2 (gerak >5 dtk wajib bisa dijeda) + log palsu = tidak jujur | ✗ |
| 13 | Command palette ⌘K / pencarian | 80–150 baris | c | Focus trap, overkill untuk 7 anchor | ✗ |
| 14 | Drag kabel/rack | pointer events | c | Tanpa keyboard setara | ✗ |

**Catatan tema:** status "online"/"uptime" **tidak boleh** ditampilkan — situs statis tidak punya cara mengetahuinya; angka itu akan karangan. Yang jujur: jam WITA, jumlah permintaan yang benar-benar terjadi (ide 2), dan fakta CV.

---

## 5. Referensi motion — angka dari sumber, bukan karangan

### 5.1 Pedoman resmi (dikutip apa adanya, diakses 2026-12-28)

| Sumber | Nilai yang dikutip | Kegunaan untuk kita |
|---|---|---|
| **Material 3 motion tokens** — `material-web/tokens/versions/v0_192/_md-sys-motion.scss` (github.com/material-components/material-web) | Durasi: `short1–4` = 50/100/150/200 ms; `medium1–4` = 250/300/350/400 ms; `long1–4` = 450/500/550/600 ms; `extra-long1–4` = 700/800/900/1000 ms. Easing: `emphasized` `cubic-bezier(0.2, 0, 0, 1)`, `emphasized-decelerate` `(0.05, 0.7, 0.1, 1)`, `emphasized-accelerate` `(0.3, 0, 0.8, 0.15)`, `standard` `(0.2, 0, 0, 1)`, `standard-accelerate` `(0.3, 0, 1, 1)`, `standard-decelerate` `(0, 0, 0, 1)`, `legacy` `(0.4, 0, 0.2, 1)` | Skala durasi untuk hover (100–200 ms), state (250–400), reveal (450–600), hero (700–1000). [K dari file sumber + T dibaca] |
| **W3C Media Queries Level 5 §12.1** (Working Draft 19 Feb 2026) — `https://www.w3.org/TR/mediaqueries-5/#prefers-reduced-motion` | "`reduce`: Indicates that user has notified the system that they prefer an interface that removes or replaces the types of motion-based animation that either trigger discomfort for those with vestibular motion sensitivity, or distraction for those with attention deficits." | Dasar wajibnya mematikan gerak, bukan sekadar memperlambat |
| **WCAG 2.2** — `https://www.w3.org/TR/WCAG22/` | 2.2.2 Pause, Stop, Hide (Level A): informasi bergerak/berkedip/menggulir >5 dtk yang mulai otomatis harus punya mekanisme pause/stop/hide. 2.3.3 Animation from Interactions (Level AAA): gerak yang dipicu interaksi dapat dimatikan | Dasar tombol pause marquee dan aturan pulse/typing |
| **Apple HIG — Motion** — `https://developer.apple.com/design/human-interface-guidelines/motion` | "Add motion purposefully, supporting the experience without overshadowing it." / "Make motion optional. … it's essential to avoid using it as the only way to communicate important information." | Bahasa desain, bukan angka; Apple tidak menerbitkan nilai easing/durasi di halaman ini [K] |
| **W3C CSS Easing Functions Level 2** — `https://www.w3.org/TR/css-easing-2/` (FPWD 29 Agu 2024) | Mendefinisikan `cubic-bezier()` dan `linear()` (kurva dengan titik persentase) untuk easing kustom/pegas | Dasar `linear(...)` yang dipakai joshwcomeau/extrafazant |

### 5.2 Nilai yang benar-benar dipakai 20 situs (semua [T], diukur hari ini)

| Situs | Token / deklarasi | Nilai | Konteks |
|---|---|---|---|
| paco.me | `--ease-out-quint` / `--ease-out-quart` / `--ease-out-expo` | `.23,1,.32,1` / `.165,.84,.44,1` / `.19,1,.22,1` | skala seluruh situs; `text-decoration-color .24s ease` |
| maggieappleton | `--ease-spring`, `--dur-*` | `cubic-bezier(.34,1.36,.64,1)`; `.12s / .18s / .24s / .38s` | hover `transform .24s` (46 elemen) |
| aitormurillo | `--ease-reveal`, `--ease-settle`, `--page-transition-duration` | `(.76,0,.24,1)`, `(.2,.7,.2,1)`, `.3s` | reveal |
| 108.supply | `--ease-smooth`, `--ease-out`, `--ease-in-out` | `(.32,.72,0,1)`, `(.22,1,.36,1)`, `(.65,0,.35,1)` | 622 elemen transisi; `rv-settle 1.6s` |
| fly.io | `--dev-tools-ease`, `--ease-in-out` | `(.32,.72,0,1)`, `(.77,0,.175,1)` | 91× `.15s` hover; `:has()` 126× |
| petrillo.studio | `--ease`, `--dur` | `cubic-bezier(.32,.72,.16,1)`; `560ms`, `120ms` | border-radius `.18s` ×180; marquee 26–30 s |
| joshwcomeau | `--spring-easing`, `--spring-duration` | `linear(...)`; `833ms`, `1.167s` | pop 500 ms; selfDraw 150–600 ms |
| extrafazant | easing tombol | `linear(...)` 800 ms; `scale .15s` overshoot; `(.32,.72,0,1)` | hover tombol |
| linear.app | animasi berjalan | `enter` 1000 ms, `peel` 1200 ms, `rise/riseBlur` 1600 ms | hero |
| vercel.com | marquee | 40.000 ms | pita logo |
| tailscale.com | `scroll` keyframe | 150.000 ms | marquee sangat lambat |
| stripe.com | transisi | `color .3s cubic-bezier(.25,1,.5,1)` ×157; `transform .8s cubic-bezier(.165,.84,.44,1)` ×46 | hover/illustration |
| rauno.me | transisi | `opacity .15s ease-in-out` ×20 | hover |
| alami (lintas situs) | `cubic-bezier(.16,1,.3,1)` | 20× (mariavasilyeva 13×, hardwareoperations `fade-up .7s`) | sama dengan `--ease` kita sekarang |
| Material 3 | `legacy` `(0.4,0,0.2,1)` | dipakai emilkowal 12×, brittanychiang 112 elemen, tailscale 106 elemen | "standar Material" |

### 5.3 Usulan token gerak untuk situs ini [D]

Menyambung `--ease: cubic-bezier(.16,1,.3,1)` yang sudah ada (design.md §2.1) — jangan tambah banyak:

| Kebutuhan | Durasi | Easing | Dasar |
|---|---|---|---|
| Hover / focus state | 120–180 ms | `--ease` atau `cubic-bezier(.23,1,.32,1)` | Material short2–3 (100–150 ms), maggie `.12–.24s`, rauno `.15s`, vercel `.1–.15s` |
| State/press/tutup | 100–150 ms | `--ease` | Material short2–3; petrillo `120ms` |
| Reveal masuk (A1, A3) | 600–900 ms | `--ease` (sudah) | Material long1–3 (450–550 ms) sampai 900 ms; situs memakai 0,5–1,0 s |
| Hero (A1) | 1000–1200 ms | `--ease` (sudah) | linear 1000–1600 ms; jangan lebih lama |
| Panel/popover mikro | 150–220 ms | `--ease` | paco `tooltipIn`; emilkowal popover 120–200 ms |
| Pulse/ripple | 500–800 ms, satu kali | `ease-out` | — |
| Ambient (marquee, drift) | 26–40 s loop | `linear` (marquee), `ease-in-out` (drift) | petrillo 26–30 s, vercel 40 s, hardware 28 s; 150 s (tailscale) = praktis tak terlihat gerak |

**Aturan tambahan yang didukung data**: pegas `linear(...)` hanya untuk elemen kecil (tombol, popover) — jangan untuk halaman; durasi >1,6 s untuk hero hanya kalau isi sudah terbaca sejak awal; setiap loop tanpa henti wajib punya pause (WCAG 2.2.2).

---

## 6. Lima arah/konsep bernama (semua memakai pola murah–sedang)

Nama ini baru; tidak memakai nama varian v1 yang ditolak (`varian-1-topologi`, `varian-2-log-lapangan`, `varian-3-papan-sistem`).
Light = palet P1 Editorial Ivory (`--bg #F3EFE6`, `--fg #191612`, `--accent #8E4F22`); Dark = palet P4 Charcoal Ivory (`--bg #0C0B09`, `--fg #F3EDE1`, `--accent #DCA96E`). Token, tipografi (Fraunces/Inter/IBM Plex Mono), dan 13 animasi A1–A12+A14 yang sudah ada **tidak diganti** — kelima arah menambah interaksi di atasnya.

### 6.1 **SINYAL HIDUP** — topologi jadi alat
Struktur sekarang dipertahankan; SVG topologi di hero (12 node, 10 garis) berubah dari hiasan jadi kontrol: hover/fokus node menyorot jalurnya dan mengganti isi panel detail (MikroTik MTCNA, 100+ titik CCTV, 20–40 kasus PC, server homelab VM101/VM103), klik/tap mengunci pilihan; satu titik paket berjalan di jalur aktif 600 ms.
Light: kartu ivory, garis ink, aksen `#8E4F22` pada jalur aktif. Dark: charcoal, garis `#8C8371`, jalur `#DCA96E`.
Interaksi: node topologi (b), packet pulse (a), filter proyek (a), salin email (a), cek jaringan (a).
**Ditolak:** kursor kustom, parallax >12 px, kinetic type, marquee cepat, preloader. Perkiraan tambahan: +1,8–2,6 KB gzip JS, +0,6 KB CSS [D].

### 6.2 **KONSOL NOC** — panel status yang jujur
Beranda dibaca seperti konsol NOC yang tenang: strip status di atas berisi jam WITA (sudah ada) + tombol "Cek jaringan" yang menampilkan angka nyata dari browser pembaca (jumlah permintaan, 0 origin luar, ±KB); tiap seksi jadi "panel" berlabel mono dengan garis pemisah tipis, counter dan metrik tetap.
Light: panel `--surface #E7E0D1`, garis `--rule`, label `--muted #5B5447`. Dark: `--surface #16140F`, label `--muted #A79E8D`.
Interaksi: cek jaringan (a), OSI layer selector (b), `<details>` "cara situs ini dikirim" (a), filter proyek (a), counter (sudah).
**Ditolak:** status "online"/"uptime" palsu, LED berkedip, angka yang naik terus tanpa jeda, kepadatan dashboard yang mengorbankan tipografi. Perkiraan tambahan: +2–3 KB gzip.

### 6.3 **PROMPT GADING** — terminal yang menyapa, bukan menutupi
Satu blok prompt monospace (bukan seluruh halaman) berisi 4 perintah nyata: `profil`, `sertifikasi`, `proyek`, `kontak`; menekan chip menampilkan output berupa teks CV asli, dengan efek ketik hanya setelah klik dan hanya jika bukan reduced-motion.
Light: ivory dengan kartu terminal bergaris tipis, caret/aksen `#8E4F22`. Dark: charcoal, caret `#DCA96E`.
Interaksi: chip perintah (b), type-on setelah klik (a), salin email (a), `<details>` (a).
**Ditolak:** mengetik otomatis saat load (konten bergantung JS), log palsu, kursor berkedip terus, terminal layar penuh, efek glitch. Perkiraan tambahan: +1,5–2,2 KB gzip.

### 6.4 **RAK & KABEL** — proyek sebagai patch panel
Enam proyek jadi enam "port" di panel rak; tiap port berlabel tahun/peran dan tersambung kabel ke chip stack yang sudah ada; hover/fokus port menyorot kabel dan membuka baris detail; filter domain (Semua/Infra/Web/Tooling) di atasnya mengubah jumlah port yang tampil.
Light: rak abu-hangat di atas ivory, kabel `#8E4F22`. Dark: rak charcoal, kabel `#DCA96E`.
Interaksi: filter proyek (a), port hover/fokus + highlight kabel (b), popover detail mikro (b), `<details>` (a).
**Ditolak:** drag kabel, 3D flip kartu, tilt >6°, tombol magnetik, kursor kustom. Perkiraan tambahan: +1,5–2,2 KB gzip.

### 6.5 **PETA LAPISAN** — keahlian sebagai tumpukan lapisan
Keahlian disusun sebagai lapisan L1 (fisik: crimping, CCTV) → L7 (aplikasi: Laravel, Rust) yang bisa dipilih; memilih lapisan menampilkan keahlian + bukti nyata di lapisan itu, digambar sebagai garis blueprint; navigasi memakai rail hop 01–05 yang menyala mengikuti scroll.
Light: kertas ivory, garis blueprint `--stroke #6B6355`, aksen `#8E4F22`. Dark: charcoal, garis `#8C8371`, aksen `#DCA96E`.
Interaksi: pemilih lapisan (b), traceroute rail (b), reveal (sudah), filter proyek per lapisan (a).
**Ditolak:** poster warna blok, scroll-jacking, parallax berat, animasi per huruf. Perkiraan tambahan: +1,8–2,5 KB gzip.

### 6.6 Perbandingan

| Arah | Light / Dark | Interaksi inti (di luar A1–A14) | Pola mahal yang ditolak | Tambahan gzip [D] |
|---|---|---|---|---|
| SINYAL HIDUP | P1 Ivory / P4 Charcoal | node topologi → panel; packet pulse; filter; salin email; cek jaringan | kursor kustom, parallax besar, kinetic type | +2,4–3,2 KB |
| KONSOL NOC | P1 Ivory / P4 Charcoal | cek jaringan; pemilih lapisan; `<details>`; filter | status palsu, LED, dashboard padat | +2,6–3,6 KB |
| PROMPT GADING | P1 Ivory / P4 Charcoal | chip perintah + output; type-on setelah klik | autoplay, log palsu, terminal layar penuh | +2,0–3,0 KB |
| RAK & KABEL | P1 Ivory / P4 Charcoal | port/kabel reaktif; filter; popover mikro | drag, flip 3D, tilt besar | +2,0–2,8 KB |
| PETA LAPISAN | P1 Ivory / P4 Charcoal | pemilih L1–L7; rail hop | poster warna, scroll-jacking | +2,2–3,0 KB |

---

## 7. Apa yang TIDAK harus dilakukan

| Jangan | Bukti / alasan |
|---|---|
| **Preloader layar penuh** | hardwareoperations `#preloader` + `preloader-spin 2s linear infinite` menutup layar; di riset sebelumnya (mariavasilyeva) loader menutup konten. Menambah waktu tunggu, kosong tanpa JS |
| **Kursor kustom yang menghilangkan kursor sistem** | hardwareoperations `*{cursor:none!important}`; extrafazant `cursor:url(...)` + teks di kursor. Menghilangkan affordance, tidak ada di sentuh, tidak terbaca pembaca layar |
| **Gerak otomatis >5 detik tanpa tombol pause** | WCAG 2.2.2; tailscale 150 dtk, petrillo 26–30 dtk, vercel 40 dtk, hardware 28 dtk. Bila marquee tetap ada: dekoratif (`aria-hidden`) + tombol pause |
| **Ketik/scramble otomatis saat load** | Konten jadi bergantung JS; pembaca layar mendengar per huruf. Ketik hanya setelah klik |
| **Scroll-jacking / scroll container kustom / horizontal scroll** | petrillo `.chapter-scroll` (4.993 px di 437 px); riset sebelumnya mencatat dokumen 5.598 px di 390 px. Merusak keyboard, trackpad, pembaca layar |
| **Kanvas/WebGL sebagai latar** | mariavasilyeva 4–5 canvas, aitormurillo 3, ntch 3; berat, tanpa fallback, tanpa JS kosong |
| **Kinetic type per huruf / split-text di teks utama** | flayks split-word; berisiko memotong kata di 390 px, mengacaukan urutan baca |
| **Status "online"/uptime/"sedang aktif" palsu** | Situs statis tidak tahu keadaan server/pengunjung; satu klaim palsu merusak seluruh halaman (spec §3) |
| **Analytics/CDN/pihak ketiga** | brittanychiang 4 origin luar, tailscale 16; melanggar F-08/G-02 |
| **Interaksi drag-only untuk konten inti** | petrillo jam/volume drag; wajib ada setara keyboard; jangan untuk konten inti |
| **Tilt 3D besar / `will-change` di banyak elemen** | Beban GPU di HP; A7 yang ada sudah dibatasi ±6° — jangan dinaikkan |
| **Command palette ⌘K untuk 7 tautan** | Overkill + focus trap; tidak ada masalah yang diselesaikan |
| **Animasi masuk untuk konten yang sudah di layar pertama dengan delay >0,5 dtk** | linear memakai `enter` 1000 ms — di situs lamaran, identitas + tombol CV harus terbaca hampir seketika |

---

## 8. Anggaran byte (diukur, bukan diasumsikan)

Diukur dari repo di VM103, 2026-12-28 (`gzip -c`):

| Berkas | Mentah | gzip |
|---|---|---|
| `index.html` | 24.252 B | 5.984 B |
| `assets/css/site.css` | 19.972 B | 4.956 B |
| `assets/js/site.js` | 6.586 B | 2.168 B |
| 3 font WOFF2 (Fraunces 600, Inter 400, IBM Plex Mono 400) | 56.408 B | ± sama (sudah terkompresi) |
| **Total beranda sekarang** | | **≈ 69,5 KB** |

Sisa ke target ~100 KB gzip ≈ **30 KB**. Usul alokasi untuk interaktivitas: CSS baru ≤ 2,5 KB gzip, JS baru ≤ 5 KB gzip, SVG inline tambahan ≤ 3 KB gzip → total ≈ 80 KB. Tanpa font baru, tanpa gambar raster, tanpa library (ADR-07 tetap).

---

## 9. Saran cek termurah sebelum mockup/implementasi dianggap lulus

1. **0 request luar**: `grep -Eo '(src|href)="https?://[^"]+"' docs/mockup/interaktif-*.html` untuk stylesheet/script/iframe; tautan `<a href>` ke GitHub/email tidak dihitung request.
2. **JS mati**: buka mockup dengan JavaScript dimatikan; hitung semua teks/tombol/panel masih ada; tidak ada elemen `opacity:0` (G-13).
3. **Reduced motion**: Chromium → Rendering → Emulate `prefers-reduced-motion: reduce`, muat ulang; `document.getAnimations()` harus 0 (atau tidak ada yang tak terbatas); semua `transitionDuration` = `0s`.
4. **Tanpa event sintetis**: uji hover/fokus dengan keyboard (Tab) — fokus harus terlihat; klik juga bekerja dengan Enter/Space untuk tombol.
5. **Target 44 px**: di 390 px, `getBoundingClientRect()` semua `button`, `summary`, `a` — semua ≥44×44.
6. **Berat**: `gzip -c` tiap berkas baru; jumlahkan dengan baseline 69,5 KB.
7. **Kontras**: pakai token `design.md` §2.1; jalur/node aktif memakai `--accent` / `--stroke` (sudah diukur 4,51:1 terang / 4,91:1 gelap di `--surface`).

---

## 10. Ringkasan 10 baris untuk direktur

1. Saya mengukur 20 situs nyata (portofolio, studio, produk teknis) pada 2026-12-28: yang paling relevan bukan yang paling ramai, melainkan yang **reaksinya jelas dan ringan** — ryodgie.com 52 KB dengan filter yang benar-benar menyaring (28→15 tautan), rauno.me 235 KB dengan tombol salin email yang mengumumkan "Copied email to clipboard" ke pembaca layar.
2. Tiga arah terkuat: **SINYAL HIDUP** (topologi di hero jadi kontrol: hover/fokus node → jalur + panel fakta CV), **KONSOL NOC** (strip status jujur: jam WITA + tombol "Cek jaringan" yang membaca jumlah permintaan nyata), dan **PROMPT GADING** (4 perintah terminal yang outputnya teks CV asli, mengetik hanya setelah klik).
3. Alasan: ketiganya memakai bahan yang sudah ada (SVG topologi, angka CV, 6 proyek), menambah interaksi **input → respons** yang sekarang belum ada, dan tetap di bawah +3 KB gzip masing-masing.
4. Pola paling murah yang berdampak paling besar: salin-email + `aria-live` (12 baris), filter chip proyek (20 baris), `<details>` natif (0 JS), "cek jaringan" (12 baris), dan pulse 600 ms (CSS).
5. Pola sedang yang layak: topologi interaktif, rail hop/scroll, pemilih lapisan keahlian — semuanya 35–70 baris JS dan tetap terbaca tanpa JS.
6. Yang harus ditolak tegas: preloader, `cursor:none` global, marquee >5 detik tanpa pause (WCAG 2.2.2), autoplay typing, scroll-jacking/scroll container kustom (petrillo 4.993 px di 437 px), kanvas/WebGL latar, library animasi.
7. Situs rujukan berat (linear 250 req, stripe 78 req/1.231 KB, tailscale 16 origin luar) bagus untuk belajar **nilai easing/durasi**, bukan untuk ditiru implementasinya.
8. Angka gerak yang saya sarankan berasal dari yang terukur: hover 120–180 ms, reveal 600–900 ms, hero ≤1,2 s, marquee 26–40 s; `--ease cubic-bezier(.16,1,.3,1)` yang sudah dipakai lintas situs (20×) dipertahankan.
9. Anggaran aman: baseline beranda terukur 69,5 KB gzip; sisa ke 100 KB ±30 KB — cukup untuk 5 KB JS + 2,5 KB CSS + 3 KB SVG baru.
10. Langkah berikutnya untuk `rupa`: pilih 3 dari 5 arah (saran saya: SINYAL HIDUP, KONSOL NOC, PROMPT GADING), lalu buat 3 mockup HTML yang bisa mencoba interaksinya — spesifikasi lengkap ada di §3, §4, §6.
