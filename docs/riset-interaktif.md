# Riset Interaktif — Referensi, Pola, dan Arah untuk dasril.my.id

| | |
|---|---|
| Versi | **v2 — 2026-12-28 (WITA)** · v1 2026-12-28; §1–§10 v1 dipertahankan utuh, tambahan v2 di §11–§14 |
| Penulis | nara (kartu kanban `t_8b1dcb17`) |
| Pembaca | `rupa` (kartu `t_c1efbac8`, desain + mockup) dan direktur |
| Repo | `LIinz27/portfolio`, file ini di `docs/riset-interaktif.md` |
| Masukan | `docs/spec.md` v1.3, `docs/adr.md` v1.3, `docs/design.md` v2, `docs/riset-desain.md`, perintah Sir 24 & 28 Des 2026 |
| Data mentah | `probe.json`, `browser1–3.json`, `cache/`, `ep_probe.json`, `ep_browser.json`, `heavy_sites.json`, `libsize/` di workspace kartu `t_8b1dcb17` (tidak di-commit) |
| Tanggal akses semua situs | **2026-12-28** |
| Lingkup | RISET saja — tidak ada kode situs yang diubah, tidak ada mockup dibuat. v2 menambah halaman error HTTP + pola berat |

**PEMBARUAN v2 (28 Des 2026) — dua perintah Sir yang masuk setelah v1 ditulis**

1. **Batasan lama dicabut (perintah Sir 24 Des).** 0 request eksternal, tanpa library/CDN, beranda ≤100 KB, tanpa foto, reduced-motion wajib — semuanya **tidak berlaku lagi** untuk desain baru. Semua pola "mahal" di §3(c) dan baris "jangan" di §7 sekarang **boleh**; lisensi, ukuran terukur, contoh, dan risiko ada di §11. Yang tetap berlaku hanya realitas hosting: statis di VM app lewat Cloudflare Tunnel; build step boleh; CDN boleh.
2. **Lingkup ditambah halaman error HTTP:** 404 NotFound, 403 Forbidden, 410 Gone, 500 Internal Server Error, 502 Bad Gateway, 503 Service Unavailable → 12 referensi terukur + aturan desain di §12. **Aturan Sir (tegas):** halaman error WAJIB memakai sistem desain yang sama dengan halaman utama yang dipilih nanti (token, font, header/footer, gerak yang sama) — bukan konsep terpisah; efek khas cukup **satu aksen** di dalam sistem itu.
3. Bagian v1 tidak dihapus; kalimat larangan di §3(c), §6, §7, §8, §10 diberi catatan "dicabut". Angka [T] v1 tetap berlaku karena diukur di hari yang sama.
4. Tiga arah BERAT bernama + ringkasan 10 baris versi baru ada di §13 dan §14.

> **Catatan v2:** blok "Batasan wajib" di bawah adalah saringan **v1** — sudah dicabut 24 Des. Disimpan untuk konteks supaya alasan pilihan v1 bisa ditelusuri; jangan dipakai menyaring usulan baru.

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

**Tiga lapis pengukuran, semua 2026-12-28 dari VM otak.**

1. **Statis** — unduh HTML + semua CSS same-origin + semua JS same-origin (`requests` 2.34, UA Chrome 131), lalu hitung: deklarasi `transition`/`animation`, nilai durasi, sebaran `cubic-bezier()`, nama `@keyframes`, pola di JS (`IntersectionObserver`, `requestAnimationFrame`, `pointermove`, `matchMedia`, `prefers-reduced-motion`, `animation-timeline`, nama library). [T]
2. **Browser** — Chromium headless (browser-use), viewport **780×437**, tunggu 2,5 detik setelah load: jumlah & `transferSize` resource (`performance.getEntriesByType('resource')`), origin luar, animasi yang sedang berjalan (`document.getAnimations()`), jumlah elemen ber-`transition` (`getComputedStyle`), kontrol interaktif (`button`, `a[href]`, `details`, `input`, `[aria-expanded]`, `canvas`, `video`), dan aturan CSS same-origin (`document.styleSheets`). [T]
3. **Uji interaksi** — event sintetis (klik, `mousemove`) di beberapa situs. Dua hasil yang bisa dipercaya: tombol "Copy email" rauno.me → region `aria-live` berubah menjadi `"Copied email to clipboard"`; klik chip "Web" di ryodgie.com → tautan tampak 28 → 15. [T]
   Catatan kejujuran: event sintetis **tidak selalu** memicu handler (spotlight brittanychiang tidak berubah pada uji `mousemove` sintetis) — untuk situs itu buktinya adalah **kode sumber yang dibaca**, bukan hasil tes.
4. **Halaman error (v2, 2026-12-28)** — 30+ URL error diuji dengan `requests` (status HTTP sungguhan, ukuran HTML, penanda teknik); 13 halaman error dibuka di Chromium headless 780×437 (transferSize seluruh resource, canvas, tombol, origin luar). Halaman yang memblokir (Cloudflare challenge, redirect `/unsupported`) dicatat gagal — bukan dikira-kira.
5. **Ukuran library (v2, 2026-12-28)** — versi & lisensi dari `registry.npmjs.org/<pkg>/latest`; berkas rilis diunduh dari `unpkg.com`/`cdn.jsdelivr.net` lalu diukur dengan `gzip -9`; untuk Three.js dan Motion, bundel kecil `--bundle --minify --format=esm` dibuat dengan esbuild 0.28.2 supaya kelihatan ukuran setelah tree-shake. [T]

**Yang tidak bisa saya pastikan dari luar**

- Saya tidak merekam video per situs. "Yang bergerak" = jejak yang terukur (keyframe, durasi, handler, `getAnimations`), bukan klaim "saya menonton seluruh animasinya".
- Angka **KB = `transferSize` saat load di viewport 780×437**; bisa berbeda karena cache/CDN dan karena lebar layar. "JS mentah" = byte file yang diunduh sebelum gzip.
- CSS/JS dari CDN lintas-origin tidak bisa dibaca lewat `document.styleSheets` (linear.app, stripe.com, tailscale.com) — situs itu diukur lewat browser, sisanya lewat kombinasi.
- Apakah sebuah gerak *terasa* enak — itu penilaian saya, ditandai [D].
- **(v2)** Berat halaman error = `transferSize` di Chromium headless 780×437 pada kunjungan pertama (setelah ±3 dtk); bisa bergeser karena CDN/cache/geo. Situs yang gagal diukur di browser dicatat gagal, tidak dikira-kira: LEGO (Cloudflare challenge), Active Theory (redirect `/unsupported`), hetzner.com (timeout).
- **(v2)** Harga & lisensi library dibaca 2026-12-28; bisa berubah (GSAP pernah berbayar untuk plugin "Club", sekarang gratis — bukti di §11.1). Rive tidak saya ukur/dicek harganya.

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

