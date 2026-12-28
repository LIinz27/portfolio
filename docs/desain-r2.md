# Desain Putaran 2 — Tiga Kandidat Baru untuk dasril.my.id

| | |
|---|---|
| Versi | v1 — 2026-12-28 (WITA) |
| Penulis | rupa (kartu `t_9d3ec482`) |
| Input | `docs/riset-r2.md` (nara, `t_63f204bb`) · `docs/riset-interaktif.md` · `docs/desain-interaktif.md` (K1/K2/K3, tidak diulang) · `docs/design.md` · `docs/spec.md` |
| Status | **Menunggu pilihan Sir.** Situs live, `index.html`, `assets/`, VM101, dan semua berkas K1 **tidak disentuh**. |
| Mockup | `docs/mockup/r2-1.html` `r2-2.html` `r2-3.html` + `r2-<n>-error.html` (6 file mandiri) |
| Screenshot | `docs/mockup/shots/r2-<n>-desktop.png` (1280×800), `-mobile.png` (390×844), `-404.png` (1280×800) |
| Alat | Chromium 145.0.7632.6 headless (`--use-angle=swiftshader --enable-unsafe-swiftshader`), puppeteer-core 26 (`tools/probe.mjs`, `tools/check_canvas.mjs`), sloplint (hallmark) |
| Foto | `/home/liinz/vault/Projects/karier/foto/profil-2026-12.jpeg` (1.650.537 B, 1792×2400) → dipotong 440×519 JPEG q78 **19.559 B** (`src/r2-photo.jpg`), dipakai di r2-1 dan r2-2 (data URI di dalam file), tidak di r2-3 |

## 0. Brief, ditulis ulang 8 baris

1. Sir minta bangun ulang situs portofolio dari nol setelah K1 live; kartu ini menghasilkan **3 kandidat desain BARU** + mockup HTML/PNG untuk dipilih Sir.
2. Semua halaman tiap kandidat: Home ID/EN, Proyek ID/EN, CV ID/EN (view-switch di mockup) + satu halaman error 6 kode (403/404/410/500/502/503).
3. Batasan lama (0 request eksternal, tanpa library/CDN, ≤100 KB, tanpa foto) sudah dicabut; kandidat boleh terang/gelap, pakai foto, 3D/WebGL, font eksternal — jadi **tiga kandidat sengaja beda palet, rasa, gerak, dan teknologi**.
4. Ketiganya bukan K1/K2/K3 dan bukan lima arah lama `riset-desain.md`; nama diambil dari enam arah baru `riset-r2.md` §4.
5. Bahan baku: `docs/riset-r2.md` (temuan: "mewah ≠ berat", 108 KB bisa terasa mahal; bahaya ponsel = scroll virtual; `animation-timeline` dipakai 9/29 situs; blend mode sebagai material) + skill baru `scroll-craft`, `gsap-*`, `threejs-scene`.
6. Konten = konten NYATA situs yang berjalan (nama, ringkasan, Prima Karya, 2 pekerjaan, 6 proyek + tautan repo publik, 5 entri sertifikat dengan 6 PDF, pendidikan, bahasa) — tanpa angka karangan.
7. Halaman error memakai sistem desain kandidat yang sama (token, font, header, footer, gerak), satu templat + pemilih kode; aksen khas tiap kandidat, **bukan traceroute K1** lagi.
8. Setiap angka di dokumen ini diukur dari berkas/mockup yang sama (bukan diklaim): ukuran byte, gzip-9, overflow, posisi `h1`/CTA, kontras, sloplint, sisa animasi saat `prefers-reduced-motion`.

## 1. Tiga kandidat — satu baris pembeda

| # | Nama | Satu baris pembeda | Palet | Gerak | Teknologi |
|---|---|---|---|---|---|
| r2-1 | **LEMBAR CETAK** | Situs dicetak di kertas krem dengan dua tinta riso (biru `#1D4ED8` + merah bara `#E03C31`) yang bertumpuk `multiply`; foto profil jadi duotone dua tinta; misregistrasi teks adalah geraknya. | terang kertas + 2 tinta | misregistrasi teks (settle 800 ms saat load, bergeser ikut scroll via CSS `animation-timeline: view()`), hover tinta 180 ms | **0 library JS**; CSS murni + Google Fonts |
| r2-2 | **RUMAH GELAP** | Rumah gelap `#0B0A09` dengan satu lampu safelight `#E4572E`; foto profil adalah material utama — tersingkap sapuan mask 0,9 dtk, duotone redup → warna penuh saat hover. | gelap hangat, safelight merah-jingga | mask reveal `clip-path` 900 ms `expo.out`, parallax foto `yPercent -6` scrub 0,6, reveal seksi 900 ms | **GSAP 3.15.1** core + ScrollTrigger (CDN, 46,4 KB gzip) + Google Fonts |
| r2-3 | **TERANG CAIR** | Latar gading dengan **satu kanvas WebGL penuh** berisi medan cair teal `#1F6F6B` + amber `#D79A3C` (tanpa objek, partikel, atau node); scroll mengubah satu uniform `uP`, pointer menggeser medan 2–4 px. | terang gading + teal/amber | shader mengalir lambat (rAF, `uTime` 0,04/s), `uP` lerp 0,06/frame, transisi view native | **WebGL mentah, 0 library** (~4,0 KB JS shader) + View Transitions API + Google Fonts |