> **Catatan v2 (28 Des):** "mahal" di bagian ini = ongkos byte/risiko, **bukan larangan** sejak 24 Des. Kelas (c) boleh dipakai — ukuran terukur, lisensi, contoh, dan kapan pantas ada di §11.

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

> **Status v2:** kelas ini **boleh**. Kolom "Risiko" = informasi ongkos/a11y/mobile, bukan veto. Angka v2 ditambahkan di baris yang relevan; rincian §11.

| Pola | Contoh terukur | Byte [D] | Risiko |
|---|---|---|---|
| Kursor kustom pengganti (`cursor:none` global) | hardwareoperations: `*{cursor:none!important}` + gizmo; extrafazant: cursor SVG + marquee teks | 2–4 KB + CSS | Menghilangkan affordance klik; tidak ada di sentuh; label kursor tidak terbaca pembaca layar. v2: **boleh** — kalau mau, hanya `pointer:fine`, jangan sembunyikan kursor sistem di kontrol penting (§11.2) |
| Drag knob/jam (drag-only) | petrillo.studio jam + volume | 3–6 KB | Butuh setara keyboard; bentrok dengan scroll di HP; `pointer capture` merepotkan |
| Kinetic type per huruf / scramble | flayks split-word; extrafazant SplitText | 2–5 KB + lib; **diukur: SplitText 3,6 KB gzip, Splitting.js 1,7 KB** | Urutan baca pembaca layar; layout thrash; di 390 px rawan terpotong |
| Kanvas/WebGL latar | mariavasilyeva 4–5 canvas; aitormurillo 3; ntch 3 | 15–200 KB; **diukur: Three.js 0.188.0 tree-shake minimal 134,8 KB gzip; bruno-simon.com total 3.423 KB** | GPU/baterai; tanpa fallback; tanpa JS kosong (v2: boleh — §11.1–11.3) |
| Library timeline/scroll (GSAP + ScrollTrigger, Lenis) | extrafazant, 108.supply | **diukur: GSAP 27,8 + ScrollTrigger 17,6 + SplitText 3,6 + Lenis 6,8 KB gzip** | ADR-07 v1 dicabut. Info: Lenis 1.3.32 punya `respectReducedMotion` default true dan `smoothKeyboard` default false (README) — risiko tinggal scroll yang diambil alih bila tanpa fallback |
| Scroll container kustom / scroll-jacking | petrillo `.chapter-scroll` (4.993 px di dalam 437 px) | — | Navigasi keyboard/`PageDown`/pembaca layar rusak; v2: boleh, tapi lihat mitigasi §11.2 |
| Command palette (⌘K) | — (untuk 7 anchor) | 3–5 KB | Focus trap; overkill untuk satu halaman |
| View Transitions antar-dokumen | antfu.me, maggieappleton | 0,2–1 KB (CSS) | v2: native, didukung luas (caniuse 2026-12-28: single-doc 93,33% usage; cross-doc Chrome 126+/Safari 18.2+/Firefox 162+) — boleh untuk transisi antar halaman, bukan untuk toggle ID↔EN di halaman yang sama |

---

## 4. Pola khusus tema "Network & Infra" — ide yang bisa dibuat tanpa library

> v2: semua ide di sini tetap valid (murah). Ide berat bertema sama (WebGL topologi, tunnel sinematik, meja operator) ada di §13.

Semua ide memakai bahan yang sudah ada di situs: topologi SVG (12 node, 10 garis), angka CV (100+ titik CCTV, 20–40 kasus PC, 97, 10 ms, 3.61, MTCNA 2602NA6309), 6 kartu proyek, 6 sertifikat. **Tanda**: ✅ usul kuat · △ opsional · ✗ jangan.

| # | Ide | Cara tanpa lib | Kelas | A11y & reduced-motion | Status |
|---|---|---|---|---|---|
| 1 | **Topologi hidup** — hover/fokus node menyorot jalur + panel detail (mis. router → "MikroTik, MTCNA 2602NA6309") | Data detail disimpan sebagai `<dl>` tersembunyi di HTML; JS hanya mengganti `textContent` + kelas `is-active`; node SVG ditimpa tombol transparan ≥44 px atau dipasangkan daftar tombol di sebelah | b | Panel `aria-live="polite"`; Enter/Space; line highlight tanpa animasi saat reduced-motion; tanpa JS = daftar `<dl>` tetap terbaca | ✅ |
| 2 | **Cek jaringan** — tombol "Cek jaringan" menjalankan `performance.getEntriesByType('resource')` lalu menampilkan "N permintaan, 0 origin luar, ±X KB" | ~12 baris; hasil dihitung saat diklik, bukan angka karangan | a | Angka berasal dari browser pembaca sendiri; `aria-live`; sediakan fallback "tidak didukung" | ✅ (paling jujur untuk tema ini) |
| 3 | **Filter proyek per domain** — Semua / Infra / Web / Tooling; hitungan "3/6" | `hidden` + `aria-pressed`; ~20 baris (pola ryodgie: 28→15) | a | Tanpa JS semua tampil; tombol tidak dihapus | ✅ |
| 4 | **Salin email** dengan status "Email disalin" | `navigator.clipboard` + `aria-live`; ~12 baris (pola rauno) | a | `aria-live="polite"`; teks email bisa diseleksi manual | ✅ |
| 5 | **Disclosure `<details>`** "Cara situs ini dikirim": Cloudflare Tunnel → nginx → VM app (homelab) | HTML natif; 0 JS | a | `summary` ≥44 px; semua teks di DOM | ✅ |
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

## 6. Lima arah/konsep bernama v1 (semua memakai pola murah–sedang)