### Perbandingan cepat

| Kriteria | r2-1 LEMBAR CETAK | r2-2 RUMAH GELAP | r2-3 TERANG CAIR |
|---|---|---|---|
| Rasa | halaman cetak riso, grafis, tegas | gelap fotografis, tenang, editorial | terang teknis, cair, ringan |
| Beda dari K1 (gelap + 3D topologi + pin) | terang, kertas, tanpa 3D/pin | gelap tapi **foto**, tanpa 3D/pin/kursor | terang, 1 kanvas medan (bukan node) |
| Font (OFL, Google Fonts) | Manrope 400/500/600/800 · JetBrains Mono 500 | Playfair Display 700/600i · Inter 400/500/600 · JetBrains Mono 500 | Space Grotesk 400/500/600/700 · IBM Plex Mono 500 |
| Media | foto 19,6 KB duotone dua tinta | foto 19,6 KB, mask + duotone | tanpa foto; 1 `<canvas>` |
| Gerak saat load | teks mendaftar dari offset 13 px → 4 px | foto tersingkap + teks naik 18 px | medan sudah hidup; teks `.page` fade 320 ms |
| Gerak saat scroll | misregistrasi judul seksi (CSS scroll-driven) | reveal 20 px + parallax foto | `uP` 0,52 → 0,96 (warna menguat) |
| JS sendiri (byte mentah / gzip) | 2.372 B (±1,1 KB gz) | 4.269 B (±1,9 KB gz) | 6.590 B (±2,8 KB gz) |
| Library eksternal | — | GSAP 73.357 B + ScrollTrigger 44.683 B (28.411 + 18.030 B gz) | — |
| Paling cocok kalau Sir… | mau situs terasa seperti **lembar cetak** dan paling hemat JS | mau foto Sir jadi bintangnya, hangat tapi gelap | mau kesan teknis 2026 dari satu medan cair |

## 2. Kandidat r2-1 — LEMBAR CETAK

**Arah + alasan (1 kalimat):** riset §4 R2 — kertas + dua tinta dengan `mix-blend-mode: multiply` dan misregistrasi teks sebagai gerak — satu-satunya arah yang memakai **bahan cetak** sebagai material, paling ringan dibangun (CSS murni, 0 library), dan paling jauh dari K1 yang gelap-3D.

**Token warna**

| Token | Nilai | Dipakai |
|---|---|---|
| `--paper` / `--paper-2` | `#F4F0E6` / `#EAE4D4` | kertas, baris hover |
| `--ink` / `--ink-2` / `--muted` | `#15130E` / `#39342A` / `#57503F` | headline / body / label |
| `--blue` / `--red` | `#1D4ED8` / `#E03C31` | tinta 1 (pelat biru) / tinta 2 (pelat merah) |
| `--accent` / `--accent-ink` | `#E03C31` / `#FFF8EC` | aksen & teks di atas tinta |
| `--rule` / `--rule-2` | `rgba(21,19,14,.16)` / `rgba(21,19,14,.38)` | garis dekoratif / garis informasi |
| `--dot` | `rgba(21,19,14,.05)` | tekstur titik kertas (latar fixed) |
| `--mx` / `--my` | `4px` / `2px` | offset misregistrasi (dipakai `text-shadow` dua lapis) |

**Token gerak:** `--ease: cubic-bezier(.2,.8,.2,1)` · `--t-ink: 180ms` (hover tinta) · `--t-reg: 800ms` (daftar misregistrasi) · `--t-reg` scroll: `animation-range: entry 0% entry 60%` linear.

**Spesifikasi animasi**

| # | Animasi | Properti | Durasi | Easing | Pemicu | Fallback RM |
|---|---|---|---|---|---|---|
| 1.1 | Judul hero mendaftar (misregistrasi mengecil) | `text-shadow` (dua lapis: red +blue) | 800 ms, delay 80 ms | `cubic-bezier(.2,.8,.2,1)` | load (hanya `html.js`) | animasi mati; `text-shadow` tetap 4 px/2 px (statis, tetap jadi gaya cetak) |
| 1.2 | Judul seksi mendaftar saat masuk layar | `text-shadow` | linear sepanjang `entry 0% → 60%` | linear (scroll-driven) | `animation-timeline: view()` (`@supports` dijaga) | `@media (prefers-reduced-motion: reduce)` → `animation: none`; teks statis |
| 1.3 | Tinta menyerap di tombol primer | `background-color`, `color` | 180 ms | `--ease` | hover/focus | `transition: none` |
| 1.4 | Garis tautan nav / tautan teks | `border-color`, `color` | 180 ms | `--ease` | hover | `transition: none` |
| 1.5 | Foto duotone: titik biru halftone (`.duo::after`, `mix-blend-mode: multiply`) | statis (bukan animasi) | — | — | — | sama |
| 1.6 | Tekan tombol: geser 1 px (`translate`) | `translate` | instan | — | `:active` | — |

**Library:** tidak ada JS eksternal. Font eksternal lewat Google Fonts CSS: **Manrope** 400/500/600/800 + **JetBrains Mono** 500 (OFL). Tidak ada CDN JS, tidak ada gambar eksternal.