> **v2:** lima arah ini tetap berlaku sebagai lapisan hemat; tiga arah **BERAT** bernama ada di §13. Kolom "Pola mahal yang ditolak" di §6.6 adalah penilaian v1 — sejak 24 Des pilihan itu **boleh** (§11).

Nama ini baru; tidak memakai nama varian v1 yang ditolak (`varian-1-topologi`, `varian-2-log-lapangan`, `varian-3-papan-sistem`).
Light = palet P1 Editorial Ivory (`--bg #F3EFE6`, `--fg #191612`, `--accent #8E4F22`); Dark = palet P4 Charcoal Ivory (`--bg #0C0B09`, `--fg #F3EDE1`, `--accent #DCA96E`). Token, tipografi (Fraunces/Inter/IBM Plex Mono), dan 13 animasi A1–A12+A14 yang sudah ada **tidak diganti** — kelima arah menambah interaksi di atasnya.

### 6.1 **SINYAL HIDUP** — topologi jadi alat
Struktur sekarang dipertahankan; SVG topologi di hero (12 node, 10 garis) berubah dari hiasan jadi kontrol: hover/fokus node menyorot jalurnya dan mengganti isi panel detail (MikroTik MTCNA, 100+ titik CCTV, 20–40 kasus PC, server homelab VM app/VM dev), klik/tap mengunci pilihan; satu titik paket berjalan di jalur aktif 600 ms.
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

## 7. Risiko berdasar bukti — dulu "jangan", sejak 24 Des **informasi** (bukan larangan)

**Status v2 per baris (28 Des):**

- **Sudah boleh** (tanpa syarat Sir; ongkos & risiko = info §11): preloader layar penuh · kursor kustom · gerak otomatis >5 dtk · ketik/scramble otomatis · scroll-jacking / scroll container kustom · kanvas/WebGL latar · kinetic type per huruf · analytics/CDN/pihak ketiga · drag · tilt 3D besar · command palette · animasi masuk ber-delay.
- **Tetap salah secara teknis** (bukan selera, jangan ditiru): status "online"/uptime palsu · angka/fakta karangan · halaman error yang mengembalikan status 200 · mengklaim "0 request eksternal" padahal ada pihak ketiga.
- **Sangat disarankan dipertahankan** walau bukan gerbang lagi: `prefers-reduced-motion`, tombol pause untuk loop, fungsi setara keyboard, kontras, `aria-live` untuk perubahan teks — semuanya disebut di kolom bukti di bawah.

| Jangan (v1) | Bukti / alasan |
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

## 8. Anggaran byte v1 (diukur; sejak v2 informasi, bukan batas)

> v2: target ≤100 KB **bukan syarat lagi**. Tabel ini berguna sebagai baseline; ongkos library terukur ada di §11.1 dan §11.3.

Diukur dari repo di VM dev, 2026-12-28 (`gzip -c`):

| Berkas | Mentah | gzip |
|---|---|---|
| `index.html` | 24.252 B | 5.984 B |
| `assets/css/site.css` | 19.972 B | 4.956 B |
| `assets/js/site.js` | 6.586 B | 2.168 B |
| 3 font WOFF2 (Fraunces 600, Inter 400, IBM Plex Mono 400) | 56.408 B | ± sama (sudah terkompresi) |
| **Total beranda sekarang** | | **≈ 69,5 KB** |

Sisa ke target ~100 KB gzip ≈ **30 KB**. Usul alokasi v1 (arsip): CSS baru ≤ 2,5 KB gzip, JS baru ≤ 5 KB gzip, SVG inline tambahan ≤ 3 KB gzip → total ≈ 80 KB; tanpa font baru, tanpa gambar raster, tanpa library (ADR-07). **Sejak 24 Des angka ini bukan batas** — tetap berguna untuk membandingkan: +GSAP+ScrollTrigger 45,4 KB → ±115 KB; +Three.js tree-shake 134,8 KB → ±205 KB; +satu video 1–4 MB [D]. Varian berat boleh makan 1–3 MB (bruno-simon.com 3.423 KB; Nintendo 404 1.567 KB).

---

## 9. Saran cek termurah sebelum mockup/implementasi dianggap lulus

> Ditulis saat batasan v1 masih berlaku. Sejak v2 jadikan **saran mutu**, kecuali butir 8–9 (status HTTP & konsistensi halaman error) yang tetap wajib teknis.

1. **0 request luar**: `grep -Eo '(src|href)="https?://[^"]+"' docs/mockup/interaktif-*.html` untuk stylesheet/script/iframe; tautan `<a href>` ke GitHub/email tidak dihitung request.
2. **JS mati**: buka mockup dengan JavaScript dimatikan; hitung semua teks/tombol/panel masih ada; tidak ada elemen `opacity:0` (G-13).
3. **Reduced motion**: Chromium → Rendering → Emulate `prefers-reduced-motion: reduce`, muat ulang; `document.getAnimations()` harus 0 (atau tidak ada yang tak terbatas); semua `transitionDuration` = `0s`.
4. **Tanpa event sintetis**: uji hover/fokus dengan keyboard (Tab) — fokus harus terlihat; klik juga bekerja dengan Enter/Space untuk tombol.
5. **Target 44 px**: di 390 px, `getBoundingClientRect()` semua `button`, `summary`, `a` — semua ≥44×44.
6. **Berat**: `gzip -c` tiap berkas baru; jumlahkan dengan baseline 69,5 KB.
7. **Kontras**: pakai token `design.md` §2.1; jalur/node aktif memakai `--accent` / `--stroke` (sudah diukur 4,51:1 terang / 4,91:1 gelap di `--surface`).
8. **(v2) Status HTTP halaman error benar**: `curl -sI https://dasril.my.id/tidak-ada | head -1` → `404`; 403/410/500/502/503 diuji lewat `location` nginx sementara (mis. `location = /uji-403 { return 403; }` + `error_page 403 /403.html`) — semua harus mengembalikan kode aslinya, bukan 200.
9. **(v2) Halaman error satu sistem**: `<link rel="stylesheet">`, token, header, footer, dan font sama dengan beranda; **satu aksen** saja; teks ID dan EN ada; tombol kembali ke beranda.

---

## 10. Ringkasan 10 baris untuk direktur (v1 — ditulis sebelum batasan dicabut; versi v2 di §14)