**Fallback reduced-motion & mobile**
- `@media (prefers-reduced-motion: reduce)`: semua animasi & transisi `none`, `scroll-behavior: auto`, judul tetap punya `text-shadow` statis → tidak ada yang hilang.
- Tanpa JS: semua konten ada di HTML statis (lihat §7), `html.js` tidak ditambahkan, hanya logo `html.js` yang memicu animasi load — konten terbaca 100% (4.654 karakter innerText di Beranda ID).
- Mobile ≤820 px: hero jadi 1 kolom, foto 300 px; ≤900 px: skills 2 kolom, certs 1 kolom; ≤520 px skills 1 kolom, baris proyek 2 kolom. Tidak ada scroll virtual, tidak ada pin, tidak ada canvas.

**Ongkos byte (terukur)**

| Berkas | Byte | gzip-9 | CSS | JS sendiri | Foto | Font (latin, Google) |
|---|---|---|---|---|---|---|
| `r2-1.html` | 127.444 | 57.165 | 17.295 | 2.372 | 19.559 (base64 26 KB di dalam file) | 119.960 B + CSS 10.959 B |
| `r2-1-error.html` | 28.843 | 7.511 | 17.321 | 5.527 | — | sama |

**Apa yang ditolak dari riset (r2-1):** gelap (jadi palet r2-2), 3D/WebGL, grain/`feTurbulence` (riset §3.9: belum ada bukti dipakai 20 situs — tidak saya jadikan bahan), kursor kustom (`cursor:none` global berbahaya), marquee, preloader, pin/scroll-jack, `backdrop-filter` (jank ponsel), library animasi (tidak perlu — CSS cukup). Juga ditolak: memakai `mix-blend-mode` di banyak elemen (hanya 3 tempat: foto, titik biru, tidak di teks).

## 3. Kandidat r2-2 — RUMAH GELAP

**Arah + alasan (1 kalimat):** riset §4 R1 — gelap `#0B0A09` dengan satu lampu safelight `#E4572E` dan **foto profil sebagai material utama** (sapuan mask + duotone redup→warna) — memakai kebebasan "boleh foto" yang tidak dipakai K1/K2/K3, tetap gelap tapi hangat dan statis (tanpa 3D, pin, atau kursor kustom).

**Token warna**

| Token | Nilai | Dipakai |
|---|---|---|
| `--bg` / `--bg-2` / `--surface` | `#0B0A09` / `#12100E` / `#171412` | latar, kartu proyek, bar mockup |
| `--fg` / `--fg-2` / `--muted` | `#F3EBDD` / `#CEC2AF` / `#9C9080` | headline / body / label |
| `--rule` / `--rule-2` / `--stroke` | `rgba(243,235,221,.13)` / `rgba(243,235,221,.28)` / `#8B7F6E` | garis dekoratif / informasi |
| `--safelight` / `--safelight-2` / `--ink-on` | `#E4572E` / `#F5895F` / `#180A05` | lampu safelight, tautan aktif, teks di atas safelight |
| `--glow-soft` / `--scrim-top` / `--scrim-bot` | `rgba(228,87,46,.30)` / `rgba(228,87,46,.20)` / `rgba(11,10,9,.35)` | pendar kode error / scrim foto |
| `--bar-bg` | `#12100E` | bar mockup (solid, bukan glass) |

**Token gerak:** `--ease: cubic-bezier(.22,.61,.36,1)` (GSAP `expo.out` untuk reveal) · `--t-hover: 220ms` · `--t-mask: 900ms` · GSAP: mask 0,9 dtk, teks hero 0,85 dtk stagger 80 ms delay 100 ms, reveal 0,9 dtk, parallax `scrub: .6`.

**Spesifikasi animasi**

| # | Animasi | Properti | Durasi | Easing | Pemicu | Fallback RM |
|---|---|---|---|---|---|---|
| 2.1 | Foto tersingkap dari kiri | `clip-path: inset(0 0 0 100%) → inset(0 0 0 0%)` | 900 ms | `expo.out` (GSAP) | load Beranda | GSAP tidak jalan (guard `matchMedia`), foto tampil utuh |
| 2.2 | Teks hero masuk | `transform: translateY(18px → 0)`, `opacity 0 → 1` | 850 ms, stagger 80 ms, delay 100 ms | `expo.out` | load | teks langsung tampil |
| 2.3 | Reveal seksi (`.rv`) | `translateY(20px → 0)`, `opacity 0 → 1` | 900 ms | `expo.out` | ScrollTrigger `start: top 88%`, `once: true` | elemen tidak pernah disembunyikan CSS → tampil |
| 2.4 | Parallax foto hero | `yPercent 0 → -6` | scrub 0,6 dtk (terikat scroll) | `ease: none` | ScrollTrigger hero `top top → bottom top` | tidak dibuat |
| 2.5 | Foto: duotone redup → warna penuh | `filter` (grayscale .55 sepia .28 → 0) | 700 ms | `--ease` | hover/focus di dalam `.hero-photo` | `filter` statis redup |
| 2.6 | Kartu proyek terangkat | `border-color`, `translate: 0 -3px` | 220 ms | `--ease` | hover | `translate` mati |
| 2.7 | Kode error tersingkap saat ganti kode | `clip-path: inset(0 0 0 100%) → 0`, `x -16 → 0` | 650 ms | `expo.out` | klik pemilih kode (hanya error) | nilai langsung diganti |