1. Saya mengukur 20 situs nyata (portofolio, studio, produk teknis) pada 2026-12-28: yang paling relevan bukan yang paling ramai, melainkan yang **reaksinya jelas dan ringan** — ryodgie.com 52 KB dengan filter yang benar-benar menyaring (28→15 tautan), rauno.me 235 KB dengan tombol salin email yang mengumumkan "Copied email to clipboard" ke pembaca layar.
2. Tiga arah terkuat: **SINYAL HIDUP** (topologi di hero jadi kontrol: hover/fokus node → jalur + panel fakta CV), **KONSOL NOC** (strip status jujur: jam WITA + tombol "Cek jaringan" yang membaca jumlah permintaan nyata), dan **PROMPT GADING** (4 perintah terminal yang outputnya teks CV asli, mengetik hanya setelah klik).
3. Alasan: ketiganya memakai bahan yang sudah ada (SVG topologi, angka CV, 6 proyek), menambah interaksi **input → respons** yang sekarang belum ada, dan tetap di bawah +3 KB gzip masing-masing.
4. Pola paling murah yang berdampak paling besar: salin-email + `aria-live` (12 baris), filter chip proyek (20 baris), `<details>` natif (0 JS), "cek jaringan" (12 baris), dan pulse 600 ms (CSS).
5. Pola sedang yang layak: topologi interaktif, rail hop/scroll, pemilih lapisan keahlian — semuanya 35–70 baris JS dan tetap terbaca tanpa JS.
6. Yang harus ditolak tegas: preloader, `cursor:none` global, marquee >5 detik tanpa pause (WCAG 2.2.2), autoplay typing, scroll-jacking/scroll container kustom (petrillo 4.993 px di 437 px), kanvas/WebGL latar, library animasi. — **DICABUT 24 Des; lihat §11 & §14.**
7. Situs rujukan berat (linear 250 req, stripe 78 req/1.231 KB, tailscale 16 origin luar) bagus untuk belajar **nilai easing/durasi**, bukan untuk ditiru implementasinya.
8. Angka gerak yang saya sarankan berasal dari yang terukur: hover 120–180 ms, reveal 600–900 ms, hero ≤1,2 s, marquee 26–40 s; `--ease cubic-bezier(.16,1,.3,1)` yang sudah dipakai lintas situs (20×) dipertahankan.
9. Anggaran aman: baseline beranda terukur 69,5 KB gzip; sisa ke 100 KB ±30 KB — cukup untuk 5 KB JS + 2,5 KB CSS + 3 KB SVG baru.
10. Langkah berikutnya untuk `rupa`: pilih 3 dari 5 arah (saran saya: SINYAL HIDUP, KONSOL NOC, PROMPT GADING), lalu buat 3 mockup HTML yang bisa mencoba interaksinya — spesifikasi lengkap ada di §3, §4, §6.


---

## 11. Pola BERAT yang kini boleh — lisensi, ukuran terukur, kapan pantas (v2, 28 Des 2026)

**Cara baca.** Semua angka di bagian ini **[T]** (diukur 2026-12-28) kecuali ditandai [K]/[D]. Versi & lisensi dibaca dari `registry.npmjs.org/<pkg>/latest`; berkas rilis diunduh dari `unpkg.com` lalu `gzip -9`; Three.js & Motion juga di-bundle esbuild 0.28.2 (`--bundle --minify --format=esm`) untuk ukuran setelah tree-shake. Ukuran gzip ≠ ukuran di CDN (brotli biasanya lebih kecil — tidak saya ukur).

### 11.1 Library — versi, lisensi/harga, ukuran

| Library / tool | Versi (rilis npm) | Lisensi / harga (dicek 2026-12-28) | Ukuran terukur [T] | Catatan |
|---|---|---|---|---|
| **GSAP** core | 3.15.1 (2026-11-04) | **Gratis** — "Standard 'No Charge' GSAP License": boleh untuk proyek komersial; **semua plugin termasuk SplitText, MorphSVG, ScrollSmoother ikut gratis**. Halaman harga: "GSAP is now 100% free for all users"; FAQ lisensi: "Can I really use GSAP in commercial projects without paying anything? Yes, really!". Satu larangan: dipakai membuat tool builder animasi visual yang bersaing dengan Webflow. [K: gsap.com/pricing, gsap.com/community/standard-license] | 71,6 KB raw → **27,8 KB gzip** | timeline, tween, `matchMedia`, `gsap.context` |
| **GSAP ScrollTrigger** | 3.15.1 | sama | 43,6 → **17,6 KB** | pin, scrub, scroll-linked timeline |
| **GSAP SplitText** | 3.15.1 | sama | 7,8 → **3,6 KB** | pecah teks per huruf/kata/baris (dulu plugin berbayar, sekarang gratis) |
| **GSAP ScrollSmoother** | 3.15.1 | sama | 13,1 → **5,4 KB** | butuh ScrollTrigger; alternatif Lenis |
| **Lenis** | 1.3.32 (2026-12-18) | MIT | 24,1 → **6,8 KB** | opsi `respectReducedMotion` default `true`, `smoothKeyboard` default `false` (README 1.3.32) |
| **Three.js** | 0.188.0 (2026-12-21) | MIT | paket penuh: `three.module.js` 659,2 + `three.core.js` 1.465,8 KB raw (130,9 + 289,7 KB gzip). **Bundel tree-shake minimal** (Scene, PerspectiveCamera, WebGLRenderer, Mesh, BufferGeometry, Line, Points, SphereGeometry, Raycaster): 552,2 KB raw → **134,8 KB gzip** | paket 0.188 tidak mengirim `.min.js`; mengecil lewat bundler |
| **Motion** (motion.dev) | 15.0.3 (2026-12-15) | MIT | `dist/motion.js` 204,8 → **70,4 KB**; tree-shake (`animate, scroll, inView, stagger`) 94,7 → **35,8 KB** | alternatif GSAP; dari tim Framer Motion |
| **@react-three/fiber** | 9.8.2 (2026-10-14) | MIT | butuh React + three — tidak diukur [D ±190 KB gzip total] | hanya kalau situs pindah ke React |
| **lottie-web** | 5.13.0 (2025-05-21) | MIT | `lottie.min.js` 298,5 → **74,3 KB**; `lottie_light.min.js` 164,4 → **45,4 KB** (+ JSON animasi) | animasi After Effects |
| **Splitting.js** | 1.1.0 (2024-05-31) | MIT | 3,8 → **1,7 KB** | split teks ringan |
| **SplitType** | 0.3.4 (2023-10-22) | ISC | `dist/index.js` 42,7 → 12,0 KB (tanpa minify) | alternatif SplitText |
| **View Transitions API** | native | 0 KB | Chrome/Edge 111+, Safari 18+, Firefox 144+ (single-document; caniuse 2026-12-28: 93,33% usage). Cross-document: Chrome/Edge 126+, Safari 18.2+, Firefox 162+ (caniuse) | tanpa library |
| **Rive** (runtime web) | — | **tidak saya cek** — jangan dianggap gratis | belum diukur | disebut di §12 sebagai tren 404 interaktif [K: rive.app/blog] |

### 11.2 Pola berat: cara pakai yang bagus, kapan pantas, risikonya

Kolom "kapan pantas" = penilaian [D]; contoh = angka [T] dari §2/§12 kecuali disebut lain.

| Pola | Library / cara | Contoh terukur | Kapan pantas | Risiko (info, bukan larangan) |
|---|---|---|---|---|
| **WebGL / 3D** | Three.js 134,8 KB gzip (+ shader GLSL sendiri 0 KB) | bruno-simon.com: 3.423 KB, 63 req, 1 canvas (JS 928 KB, GLB 625 KB, wasm 515+279 KB) · mariavasilyeva 4–5 canvas, JS 314 KB · ntch.design JS 853 KB · aitormurillo 3 canvas | kalau 3D-nya menjawab tema (topologi 12 node); jangan 3D tanpa alasan | GPU/baterai HP; WebGL gagal/mati → perlu fallback SVG/2D; teks di dalam 3D tidak terbaca pembaca layar |
| **Scroll-linked storytelling / pin** | GSAP ScrollTrigger 17,6 KB | 108.supply (GSAP+ScrollTrigger, 38 video, 1.278 KB) · extrafazant (GSAP+ScrollTrigger+SplitText, 7 video, 574 KB, 16 origin luar) | 1–3 seksi cerita; pin hero untuk satu scrollytelling | scroll terasa "ditahan"; keyboard/AT; sediakan lompat-anchor; jangan >4 layar |
| **Smooth scroll** | Lenis 6,8 KB | studiofreight.com/404 dan 108.supply menyebut Lenis di HTML | opsional; efek halus lintas halaman | Lenis 1.3.32: `respectReducedMotion` default true; keyboard tidak di-smooth (`smoothKeyboard` false); tetap uji PageDown/AT |
| **Preloader** | CSS/JS sendiri 0–2 KB | hardwareoperations: `#preloader` + `preloader-spin 2s linear infinite` | maks 1 dtk, ada tombol lewati, sekali per sesi | menutup konten = waktu tunggu; tanpa JS harus hilang sendiri — jangan pernah bergantung padanya |
| **Kursor kustom / magnet** | JS sendiri 2–4 KB | hardwareoperations `*{cursor:none!important}` + label koordinat · extrafazant `cursor:url(svg)` + teks marquee di kursor | hanya `(pointer:fine)`; kursor sistem tetap ada di kontrol penting | tidak ada di sentuh; label kursor tidak terbaca AT |
| **Kinetic typography** | SplitText 3,6 KB / Splitting 1,7 KB | flayks (`jump-cut`, 11 video) · extrafazant | judul/seksi, 1–2 tempat | urutan baca pembaca layar; kata terpotong di 390 px; jadikan lapisan `aria-hidden` + teks asli |
| **View Transitions** | native, 0 KB | joshwcomeau 11 aturan · maggieappleton 14 | transisi antar halaman (ID↔EN, proyek↔beranda) | durasi harus pendek (≤0,3–0,4 dtk); hormati reduced-motion |
| **Video / foto besar** | `<video muted playsinline poster>` | 108.supply 38 video dalam 1.278 KB · PlayStation 404 989 KB / 50 req · Slack 404 1 JPEG 922 KB · extrafazant 7 video | 1 loop pendek tanpa suara; poster gambar; tidak autoplay bersuara | byte & baterai; 1 JPEG bisa lebih berat dari seluruh beranda sekarang (69,5 KB); sediakan gambar statis |
| **Lottie / Rive** | lottie_light 45,4 KB + JSON | belum ada situs terukur (contoh hanya dari blog Rive [K]) | ilustrasi kecil (ikon/karakter), bukan teks utama | JSON terpisah per animasi; tanpa JS perlu gambar fallback |
| **Audio** | Web Audio / `<audio>` (0 KB lib) | petrillo.studio "volume: drag" · Kualo 404 "Turn sound on" · Troy Hunt 404 video | hanya setelah klik pengguna; sediakan mute | autoplay diblokir browser; WCAG 1.4.2 (kontrol suara) |

### 11.3 Situs berat yang diukur khusus di v2

| Situs | Ukuran & hasil | Pelajaran |
|---|---|---|
| **bruno-simon.com** (portofolio 3D) | 3.423 KB / 63 req / 1 canvas; top: JS 928 KB, `areas-compressed.glb` 625 KB, `basis_transcoder.wasm` 515 KB, `terrain.ktx` 342 KB, `draco_decoder.wasm` 279 KB; 3 origin luar | "portofolio 3D" = pengalaman 3,4 MB; bagus untuk belajar, bukan untuk halaman lamaran |
| **activetheory.net** (studio WebGL) | Chromium headless dialihkan ke `/unsupported` (209 KB): "Your browser is not supported" | situs kelas WebGL memblokir browser tanpa dukungan; risiko: pengunjung dengan WebGL mati tidak melihat apa-apa |

Contoh lain (dari §2, sudah terukur): extrafazant 574 KB / 16 origin luar · 108.supply 1.278 KB / 74 req · ntch.design JS 853 KB · mariavasilyeva JS 314 KB.

### 11.4 Yang tetap berlaku soal hosting (realitas, bukan larangan)