**Library:** GSAP 3.15.1 core (`gsap.min.js`, 73.357 B → 28.411 B gzip) + ScrollTrigger (`ScrollTrigger.min.js`, 44.683 B → 18.030 B gzip), lisensi "Standard no-charge" GSAP (gratis komersial), dari `cdn.jsdelivr.net/npm/gsap@3.15.1/dist/`. Font: **Playfair Display** 700 + 600 italic, **Inter** 400/500/600, **JetBrains Mono** 500 (OFL, Google Fonts).

**Fallback reduced-motion & mobile**
- `prefers-reduced-motion: reduce`: skrip GSAP berhenti di guard pertama (`matchMedia`) — tidak ada tween, tidak ada ScrollTrigger; CSS `animation/transition: none`. Konten tidak pernah disembunyikan CSS (state awal `opacity: 0` hanya di-set oleh GSAP), jadi aman kalau GSAP gagal muat dari CDN.
- Tanpa JS: semua konten HTML statis (4.716 karakter innerText).
- Mobile ≤840 px: hero 1 kolom (foto 330 px di bawah CTA); ≤920 px semua grid 1–2 kolom; tidak ada pin, tidak ada scroll virtual; parallax tetap ada tapi kecil (6%).
- Ganti view/bahasa: GSAP `ScrollTrigger.getAll().kill()` lalu bangun ulang trigger untuk `.page` yang tampil (event `mock:view`); elemen yang sudah di layar langsung `opacity 1`.

**Ongkos byte (terukur)**

| Berkas | Byte | gzip-9 | CSS | JS sendiri | Library | Foto | Font (latin, Google) |
|---|---|---|---|---|---|---|---|
| `r2-2.html` | 130.460 | 58.157 | 18.389 | 4.269 | 46,4 KB gzip | 19.559 (base64 di dalam file) | 213.336 B + CSS 13.225 B |
| `r2-2-error.html` | 29.081 | 7.635 | 18.389 | 4.508 | 46,4 KB gzip | — | sama |

**Catatan jujur:** font eksternal (Playfair + Inter + JetBrains Mono latin) adalah bagian terberat dari halaman ini — lebih berat dari fotonya. Untuk implementasi final, subset WOFF2 yang sudah ada di `assets/fonts/` (56 KB untuk 3 family) jauh lebih hemat; di mockup saya pakai Google Fonts supaya file mandiri.

**Apa yang ditolak dari riset (r2-2):** WebGL/3D (jadi r2-3), kursor kustom, marquee, preloader, pin scroll, `Lenis`/smooth-scroll (gulir native), efek grain SVG `feTurbulence` layar penuh (berat di GPU ponsel; riset menandai grain sebagai pola yang belum terbukti), foto stok. Juga ditolak: memakai foto di lebih dari satu tempat (hanya hero + tidak di kartu proyek — foto yang sama diulang 6× justru murah, tapi terlihat mengulang).

## 4. Kandidat r2-3 — TERANG CAIR

**Arah + alasan (1 kalimat):** riset §4 R4 — latar gading dengan **satu kanvas penuh berisi medan shader cair** (teal + amber) yang digerakkan scroll lewat satu uniform dan pointer 2–4 px — menjawab "3D/WebGL bukan sekadar node": teknis tapi satu medan, bukan dunia, dan tanpa library.

**Token warna**

| Token | Nilai | Dipakai |
|---|---|---|
| `--bg` / `--surface` | `#F6F4EE` / `#FBFAF6` | gading (sama dengan warna dasar shader) |
| `--fg` / `--fg-2` / `--muted` | `#14130E` / `#3B382F` / `#5B564A` | headline / body / label |
| `--rule` / `--rule-2` / `--stroke` | `rgba(20,19,14,.15)` / `rgba(20,19,14,.32)` / `#6A6557` | garis dekoratif / informasi |
| `--teal` / `--teal-ink` / `--amber` | `#1F6F6B` / `#0E3B38` / `#D79A3C` | tinta 1 medan + aksen / teal gelap hover / tinta 2 medan |
| `--accent-ink` | `#F7F5EF` | teks di atas teal |
| `--teal-glow` / `--amber-glow` | `rgba(31,111,107,.24)` / `rgba(215,154,60,.22)` | gradien CSS fallback (mobile / reduced-motion / tanpa WebGL) |
| `--bar-bg` / `--hover-tint` / `--row-hover` | `#F6F4EE` / `rgba(20,19,14,.07)` / `rgba(246,244,238,.55)` | bar mockup solid, hover tombol, hover baris proyek |

**Token gerak:** `--ease: cubic-bezier(.25,.8,.25,1)` · `--t-hover: 160ms` · `--t-view: 320ms` (View Transitions) · shader: `uTime` 0,04/s (loop lambat, ~25 dtk per siklus noise), `uP` lerp 0,06/frame, pointer lerp 0,05/frame, `uP` rentang 0,52 → 0,96 (kekuatan warna ikut scroll).

**Spesifikasi animasi**

| # | Animasi | Properti | Durasi | Easing | Pemicu | Fallback RM |
|---|---|---|---|---|---|---|
| 3.1 | Medan cair mengalir | `fbm` domain-warp di fragmen shader (`uTime`) | rAF kontinu | — | load (hanya ≥768 px + WebGL + no reduced-motion) | `matchMedia` + `<768 px` → shader tidak diinisialisasi, `html.no-gl`, gradien CSS statis |
| 3.2 | Warna menguat ikut scroll | uniform `uP` (0,52 → 0,96) | lerp 0,06/frame | — | `scroll` (passive), `uP = scrollY / (docH − innerH)` | tidak dibuat (gradien statis) |
| 3.3 | Medan bergeser oleh pointer | uniform `uPtr` (±0,10 unit medan ≈ 2–4 px) | lerp 0,05/frame | — | `pointermove` (`pointer: fine`; sentuh diabaikan) | tidak dibuat |
| 3.4 | Ganti view / bahasa: crossfade native | View Transitions API (`::view-transition-old/new(root)`) | 320 ms | `cubic-bezier(.25,.8,.25,1)` | klik nav / mockbar / `ID·EN` | `document.startViewTransition` absen atau reduce → ganti instan |
| 3.5 | Halaman muncul (fallback tanpa VT) | `.page` `opacity 0→1`, `translateY 8px→0` | 320 ms | `--ease` | saat `display` berubah (`@keyframes pagein`) | `animation: none` |
| 3.6 | Hover tautan / baris proyek | `border-color`, `color`, `background-color` | 160 ms | `--ease` | hover | `transition: none` |
| 3.7 | Error: medan membeku di satu titik per kode | `uP` di-set `(urutan+1)/7` | instan | — | klik pemilih kode / `?code=` | tanpa shader: gradien statis; teks tetap diganti JS |

**Library:** **tidak ada** — WebGL mentah: 1 program, 1 buffer segitiga penuh, vertex + fragment shader ditulis inline (~4.045 B JS shader dari 6.590 B JS total). API native: View Transitions API (0 KB). Font: **Space Grotesk** 400/500/600/700 + **IBM Plex Mono** 500 (OFL, Google Fonts). Tidak memakai `threejs-scene`/Three.js karena satu medan cukup dengan WebGL mentah (riset §3.11: 5–12 KB shader mentah vs 134,8 KB gzip Three tree-shake) — resep *quality tiers* `threejs-scene` tetap dipakai: DPR ≤1,5, mati di <768 px, mati saat reduced-motion, fallback gradien CSS.

**Fallback reduced-motion & mobile**
- `prefers-reduced-motion: reduce`: shader tidak diinisialisasi (`no-gl`), `#fl` disembunyikan, body menampilkan gradien CSS statis; semua animasi/transisi `none`; View Transition dilewati.
- Lebar <768 px atau WebGL gagal: sama — `#fl` `display:none`, gradien CSS (teal 24% kanan-atas, amber 22% kiri-bawah) menggantikan medan. Kelas `no-gl` ditambahkan dari JS.
- Tanpa JS: semua konten statis (4.624 karakter innerText); latar = gradien CSS.
- Bukti: 1280×800 normal → `no-gl=false`, canvas 1280×800, `window.__cair` objek; 390×844 normal → `no-gl=true`, canvas `display:none`, 300×150 (tidak di-resize, tidak ada rAF); 1280×800 reduce → `no-gl=true`, `display:none`.

**Ongkos byte (terukur)**

| Berkas | Byte | gzip-9 | CSS | JS sendiri (termasuk shader) | Foto | Font (latin, Google) |
|---|---|---|---|---|---|---|
| `r2-3.html` | 77.828 | 15.027 | 16.600 | 6.590 (shader 4.045) | — | 104.056 B + CSS 7.420 B |
| `r2-3-error.html` | 31.289 | 8.812 | 16.600 | 8.627 (shader + error) | — | sama |

**Apa yang ditolak dari riset (r2-3):** 3D mesh / objek / partikel / node (bukan dunia 3D), teks di dalam kanvas (teks tetap DOM → terbaca AT), shader di ponsel (mati <768 px), kursor kustom, kode di kanvas, Three.js (tidak perlu untuk 1 medan), shader saat reduced-motion, `mix-blend-mode` (jadi bahan r2-1).

> **Tindak lanjut — r2-3+ (kartu `t_19551498`):** Sir memilih kandidat ini dan minta interaksi sebanyak mungkin. Versi r2-3+ (20 interaksi: ripple klik, hero per huruf, magnet, filter + dialog proyek, pratinjau PDF, keahlian→proyek, rail pengalaman, command palette, kursor cincin, konsol, traceroute error yang bisa diputar ulang) ada di **`docs/desain-r2-plus.md`** + `docs/mockup/r2-3-plus.html` + `docs/mockup/r2-3-plus-error.html`. Bagian ini tidak diubah.

## 5. Halaman error — 6 kode, satu templat per kandidat

`r2-<n>-error.html` memakai CSS/font/header/footer kandidat yang sama (`<style>` = CSS kandidat + aturan switch). Teks error (judul, paragraf, `en`) diambil dari halaman error situs yang berjalan (`err.json` = E dari mockup K1). Default 404; `?code=403|404|410|500|502|503`; `?lang=en`. `robots noindex`. Nav header di halaman error menunjuk path situs sungguhan (`/`, `/#keahlian`, `/cv/`, `/proyek/`), bukan mock view.