- Situs akhir **statis** di VM app lewat Cloudflare Tunnel (nginx). Library boleh: (a) di-vendor ke repo lewat build step (esbuild/Vite menggabung + meminify → file statis), atau (b) dimuat dari CDN saat runtime (menambah request eksternal; dulu dilarang, sekarang boleh — kalau dipakai, catat di dokumen).
- Build step diperbolehkan; hasilnya tetap file statis tanpa server Node.
- Ongkos/berat **dilaporkan**, tidak dipotong: baseline beranda 69,5 KB gzip + pilihan library (tabel 11.1) + media.

---

## 12. Halaman error HTTP — 403, 404, 410, 500, 502, 503 (v2, perintah Sir 28 Des)

### 12.1 Aturan yang mengikat

- **Satu sistem dengan halaman utama yang dipilih** (tegas dari Sir): token (`--bg`, `--fg`, `--muted`, `--accent`, `--rule`, `--stroke`), font (Fraunces/Inter/IBM Plex Mono di varian sekarang), header/nav, footer, dan gerak yang sama. Bukan konsep terpisah, bukan halaman lucu yang tidak nyambung.
- **Efek khas 404 cukup satu aksen** di dalam sistem itu (usulan konkret di 12.4).
- Dua bahasa ID/EN seperti halaman lain; `robots: noindex` seperti `404.html` sekarang.
- **Status HTTP harus benar** (`curl -I` → 404, bukan 200). Dari 12 referensi di 12.2, **3 mengembalikan 200** (Discord, PlayStation, Dribbble) — soft-404; jangan ditiru. [T]

### 12.2 Dua belas referensi halaman error nyata — diukur 2026-12-28

"Berat" = total `transferSize` Chromium headless (viewport 780×437) setelah ±3 dtk, kunjungan pertama. "Status" = status HTTP sungguhan dari fetch `requests`. Semua [T] kecuali ditandai.

| # | Halaman (URL) | Status | Yang dibuat | Caranya | Berat terukur | Nilai untuk tema network/infra |
|---|---|---|---|---|---|---|
| 1 | **GitHub 404** — https://github.com/&lt;nama-acak&gt; | 404 | "Page not found" + kotak pencarian "Find code, projects, and people on GitHub" + tautan Docs · Status · @githubstatus | search + tautan; shell aplikasi penuh | 1.529 KB / 71 req | netral. Pola "pulihkan dengan pencarian" paling berguna. 2 origin luar (githubassets, collector). |
| 2 | **Slack 404** — https://slack.com/404 | 404 | "There's been a glitch…" + 2 tautan | HTML 1,7 KB + latar JPEG 922 KB + logo 5 KB | 949 KB / 3 req | HTML kecil ≠ ringan; satu foto = 97% berat. |
| 3 | **Discord 404** — https://discord.com/404 | **200** | Wumpus & semangkuk mi: "Wrong turn? You look lost, stranger…" | ilustrasi + nav; 6 origin luar | 1.177 KB / 35 req | lucu & ber-brand; status 200 = jangan ditiru. |
| 4 | **Kualo 404** — https://www.kualo.com/404 | 404 | **Mini-game** "bad bots" di 4 `<canvas>`: tombol "Play the game", "Turn sound on", "Pause"; skor 50.000 dapat hosting | game JS canvas; 1 origin luar (cloudflareinsights) | 94 KB / 6 req (decoded 213 KB) | game easter egg paling matang yang saya ukur; ada kontrol suara + pause. |
| 5 | **Josh W. Comeau 404** — https://www.joshwcomeau.com/404 | 404 | **Lampu senter** mengikuti kursor + tombol nyata "Disable flashlight effect" | spotlight CSS/JS + tombol opt-out | 348 KB / 25 req | satu aksen interaktif + kontrol mematikan — template mental terbaik untuk 404 kita. |
| 6 | **Troy Hunt 404** — https://www.troyhunt.com/404 | 404 | "…watch me fall off a mechanical surfboard instead" — video di balik tombol "watch me", poster 30 KB | `<video>` klik-untuk-putar | 43 KB / 8 req | easter egg murah (1 video, 1 tombol). |
| 7 | **MikroTik 404** — https://mikrotik.com/404 | 404 | "404 This is not the place you are looking for." + astronot | statis; 3 font JetBrains Mono 90–93 KB | 325 KB / 6 req | **vendor jaringan** — paling dekat tema; tanpa interaksi; berat karena font. |
| 8 | **Hello Monday 404** — https://www.hellomonday.com/404 | 404 | "404. Page not found. Nothing to see here. Let's go home!" | statis; 2 font | 139 KB / 11 req | contoh studio "tenang, satu sistem". |
| 9 | **Nintendo 404** — https://www.nintendo.com/us/404/ | 404 | "Whoops! The info you're looking for can't be found!" + ilustrasi + search | Next.js | 1.567 KB / 50 req | ilustrasi ramah; berat. |
| 10 | **PlayStation 404** — https://www.playstation.com/en-id/404/ | **200** | "Before we send Astro Bot on a rescue mission…" + karakter + video | gambar + video | 989 KB / 50 req | karakter = modal brand; status 200. |
| 11 | **Dribbble 404** — https://dribbble.com/404 | **200** | "Whoops, that page is gone… feast your eyes upon these tantalizing popular designs matching the color" | warna + search | HTML 20,6 KB (tidak di-render browser) | ubah jalan buntu jadi jelajah konten lain — ide untuk 404 kita. |
| 12 | **Airbnb 404** — https://www.airbnb.com/404 | 404 | "Oops! We can't seem to find the page… Error code: 404" + tautan bantuan | statis; 1 PNG 161 KB | 183 KB / 4 req | pola "satu sistem, tanpa aksen" — paling dekat gaya yang mungkin dipakai situs ini. |

Sudah diukur, tidak masuk tabel: **Studio Freight 404** (404; 660 KB / 62 req, 7 origin luar) · **Figma 404** (404; HTML 5,4 KB) · **MDN 404** (404; HTML 86,9 KB) · **BBC 404** (404; 123 KB / 3 req) · **Spotify 404** (200; versi ID "Halaman ini nggak nyambung", HTML 45,7 KB — contoh lokalisasi) · **Cloudflare 404** (404; HTML 106,3 KB) · **MongoDB 404** · **NASA 404** (HTML 193,5 KB). Gagal diukur: **LEGO 404** (Cloudflare challenge di browser), **Active Theory 404** (redirect ke beranda), **Linode 404** (403 "Forbidden" — halaman 403 sungguhan, tapi polos).

**Chrome dino game (easter egg paling dikenal).** Tidak punya URL untuk diukur, tapi sumbernya publik: `chromium/chromium` → `components/neterror/resources/dino_game/` — 19 berkas TypeScript, total **±139 KB sumber** (`offline.ts` 56,1 KB, `trex.ts` 16,3 KB, `horizon.ts` 12,3 KB, `distance_meter.ts` 11,4 KB, …) + sprite; angka dari GitHub API 2026-12-28 [T]. Pelajaran: game mini pun puluhan KB logika → di situs portofolio cukup **satu aksen** (atau satu game kecil di 404), bukan di semua halaman. Sumber pola terminal-404 ada di blog (Roman Frolov, "Creating a Terminal-Style 404 Page") [K] — bukan situs terukur.

### 12.3 Apa yang benar-benar bisa tampil di hosting kita (temuan penting)

- **Sekarang:** nginx (VM app) hanya punya `error_page 404 /404.html;` (docs/DEPLOY.md baris 86) dan `404.html` cuma 1.812 B — satu section + footer, **tanpa header/nav** dan tanpa `site.js`. Belum ada 403/410/500/502/503. [T: dibaca dari repo 2026-12-28]
- **Bisa:** nginx bisa melayani file statis untuk semua kode lewat `error_page 403 /403.html; error_page 410 /410.html;` dst. (kode yang diputuskan nginx sendiri — mis. `return 403`, `return 503` saat maintenance, `limit_req`). 403/410 bisa diuji lewat location sementara.
- **Tidak bisa (atau terbatas):** kalau origin/tunnel mati, pengunjung melihat **halaman Cloudflare 1033** ("Cloudflare is currently unable to resolve it"), bukan halaman kita [K: developers.cloudflare.com/…/error-1033]. Custom Errors Cloudflare **hanya untuk paket berbayar — Free: No**; dan Error Pages Cloudflare tidak berlaku untuk status `500, 501, 503, 505` (Custom Error Rules bisa, juga berbayar) [K: developers.cloudflare.com/rules/custom-errors, diakses 2026-12-28].
- **Artinya, jujur:** 404/403/410 (dan 503 maintenance dari nginx) bisa memakai desain kita. **502/503 yang lahir di edge Cloudflare saat tunnel mati tidak** — itu batas paket, bukan pilihan desain. 500 hanya relevan sebagai halaman kelengkapan/uji (situs statis tidak punya aplikasi yang crash).

### 12.4 Usulan: satu templat, enam akhir cerita (desain, bukan mockup)

Kerangka sama untuk enam kode: header + nav situs (sama), `<h1>` besar dengan **kode** + nama status, satu paragraf penyebab jujur, 2–3 tautan pemulihan (Beranda / CV / Proyek), footer sama. **Satu aksen** = satu garis traceroute (SVG/CSS) berbentuk sama; yang berbeda hanya akhirnya. Gerak: satu pulse 500–800 ms sekali (CSS), mati di `prefers-reduced-motion`. Boleh diberi respons pointer (gaya flashlight joshwcomeau) asal ada tombol "Matikan efek" seperti di sana.

| Kode | Arti | Pesan ID satu baris | Akhir aksen (garis/hop) |
|---|---|---|---|
| **404 Not Found** | alamat tidak ada | "Tidak ada rute ke alamat ini." | garis berhenti di hop 4, tanpa balasan |
| **403 Forbidden** | akses ditolak | "Firewall menolak permintaan ini." | garis berhenti di gerbang (segmen putus, penanda tolak) |
| **410 Gone** | alamat dihapus permanen | "Alamat ini sudah dihapus." | node dicoret / di-decommissioning |
| **500 Internal Server Error** | server gagal | "Proses gagal di server." | paket berbalik dengan tanda error |
| **502 Bad Gateway** | gateway tak dapat jawaban | "Gateway tidak mendapat jawaban dari hulu." | hop terakhir "no response" |
| **503 Service Unavailable** | sedang tak tersedia | "Layanan sedang tidak tersedia." | garis menunggu, label maintenance |

Jangan: satu konsep lucu per kode (melanggar aturan satu sistem); angka telemetri karangan ("CPU 97%"); enam palet berbeda.

---

## 13. Tiga arah BERAT bernama (v2) — di samping lima arah §6

Nama baru; palet tetap P1 (terang) / P4 (gelap), token, font, header/footer sama dengan §6. Yang berubah: lapisan interaksi dan teknologi. Berat: angka library [T], total [D] kecuali disebut lain.

### 13.1 **KONSTELASI HOP** — topologi jadi dunia 3D

Hero adalah kanvas Three.js berisi 12 node topologi yang sekarang SVG (12 `data-node`): pointer menggoyang sudut pandang, scroll (GSAP ScrollTrigger, satu seksi di-pin) memutar dan mendekat, tiap hop menyalakan node dan membuka panel fakta CV yang sama dengan SINYAL HIDUP; Lenis opsional.
Light: bidang ivory, garis `--stroke #6B6355`, node `--accent #8E4F22`. Dark: bidang `#0C0B09`, garis `#8C8371`, node `#DCA96E` dengan glow tipis `--glow`.
**Ditolak:** preloader >1 dtk, audio, scroll-jacking (scroll native yang memutar kamera), teks 3D, >2.000 partikel. **Fallback wajib:** SVG statis + daftar fakta saat WebGL gagal / `prefers-reduced-motion` / layar <720 px.
**Ongkos:** ±180–187 KB gzip JS (Three.js 134,8 + GSAP 27,8 + ScrollTrigger 17,6 + Lenis 6,8 — [T] untuk lib) + scene/tekstur [D]. **Risiko (info):** GPU/baterai HP, WebGL gagal, waktu muat di 4G.

### 13.2 **TEROWONGAN PAKET** — cerita scroll sinematik