| Kode | Arti | Judul ID / EN | Label akhir ID / EN |
|---|---|---|---|
| 404 | Not Found | "Tidak ada rute ke alamat ini." / "There is no route to this address." | berhenti di hop 4 / stops at hop 4 |
| 403 | Forbidden | "Firewall menolak permintaan ini." / "The firewall refused this request." | ditahan di gerbang / held at the gate |
| 410 | Gone | "Alamat ini sudah dihapus." / "This address has been removed." | node dimatikan / node decommissioned |
| 500 | Internal Server Error | "Proses gagal di server." / "The process failed on the server." | paket berbalik / packet returned |
| 502 | Bad Gateway | "Gateway tidak mendapat jawaban dari hulu." / "The gateway got no answer from upstream." | hulu diam / upstream silent |
| 503 | Service Unavailable | "Layanan sedang tidak tersedia." / "The service is unavailable right now." | menunggu maintenance / waiting for maintenance |

**Aksen khas per kandidat (1 aksen, bukan traceroute K1):**
- **r2-1:** kode raksasa dicetak dua pelat (biru + merah) — saat kode diganti, misregistrasi melompat ke 12 px lalu mendaftar lagi 280 ms (`transition: text-shadow`); pemilih kode = **strip 6 swatch tinta** (`.bar`) bergaya color-bar cetak.
- **r2-2:** kode raksasa Playfair dengan pendar safelight (`.err-code::before` radial gradien); pemilih kode = **lembar kontak 6 bingkai film** (`.strip`, tiap bingkai ada dua garis sprocket; bingkai aktif menyala safelight); ganti kode = sapuan mask `clip-path` 650 ms.
- **r2-3:** medan shader yang sama tetap di belakang halaman error; tiap kode membekukan medan di satu posisi/warna (`uP = (urutan+1)/7`), ganti kode memakai View Transitions 320 ms; pemilih = pil teks (`.picker`).

## 6. Cakupan halaman & view (ketiga kandidat)

Satu kandidat = satu file HTML mandiri berisi **6 blok halaman** (view × bahasa), ditampilkan lewat `html[data-view][data-lang]` (CSS murni setelah JS mengganti 2 atribut); tanpa JS tetap menampilkan Beranda ID.

| Halaman di situs | View di mockup | URL mockup | Isi |
|---|---|---|---|
| `/` | Beranda ID | `r2-<n>.html` | hero, 4 angka, ringkasan + 6 fakta, 4 grup keahlian, 2 pengalaman, 6 proyek ringkas, sertifikasi + 6 PDF, pendidikan, bahasa, kontak |
| `/en/` | Beranda EN | `?view=home&lang=en` | terjemahan dari `en/index.html` |
| `/proyek/` | Proyek ID | `?view=proyek` | 6 proyek dengan paragraf panjang (dari `proyek/index.html`) |
| `/en/projects/` | Proyek EN | `?view=proyek&lang=en` | terjemahan |
| `/cv/` | CV ID | `?view=cv` | ringkasan, keahlian, pengalaman, 4 proyek CV (judul + angka dari `cv/index.html`), sertifikasi, pendidikan, bahasa, unduh PDF |
| `/en/cv/` | CV EN | `?view=cv&lang=en` | terjemahan |

Chrome mockup: bar `mockup r2-<n> / NAMA` (fixed bawah, 3 tombol Beranda/Proyek/CV) — alat review, tidak ikut ke situs final. Toggle `ID/EN` ada di header. Di halaman error tidak ada bar mockup, hanya pemilih kode.

## 7. Bukti angka (terukur 2026-12-28, berkas di repo ini)

Alat: `tools/probe.mjs` (puppeteer-core 26, Chromium 145, `--use-angle=swiftshader --enable-unsafe-swiftshader`), `tools/check_canvas.mjs`, sloplint (teks tier). Angka mentah: `tools/probe-out.json` (workspace kartu).

### 7.1 Berkas & PNG

| Berkas | Byte | gzip-9 | PNG |
|---|---|---|---|
| `r2-1.html` | 127.444 | 57.165 | `r2-1-desktop.png` 253.027 B · `r2-1-mobile.png` 118.105 B · `r2-1-404.png` 99.075 B |
| `r2-2.html` | 130.460 | 58.157 | `r2-2-desktop.png` 728.138 B · `r2-2-mobile.png` 358.884 B · `r2-2-404.png` 445.848 B |
| `r2-3.html` | 77.828 | 15.027 | `r2-3-desktop.png` 291.796 B · `r2-3-mobile.png` 121.868 B · `r2-3-404.png` 319.653 B |
| `r2-1-error.html` | 28.843 | 7.511 | — |
| `r2-2-error.html` | 29.081 | 7.635 | — |
| `r2-3-error.html` | 31.289 | 8.812 | — |

Semua PNG 1280×800 (desktop, 404) atau 390×844 (mobile), DPR 1, diambil dari Chromium yang menjalankan halaman sungguhan (CDN font/GSAP dimuat, `networkidle0` + tunggu 2,2 dtk).

### 7.2 Gerbang geometri (DOM rect, Chromium)