Lima seksi pinned (Profil → Pengalaman → Proyek → Sertifikasi → Kontak): satu titik paket berjalan hop demi hop; tiap hop layar penuh dengan latar video pendek / foto besar / shader + judul SplitText; scroll native menggerakkan timeline (pin ScrollTrigger), tanpa mengunci wheel.
Light: bingkai editorial, foto terang. Dark: letterbox gelap, video gelap, aksen `#DCA96E`.
**Ditolak:** video >5 MB, autoplay bersuara, scroll-hijack, teks terpecah di paragraf.
**Ongkos:** GSAP+ScrollTrigger+SplitText 49,0 KB gzip [T] + media 1–4 MB [D; pembanding terukur: Slack 404 satu JPEG 922 KB, PlayStation 404 989 KB]. **Risiko (info):** HRD 10–30 dtk butuh nama + CV seketika → header + tombol CV tetap di atas lipatan; seluler 4G harus muat.

### 13.3 **MEJA OPERATOR** — boot, kursor, magnet, suara (berat di micro-interaction)

Preloader maks 1 dtk ("memuat antarmuka… · lewati") lalu meja operator: kabel bisa ditarik ke port (snap magnet), hover port menyorot proyek, klik membuka drawer; kursor berlabel ("tarik"/"buka") hanya di `(pointer:fine)`; suara klik pendek baru setelah klik pertama pengguna.
Light: meja ivory, kabel ember. Dark: arsip gelap, kabel amber.
**Ditolak:** preloader setiap kunjungan tanpa tombol lewati, kursor kustom di sentuh, audio autoplay, drag-only.
**Ongkos:** GSAP 27,8 + Lenis 6,8 + JS sendiri 5–8 [T/D] ≈ 40–43 KB gzip. **Risiko (info):** banyak kontrol = risiko a11y; sediakan jalur tombol biasa ("Buka proyek").

### 13.4 Perbandingan arah berat

| Arah | Light / Dark | Teknologi | Tambahan berat | Risiko utama (info) | Paling cocok kalau… |
|---|---|---|---|---|---|
| KONSTELASI HOP | P1 / P4 | Three.js + GSAP ScrollTrigger (+Lenis) | ~180–187 KB gzip JS + scene | GPU/baterai, WebGL gagal, teks 3D | mau "wow" sejak pandangan pertama, siap dengan fallback SVG |
| TEROWONGAN PAKET | P1 / P4 | GSAP ScrollTrigger + SplitText + video/foto | 49 KB JS + 1–4 MB media | byte & waktu muat; pembaca terburu-buru | mau bercerita bertahap dengan foto/video |
| MEJA OPERATOR | P1 / P4 | GSAP + Lenis + JS sendiri | ~40–43 KB JS | banyak kontrol → a11y; preloader | mau terasa seperti alat, bukan halaman |

---

## 14. Ringkasan 10 baris untuk direktur (v2 — 28 Des 2026, setelah batasan dicabut)

1. Sejak 24 Des semua batasan lama dicabut: dokumen ini sekarang menilai **ongkos & risiko**, bukan melarang. Angka kunci (2026-12-28, [T]): GSAP 3.15.1 core 27,8 + ScrollTrigger 17,6 + SplitText 3,6 = **49,0 KB gzip dan gratis untuk komersial** (standard "no charge" license; plugin dulu berbayar ikut gratis — gsap.com); Lenis 6,8 KB (MIT); Three.js tree-shake 134,8 KB (MIT); Motion 35,8 KB (MIT); lottie_light 45,4 KB (MIT); View Transitions native (caniuse 93,33%).
2. Tiga arah terkuat sekarang: **SINYAL HIDUP** (hemat: topologi SVG jadi kontrol), **KONSTELASI HOP** (versi berat: WebGL + ScrollTrigger dari ide yang sama), **PROMPT GADING** (terminal 4 perintah, isi CV asli).
3. Alasan: ketiganya memakai bahan yang sudah ada, dan SINYAL HIDUP bisa jadi fallback KONSTELASI HOP (SVG + daftar fakta saat WebGL mati) — jadi opsi "berat" tidak mengorbankan keterbacaan.
4. Kalau ingin sinematik: **TEROWONGAN PAKET** (5 seksi pinned + video) — siap dengan media 1–4 MB; ingat pembaca HRD 10–30 dtk, header + tombol CV harus tetap di atas lipatan.
5. Kalau ingin "terasa seperti alat": **MEJA OPERATOR** (preloader ≤1 dtk, kursor berlabel, kabel magnet, audio setelah klik) ≈ 40–43 KB gzip.
6. Angka gerak terukur tetap dipakai: hover 120–180 ms, reveal 600–900 ms, hero ≤1,2 s, marquee 26–40 s, `--ease cubic-bezier(.16,1,.3,1)`; library tidak mengubah angka ini.
7. Halaman error: **12 referensi terukur** — Kualo 404 (mini-game 4 canvas, 94 KB/6 req, ada pause & tombol suara), Josh W. Comeau 404 (flashlight + tombol "Disable flashlight effect", 348 KB/25 req), Dribbble 404 (jalan buntu → jelajah proyek), GitHub 404 (search + tautan status), MikroTik 404 (vendor jaringan, "this is not the place", 325 KB karena 3 font).
8. Pelajaran teknis halaman error: Slack 404 949 KB karena 1 JPEG 922 KB; **3 dari 12 referensi mengembalikan status 200** (Discord, PlayStation, Dribbble — jangan ditiru); 404 kita harus 404 sungguhan.
9. Desain halaman error: satu templat + satu aksen = garis traceroute dengan akhir berbeda (404 hop 4 diam, 403 ditolak firewall, 410 node dihapus, 500 paket balik error, 502 hulu diam, 503 maintenance). Catatan hosting: nginx (VM app) baru punya `error_page 404`; Cloudflare Free tak bisa ganti halaman error edge (Custom Errors berbayar; Error Pages tak berlaku untuk 500/501/503/505) → 502/503 saat tunnel mati tetap halaman Cloudflare 1033.
10. Baseline beranda 69,5 KB gzip; +GSAP+ScrollTrigger → ±115 KB; +Three.js → ±205 KB (masih kecil vs bruno-simon 3.423 KB, Nintendo 404 1.567 KB, GitHub 404 1.529 KB). Saran untuk `rupa`: **KONSTELASI HOP dengan lapisan hemat SINYAL HIDUP**, lalu enam halaman error pakai templat §12.4.