| Gerbang | r2-1 | r2-2 | r2-3 |
|---|---|---|---|
| Overflow horizontal, 36 kombinasi (6 view×bahasa × 1280/390) | **0 px di 36/36** | **0 px di 36/36** | **0 px di 36/36** |
| `h1` di lipatan 1280×800 (y–bottom) | 132,7–296,9 | 270,8–456,5 | 163,3–357,6 |
| CTA utama di lipatan 1280×800 (y–bottom) | 392,7–438,7 | 564,4–610,4 | 469,2–515,2 |
| `h1` di lipatan 390×844 | 134,5–203,6 | 146,7–237,6 | 166,4–245,9 |
| CTA utama di lipatan 390×844 | 292,9–338,9 | 331,3–377,3 | 343,1–389,1 |
| Foto dimuat (`naturalWidth`) | 440 px (tayang 437 / 300) | 440 px (tayang 510 / 330) | — |
| `scrollHeight` Beranda ID 1280 / 390 | 4.712 / 7.258 | 4.887 / 8.091 | 4.741 / 7.106 |
| Tinggi halaman error 1280 | 800 (pas 1 layar, 0 overflow) | 800 | 800 |
| WebGL (1280 normal) | — | — | `canvas` 1280×800, `gl: true`, `__cair` aktif |
| WebGL (390 / reduced-motion) | — | — | `no-gl=true`, canvas `display:none`, tidak ada rAF |
| `prefers-reduced-motion: reduce` (emulasi media) | 0 animasi, 0 elemen `transition-duration > 0` | 0 animasi, 0 transisi | 0 animasi, 0 transisi |
| JS mati (Beranda ID) | innerText 4.654 char, `.page` tampil | 4.716 char | 4.624 char |
| Interaksi (klik Proyek → klik EN) | view `proyek`/`proyek-en` | view `proyek`/`proyek-en` | view `proyek`/`proyek-en` |
| Warna latar body | `#F4F0E6` (kertas) | `#0B0A09` | `#F6F4EE` (+ kanvas shader) |

Catatan ukur: di r2-3, `document.getAnimations()` = 1 (animasi `.page` masuk, 320 ms); setelah selesai 0. Di r2-1, `getAnimations()` = 9 karena `animation-timeline: view()` terdaftar (bukan loop; 0 saat reduced-motion). Di r2-2, GSAP menulis inline style lalu `clearProps` → 0 animasi saat diam.

### 7.3 Kontras (dihitung dari token, WCAG 2.x)

| Kandidat | Pasangan | Rasio |
|---|---|---|
| r2-1 | `--ink`/`--paper` 16,31 · `--ink-2`/`--paper` 10,86 · `--muted`/`--paper` 7,03 · `--accent-ink`/`--blue` 6,35 · `--blue`/`--paper` 5,89 | semua teks ≥ 4,5 |
| r2-1 (grafis) | `--red`/`--paper` 3,80 (garis/aksen, ≥3) | lulus non-teks |
| r2-2 | `--fg`/`--bg` 16,71 · `--fg-2`/`--bg` 11,27 · `--muted`/`--bg` 6,33 · `--ink-on`/`--safelight` 5,26 · `--safelight-2`/`--bg` 8,13 · `--fg-2`/`--surface` 10,44 | semua ≥ 4,5 |
| r2-3 | `--fg`/`--bg` 16,91 · `--fg-2`/`--bg` 10,65 · `--muted`/`--bg` 6,64 · `--accent-ink`/`--teal` 5,43 · `--teal`/`--bg` 5,39 | semua ≥ 4,5 |
| r2-3 (di atas shader) | sampel 3.680 piksel latar shader di area kanan hero PNG desktop: Lmin 0,632 → `--fg` **12,07:1**, `--fg-2` **7,60:1** | teks di medan aman |
| r2-3 (grafis) | `--amber`/`--bg` 2,23 — hanya garis bawah/garis dekoratif, bukan teks | catat: jangan pakai amber untuk teks kecil |

### 7.4 sloplint (teks tier, `--scope page`, per file)

| File | FAIL | REFLEX | WARN | WARN yang tersisa (informasi) |
|---|---|---|---|---|
| `r2-1.html` | 0 | 0 | 6 | 58 (6 halaman dalam 1 file), F3 (`text-wrap` pada rule kelas), F6 (3 selektor), F15 (gap kolom beda per seksi, sengaja) |
| `r2-1-error.html` | 0 | 0 | 7 | + F4 (tombol primer + swatch aktif = 2 isian), 58 (paragraf hero 16 kata) |
| `r2-2.html` | 0 | 0 | 6 | sama polanya (58, F3, F6 ×3, F15) |
| `r2-2-error.html` | 0 | 0 | 7 | + F4, 58 |
| `r2-3.html` | 0 | 0 | 6 | sama polanya |
| `r2-3-error.html` | 0 | 0 | 7 | + F4, 58 |

Tier render sloplint (`--render`) tidak dijalankan — gerbang visual di kartu ini dipegang screenshot PNG + ukur rect + vision (7.5). Semua FAIL dan REFLEX sudah ditutup: token warna (0 literal hex/rgba di luar `:root`), `:active`/`:disabled` ada, `backdrop-filter` dihapus, skala spacing 4 px, font display bukan jenis terlarang (Inter di r2-3 → Space Grotesk).

### 7.5 Verifikasi visual (vision)

Dibaca dengan `vision_analyze` (preview 0,55–0,7×): 9 PNG final — r2-1 desktop/mobile/404, r2-2 desktop/mobile/404, r2-3 desktop/mobile/404. Hasil: tidak ada teks terpotong/keluar tepi pada isi halaman; `h1` + kalimat + CTA ada di lipatan di semua desktop & mobile. Catatan yang dilaporkan vision dan saya terima sebagai **alat review, bukan cacat desain**: (a) bar mockup fixed bawah menimpa bagian stats/heading di tepi bawah lipatan 1280×800 (chrome review, tidak ikut situs final); (b) teks mono kecil (caption/footer/bar) terlihat kecil saat preview diperkecil, tetapi pada 1:1 ukurannya 11–13 px dan kontrasnya ≥ 6,3:1 (7.3); (c) "MTCNA" kadang terbaca "NTCNA/H" oleh OCR vision — teks HTML-nya `MTCNA 2602NA6309` (dicek di DOM).

## 8. Yang ditolak lintas kandidat & risiko jujur

- **Ditolak (semua kandidat):** scroll virtual / scroll-jacking (10 dari 29 situs di riset melakukannya — merusak PageDown, find-in-page, anchor); preloader; kursor kustom `cursor:none`; marquee; animasi infinite; video autoplay; `transition: all`; animasi `width/height/top/left`; angka/klaim karangan; foto stok; gradient ungu-biru; emoji sebagai ikon; mode gelap/terang ganda (satu kandidat = satu palet).
- **Risiko r2-1:** `mix-blend-mode` pada foto membebani kompositing di perangkat lemah — hanya 2 lapis (foto + titik), bukan di seluruh halaman; `text-shadow` berlapis pada teks besar bisa tampak berat di font hinting Windows.
- **Risiko r2-2:** GSAP + ScrollTrigger dari CDN = dependensi eksternal kedua setelah font; saat CDN mati, situs tetap terbaca penuh (tidak ada konten yang disembunyikan CSS). Parallax scrub 0,6 memegang rAF saat scroll — ringan (1 tween).
- **Risiko r2-3:** WebGL di GPU lemah (swiftshader di headless memperlambat View Transitions sampai >1 dtk; di Chromium ber-GPU normal 320 ms); medan tetap berjalan saat tab terlihat — rAF 1 draw call sederhana, DPR ≤1,5; teks di atas medan selalu di luar kanvas.
- **Batas yang saya cantumkan apa adanya:** font eksternal Google Fonts (latin subset) lebih berat dari file HTML-nya sendiri (r2-2 213 KB untuk 6 file latin). Ini ongkos mockup mandiri; implementasi final sebaiknya memakai WOFF2 lokal yang sudah ada (56 KB untuk 3 family, `assets/fonts/`).
- **Situs live tidak disentuh:** tidak ada perubahan di `index.html`, `assets/`, `/cv`, `/proyek`, halaman error lama, `tools/gen.py`, atau VM101. K1 (dokumen `design.md`, mockup `interaktif-*`, live) tetap utuh.

## 9. Cara membuka ulang

```bash
# dari root repo (docs/mockup/)
# butuh internet untuk Google Fonts (r2-1, r2-2, r2-3) dan jsDelivr (r2-2 saja)
# view & bahasa lewat query: ?view=home|proyek|cv &lang=id|en
# error: ?code=403|404|410|500|502|503 &lang=id|en
python3 -m http.server 8099 -d docs/mockup   # lalu http://localhost:8099/r2-1.html
# atau buka langsung file://
```

Generator (di workspace kartu, tidak di-commit): `src/common.py` (data + chrome + switch CSS/JS), `src/c1.py`–`c3.py` (CSS + markup per kandidat), `src/build.py`, `src/r2-photo.jpg`; alat ukur: `tools/probe.mjs`, `tools/check_canvas.mjs`; angka mentah `tools/probe-out.json`, `tools/probe.log`.

## 10. Kalau Sir memilih…

| Pilihan | Langkah implementasi (kartu berikutnya) |
|---|---|
| **r2-1 LEMBAR CETAK** | Port token ke `assets/css/`; font WOFF2 lokal (Manrope + JetBrains Mono); pra-render 6 halaman statis (tanpa JS view); foto 440×519 duotone CSS; 6 halaman error statis dengan strip swatch; CSS scroll-driven dibungkus `@supports` + fallback statis. 0 JS library. |
| **r2-2 RUMAH GELAP** | Vendor GSAP core + ScrollTrigger ke `assets/vendor/` (esbuild, 46 KB gzip); font lokal (Playfair Display + Inter + JetBrains Mono); pra-render 6 halaman; foto `assets/img/profil-440.jpg` (+ srcset 2×); 6 halaman error statis (strip bingkai = tombol yang bisa diklik keyboard). |
| **r2-3 TERANG CAIR** | Shader WebGL inline (~4 KB) + fallback gradien; pra-render 6 halaman; View Transitions API + fallback CSS `.page`; error: `uP` per kode; tanpa library. |

Serah terima token: blok `:root` tiap kandidat ada di baris awal `<style>` masing-masing file (`--paper/--ink/--blue/--red/--accent/--rule/--ease…` untuk r2-1; `--bg/--surface/--fg/--safelight/--rule/--ease` untuk r2-2; `--bg/--fg/--teal/--amber/--accent/--ease` untuk r2-3), sama dengan penamaan `docs/design.md` §2.1 untuk token inti.
