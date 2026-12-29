# Riset Putaran 2 — 20 Situs Baru, Katalog Pola 2026, Enam Arah Baru

| | |
|---|---|
| Versi | v1 — 2026-12-28 (WITA) |
| Penulis | nara (kartu `t_63f204bb`) |
| Pembaca | `rupa` (kartu `t_9d3ec482` — 3 kandidat + mockup) dan direktur |
| Repo | `LIinz27/portfolio`, file ini `docs/riset-r2.md` |
| Masukan | `docs/riset-interaktif.md` (v2, 20 situs + 12 halaman error), `docs/desain-interaktif.md` (K1/K2/K3), `docs/riset-desain.md` (5 arah lama), `docs/design.md`, `docs/spec.md` |
| Data mentah | `probe_final.json`, `probe_raw.json`, `m_desktop.jsonl`, `m_mobile.jsonl`, `m2_desktop.jsonl`, `grep_noise.json`, `pointer_test.out` — di workspace kartu `t_63f204bb`, **tidak di-commit** |
| Tanggal akses semua situs | **2026-12-28** |
| Lingkup | RISET saja — tidak ada kode situs diubah, tidak ada mockup dibuat |

**Cara baca.** Semua angka **[T]** = diukur langsung 2026-12-28 dari VM otak. **[K]** = klaim pihak lain. **[D]** = dugaan/penilaian saya.
Situs di dokumen ini **belum pernah** muncul di `riset-interaktif.md` atau `riset-desain.md` (saya cek daftar URL kedua dokumen sebelum memilih; yang sudah ada — rauno, paco, emilkowal, brittanychiang, joshwcomeau, aitormurillo, maggieappleton, hardwareoperations, extrafazant, flayks, 108.supply, petrillo, ntch, mariavasilyeva, ryodgie, linear, stripe, fly.io, vercel, tailscale, frankbach, julierichoz, kevinhipke, glebich, chrishalaska, yihui, noteworthy, elwyn, mathiasadolfsson — tidak dipakai lagi).

---

## 0. Inti temuan (sebelum detail)

1. **Mewah ≠ berat.** Tiga situs baru yang paling "mahal" rasa-nya justru yang paling ringan: `darkroom.engineering` **108 KB** (13 req, 0 origin luar), `olivierlarose.com` **66 KB** (11 req), `jhey.dev` **91 KB**. Sebaliknya `lusion.co` 10.865 KB, `minhpham.design` 13.386 KB, `locomotive.ca` 10.297 KB. Median 20 situs: **2.992 KB**; rata-rata 4.084 KB [T].
2. **Yang membuat mahal** (dari 20 situs ini): font display milik sendiri/berlisensi (18/20), ukuran h1 70–192 px, grid 12 kolom + hitungan container grid 20–83, blend mode (`mix-blend-mode`) sebagai material, dan gerak yang dikendalikan scroll (`animation-timeline` dipakai 7 situs) — bukan jumlah library.
3. **Bahaya terbesar di ponsel bukan byte, tapi scroll virtual**: **10 dari 29** situs yang saya ukur punya tinggi dokumen = tinggi viewport di desktop (`scrollHeight` 800 = 800). Artinya scroll dijalankan JS. Dan **6 situs naik >50% berat di 390 px** — `monogrid.com` **3.236 → 11.742 KB** (197 req) [T].
4. **Aksesibilitas turun karena tiga hal**: tidak ada aturan `prefers-reduced-motion` (8 dari 20), judul besar bukan `<h1>` (3 dari 20 `<h1>` kosong; 1 situs `<h1>` = "Home" 28 px), dan teks yang tidak ada di DOM — `innerText` saat 4,5 dtk hanya `utsubo.com` 27 karakter, `mengto.com` 116, `bang-olufsen.com` 3.097 (isinya di kanvas/gambar) [T].
5. Enam arah baru ada di §4; tiga terkuat di §7: **LEMBAR CETAK** (cetak riso terang, blend mode), **RUMAH GELAP** (foto jadi material utama), **INDEKS TERBUKA** (katalog, tanpa teater scroll).

---

## 1. Metode, dan apa yang tidak bisa dipastikan

**Tiga lapis pengukuran, semuanya 2026-12-28 dari VM otak.**

1. **Statis** — HTML + semua CSS/JS *same-origin* diunduh (`requests` 2.34, UA Chrome), lalu dihitung: ukuran, `@font-face`, nama `font-family`, `@keyframes` + namanya, sebaran `cubic-bezier()`, jumlah sebutan `prefers-reduced-motion` / `view-transition` / `animation-timeline` / `cursor: none` / `:has(` / `@starting-style`, dan penyebutan API di JS (`pointermove`, `IntersectionObserver`, `requestAnimationFrame`, `wheel`, …). [T untuk situs yang CSS-nya terbaca]
2. **Browser** — Chromium **145.0.7632.6** headless (`--use-angle=swiftshader --enable-unsafe-swiftshader`), lewat CDP langsung (Node 26 + WebSocket), **cache dimatikan**, tunggu 4,5 dtk setelah `load`. Dua viewport: **desktop 1280×800** dan **ponsel 390×844** (DPR 2, UA ponsel, emulasi sentuh). Yang dicatat: byte = jumlah `Network.loadingFinished.encodedDataLength`; jumlah respons; origin luar; `document.getAnimations()`; jumlah elemen ber-`transition` (4000 elemen pertama); aturan CSS yang terbaca (`@media (prefers-reduced-motion)`, `view-transition`, `animation-timeline`); hitungan `mix-blend-mode` / `filter` / `backdrop-filter` / container grid / `<canvas>` / `<video>` / `autoplay` / `<audio>` / `scroll-snap`; tinggi dokumen; panjang `innerText`; `getComputedStyle(body).backgroundColor`; font + ukuran `h1`. [T]
3. **Uji pointer** — `Input.dispatchMouseEvent` (gerakan tetikus lewat CDP, dua posisi) ke 6 situs yang punya kelas `cursor`: **0 dari 6** menunjukkan elemen kursor yang berubah posisi/`transform`. Ini **hasil negatif** — saya tidak bisa mengklaim kursor kustom situs-situs itu bekerja; saya hanya bisa melaporkan kelas dan aturannya ada. [T]

**Yang tidak bisa saya pastikan**

- Byte = muat pertama tanpa cache dalam 4,5 dtk; **halaman tidak digulir** → media lazy di bawah lipatan tidak ikut terhitung. "KB ponsel" bisa lebih besar dari desktop karena srcset/varian yang berbeda. Angka ini bukan LCP dan bukan ukuran total situs.
- CSS/JS lintas-origin tidak terbaca → hitungan aturan CSS hanya same-origin (situs CDN-heavy bisa ter-under-count; situs dengan CSS dari origin sendiri lengkap).
- Video tidak diputar; `autoplay`/`loop` dibaca dari atribut. Tidak ada uji kontras warna, tidak ada uji pembaca layar, tidak ada uji LCP/CLS.
- Uji pointer gagal membuktikan kursor kustom (lihat di atas).
- `load_ms` yang saya catat (mis. unseen 13.000 ms) adalah waktu `load` di Chromium headless VM otak tanpa cache — indikasi berat, bukan angka pengguna.
- 6 situs gagal diukur (daftar di §2.6) — tidak saya kira-kira.

**Label bukti**: [T] terverifikasi · [K] klaim pihak lain · [D] dugaan.

---

## 2. Dua puluh situs baru

Semua diakses **2026-12-28**, semua angka [T] kecuali ditandai lain.

### 2.1 Tabel angka — 20 situs

Kolom: *Latar* = `getComputedStyle(body).backgroundColor` (`rgba(0,0,0,0)` = transparan, latar dari elemen lain) · *Font* = keluarga pertama dari CSS/h1 · *KB D / M* = byte muat pertama desktop / ponsel (KB) · *req* = jumlah respons · *anims* = animasi hidup saat diukur · *trans* = elemen ber-transisi · *canvas* · *rm* = jumlah aturan `@media (prefers-reduced-motion)` terbaca · *vt / at* = aturan `view-transition` / `animation-timeline`.

**Studio & agensi (9)**

| # | Situs | Latar | Font | KB D / M | req | anims | trans | canvas | rm | vt / at |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | unseen.co | transparan | Saol Display + Neue Montreal | 7373 / 7372 | 126 | 2 | 33 | 1 | 0 | 0 / 0 |
| 2 | utsubo.com | #000203 | PPMori | 624 / 630 | 21 | 7 | 659 | 1 | 3 | 3 / 0 |
| 3 | basement.studio | #000000 | Geist + Geist Mono | 3092 / 4325 | 131 | 37 | 102 | 3 | 4 | 0 / 0 |
| 4 | monogrid.com | #000000 | HelveticaNeueLTPro | 3236 / 11742 | 95 | 10 | 42 | 1 | 8 | 0 / 0 |
| 5 | www.darkroom.engineering | #000000 | AS Therma + Replica Mono | 108 / 92 | 13 | 7 | 74 | 0 | 8 | 0 / 2 |
| 6 | cuberto.com | #FFFFFF | Suisse Intl | 4742 / 4840 | 46 | 0 | 86 | 0 | 2 | 1 / 0 |
| 7 | lusion.co | #FFFFFF | Aeonik + LusionMono | 10865 / 8865 | 109 | 7 | 69 | 3 | 0 | 0 / 0 |
| 8 | locomotive.ca | transparan | LocomotiveNew + HelveticaNowDisplay | 10297 / 9804 | 25 | 2 | 12 | 2 | 5 | 3 / 3 |
| 9 | obys.agency | #FFFFFF | Obys (kustom) | 2892 / 760 | 47 | 4 | 83 | 1 | 0 | 0 / 0 |

**Portofolio perorangan (6)**

| # | Situs | Latar | Font | KB D / M | req | anims | trans | canvas | rm | vt / at |
|---|---|---|---|---|---|---|---|---|---|---|
| 10 | dennissnellenberg.com | #1C1D20 | Dennis Sans | 753 / 488 | 25 | 5 | 55 | 0 | 0 | 0 / 0 |
| 11 | www.olivierlarose.com | #EBEBEB | PP Editorial New + PP Supply Mono | 66 / 72 | 11 | 0 | 247 | 0 | 0 | 0 / 0 |
| 12 | henryheffernan.com | #000000 | ocr-a-std | 7810 / 11884 | 33 | 3 | 1 | 2 | 0 | 0 / 0 |
| 13 | jhey.dev | #FFFFFF | ui-sans-serif (sistem) | 91 / 266 | 26 | 19 | 0 | 1 | 2 | 1 / 0 |
| 14 | minhpham.design | #0D0D0D | Avant Garde | 13386 / —¹ | 53 | 0 | 72 | 1 | 1 | 0 / 0 |
| 15 | mengto.com | transparan | JetBrains Mono + Card hand | 4254 / 4441 | 77 | 5 | 2 | 1 | 3 | 0 / 0 |

¹ pengukuran ponsel `minhpham.design` mencatat 0 byte (kemungkinan service worker / cache memori) — **tidak sah**, tidak saya pakai.

**Produk premium (5)**

| # | Situs | Latar | Font | KB D / M | req | anims | trans | canvas | rm | vt / at |
|---|---|---|---|---|---|---|---|---|---|---|
| 16 | teenage.engineering | #000000 | TechnoType + ttregular (20 `@font-face`) | 1032 / 1057 | 85 | 0 | 3 | 0 | 1 | 0 / 1 |
| 17 | www.bang-olufsen.com/en | transparan | BeoSupreme + BeoLogue | 6078 / 5978 | 101 | 1 | 72 | 0 | 0 | 0 / 1 |
| 18 | www.polestar.com | #FFFFFF | Polestar Unica | 1004 / 1003 | 14 | 0 | 76 | 0 | 0 | 0 / 0 |
| 19 | www.apple.com/vision-pro | #FFFFFF | SF Pro Display / Text (63 `@font-face` terbaca) | 2230 / 1800 | 41 | 6 | 624 | 0 | 3 | 0 / 2 |
| 20 | www.leica-camera.com | transparan | FontProduktdesign + Outfit | 1745 / 1692 | 45 | 0 | 219 | 0 | 1 | 0 / 0 |

---

### 2.2 Studio & agensi (9) — kenapa terasa mahal, apa pemicunya

**1. unseen.co — Unseen Studio (brand/digital/motion, UK)** · `https://unseen.co/`
- *Mahal karena:* tipografi dua wajah — **Saol Display** (serif display) untuk judul, **Neue Montreal** untuk sisanya — di atas kanvas Three.js (1 canvas; JS 1.617 KB mentah menyebut `three` 201×, GSAP 41×, ScrollTrigger 45×, SplitText 6×). 126 req / **7.373 KB** desktop = 7.372 KB ponsel; 8 origin luar (demandbase, insightful.cloud, google analytics) [T].
- *Pemicu:* scroll (ScrollTrigger 45×; `wheel` 16× di JS), pointer (`mousemove` 13×, rAF 14×), 33 elemen transisi, 11 elemen berkelas `cursor` (kursor kustom ada di DOM; uji klik saya tidak membuktikannya — §1.3).
- *Catatan jujur:* `h1` terukur 28 px bertuliskan "Home" — judul besar bukan `<h1>`; tinggi dokumen 800 px = viewport → scroll virtual; **0 aturan `prefers-reduced-motion`**; `load` 13 dtk di headless.

**2. utsubo.com — Utsubo (studio digital, Lisbon)** · `https://utsubo.com/`
- *Mahal karena:* **659 elemen transisi** (terbanyak di 20) — hampir semua elemen punya transisi sendiri; PPMori (Pangram Pangram) di 64 px; Three.js + Lenis; 21 `@keyframes`; **3 aturan view-transition** (14 sebutan di CSS) → transisi antar halaman native. 624 KB / 21 req; 3 origin luar [T].
- *Pemicu:* hover (659 trans), scroll (`wheel` 14×, rAF 19×), transitions API antar view.
- *Catatan:* `innerText` hanya **27 karakter** → isi hampir seluruhnya di kanvas/JS; hanya 3 aturan `prefers-reduced-motion`.

**3. basement.studio — studio digital & branding** · `https://basement.studio/`
- *Mahal karena:* 3 canvas + **37 animasi hidup** (hanya 4 aturan reduced-motion); Geist + Geist Mono; **54 container grid** (grid 6 kolom, 36 anak); 102 elemen transisi; 131 req / 3.092 KB; `three` disebut 168×, GSAP 4× [T].
- *Pemicu:* scroll (`wheel` 13×), pointer (`pointermove` 6×, `pointerdown` 12×), 37 animasi (termasuk 37 `infinite`), 3 elemen kelas cursor.

**4. monogrid.com — MONOGRID (creative innovation studio, Milan)** · `https://monogrid.com/`
- *Mahal karena:* kanvas WebGL + video loop; Helvetica Neue LT Pro 55 px; grid 10 kolom/60 anak; GSAP (88 sebutan) + ScrollTrigger (22) + Lenis; 10 animasi infinite [T].
- *Pemicu:* hover/scroll (`wheel` 30×, rAF 32×), pointer (4×/18×).
- *Catatan:* **3.236 KB desktop → 11.742 KB ponsel (197 req)** — kenaikan 263% saat pindah ke 390 px; `load` 7 dtk. 8 aturan reduced-motion (terbaik di 20).

**5. darkroom.engineering — studio (Kanada)** · `https://www.darkroom.engineering/`
- *Mahal karena:* **108 KB / 13 req / 0 origin luar** — yang paling ringan di 20, tapi terasa paling "terkendali": AS Therma di **177,78 px** (h1), Replica Mono untuk label, 7 `<video>` loop, **74 elemen transisi**, 61 container grid, keyframes bernama (`glyph-strip-cycle`, `reveal-menu-item`, `backrooms-wipe`), **2 aturan `animation-timeline`** (scroll-driven CSS) + 13 sebutan [T].
- *Pemicu:* scroll (CSS scroll-driven, `wheel` 3×), video loop, 8 aturan reduced-motion + 24 sebutan `prefers-reduced-motion` di CSS (paling sadar di 20).
- *Pelajaran:* bukti bahwa "mewah" bisa dibuat **dengan 108 KB**.

**6. cuberto.com — Cuberto (agency, AS/Rusia)** · `https://cuberto.com/`
- *Mahal karena:* **11 video loop** (1 autoplay), 36 `<img>`; `mix-blend-mode` di 6 elemen (5 `lighten`, 1 `exclusion`) + `backdrop-filter` 2 + `filter` 5; **1 aturan view-transition** (9 sebutan); Suisse Intl 72 px; GSAP + Lenis; 86 trans; `innerText` 9.226 karakter (konten nyata terbaca) [T].
- *Pemicu:* scroll (`wheel` 12×), pointer (`mousemove` 11×), hover; satu elemen kelas `Cursor`.
- *Catatan:* `load` 2,3 dtk walau 4.742 KB; 2 aturan reduced-motion.

**7. lusion.co — Lusion (3D & interactive, Bristol)** · `https://lusion.co/`
- *Mahal karena:* **3 canvas** WebGL (world 3D), Three.js (147 sebutan) + SplitText (23×), Aeonik + LusionMono + IBM Plex Mono; 12 kolom; 6 animasi infinite; **10.865 KB / 109 req** [T].
- *Pemicu:* scroll (`wheel` 20×), pointer (3×), 69 trans.
- *Catatan:* latar putih tapi 3D penuh; **0 aturan reduced-motion**; scroll virtual (doc 800); sel 390 px tetap 3 canvas → 8.865 KB di ponsel.

**8. locomotive.ca — Locomotive (agency, Montreal)** · `https://locomotive.ca/`
- *Mahal karena:* 2 canvas + **2.504 KB JS mentah** (25 req → chunk besar), GSAP + Three (178×) + Lenis (35×) + SplitText + barba (20×) + Swiper (482×) + oblique `locomotive` (164×); LocomotiveNew; **3 aturan view-transition & 3 aturan animation-timeline**; 10 `@keyframes` [T].
- *Pemicu:* pointer (10×/13×), scroll (`wheel` 16×, rAF 44×).
- *Catatan:* 10.297 KB desktop, 9.804 KB ponsel; 5 aturan reduced-motion; 6 origin luar; `load` 1,7 dtk (chunk besar tapi cepat).

**9. obys.agency — Obys (agency, Ukraine)** · `https://obys.agency/`
- *Mahal karena:* font kustom **Obys** (1 `@font-face`), 1 canvas, 38 `<img>`, `mix-blend-mode: difference` 3 elemen, grid 8 kolom berisi **184 anak** (inde/arsip proyek), 83 trans [T]. 2.892 KB desktop → **760 KB ponsel** (artifact: kanvas tidak dimuat di ponsel: 0 canvas).
- *Pemicu:* scroll (`wheel` — 0 di statis karena JS eksternal `cms.obys.agency` 19 req), hover (83 trans), kanvas.
- *Catatan:* `text` 6.947 karakter; **0 aturan reduced-motion**; scroll virtual desktop; 0 `@keyframes` (semua animasi via JS).

### 2.3 Portofolio perorangan (6)

**10. dennissnellenberg.com — Dennis Snellenberg (freelance designer & developer)** · `https://dennissnellenberg.com/`
- *Mahal karena:* **h1 192 px** "Dennis Sans" (font kustom, 6 `@font-face`); 5 animasi infinite bernama (`globe`, `globeBounce`, `digitalball`, `rotateLoad`…); GSAP + ScrollTrigger (52 sebutan) + barba (14×) + locomotive (16×); 55 trans; 753 KB / 25 req [T].
- *Pemicu:* scroll (ScrollTrigger), page transition (barba), pointer (`mousemove` 4×); 5 origin luar termasuk jQuery CDN (code.jquery.com) — catatan untuk kita: jangan.
- *Catatan:* **0 aturan reduced-motion**; scroll virtual di desktop (doc 800), 450 ÷ 3.690 di ponsel; 3.190 ms load.

**11. olivierlarose.com — Olivier Larose (independent design engineer)** · `https://www.olivierlarose.com/`
- *Mahal karena:* **66 KB / 11 req / 0 origin luar** — dan tetap terasa mahal: **247 elemen transisi**, 83 container grid, PP Editorial New + PP Supply Mono + Great Vibes, Lenis + locomotive; `innerText` 8.114 karakter (terbaca) [T].
- *Pemicu:* hover (247 trans → link preview/playground), pointer (rAF 5×), scroll (`wheel` 10×).
- *Catatan:* **0 aturan reduced-motion**; `h1` 44,8 px PP Editorial New; tanpa canvas.

**12. henryheffernan.com — Henry Heffernan (creative developer, 3D)** · `https://henryheffernan.com/`
- *Mahal karena:* **2 canvas** 3D + 2 `video`, 909 KB JS (three 453×), OCR-A (`ocr-a-std`) sebagai satu-satunya font; 3.000-an `jittery`/`dotty`/`blink` keyframes; 7.810 KB desktop → **11.884 KB ponsel**; `innerText` 731 karakter [T].
- *Pemicu:* scroll (rAF 11× + `wheel` 16×), pointer (8×/13×), 2 elemen kelas cursor.
- *Catatan:* **0 aturan reduced-motion**; scroll virtual; `h1` tidak ada (judul di kanvas).

**13. jhey.dev — Jhey Tompkins (creative developer, Google)** · `https://jhey.dev/`
- *Mahal karena:* **91 KB / 26 req**, tanpa library; 19 animasi + 16 `@keyframes` (`telemetry-marquee`, `ride`, `arm`, `claw`, `dot-place`, `reveal`); 1 canvas; **1 aturan view-transition** (6 sebutan) + `@property` 60×; **14 sebutan `prefers-reduced-motion`**; `filter` 4 [T].
- *Pemicu:* scroll (CSS), hover, view transition; marquee kelas 1 (telemetry-marquee).
- *Catatan:* ponsel 266 KB (3× desktop); 2 aturan reduced-motion; h1 70,6 px.

**14. minhpham.design — Minh Pham (multidisciplinary designer)** · `https://minhpham.design/`
- *Mahal karena:* **13.386 KB / 53 req** (terberat ke-2 setelah readymag), 3 video, 21 `<img>`, Avant Garde 104 px, GSAP (62×) + Three (455×) + Lenis + ScrollTrigger + SplitText; 44 elemen berkelas `cursor`; body punya kelas `no-system-cursor lenis-stopped` → kursor kustom + scroll virtual; 1 elemen `<audio>`; `clip-path` 44× [T].
- *Pemicu:* pointer (`mousemove` 20×, `pointerdown` 5×), scroll (`wheel` 26×), hover (72 trans).
- *Catatan:* 1 aturan reduced-motion; byte ponsel tidak terukur (lihat catatan tabel); `load` 3,2 dtk.

**15. mengto.com — Meng To (designer, "Room 07")** · `https://mengto.com/`
- *Mahal karena:* 1 canvas Three (WebGL), `cursor: none` di CSS (1 aturan), JetBrains Mono + font kustom "Card hand", keyframes `receiver-sweep`, `phosphor-dust`, `signal-drift`, `lift-note` (radio/signal metaphor), `filter` 4, `mask-image` 10; 4.254 KB / 77 req [T].
- *Pemicu:* scroll (rAF 2×; doc 801 = virtual), pointer, hover (2 trans); 3 aturan reduced-motion.
- *Catatan:* `innerText` 116 karakter → isi utama di kanvas; `h1` 24 px (aksara Jepang "夜間通信") — judul bukan headline.

### 2.4 Produk premium (5)

**16. teenage.engineering — Teenage Engineering** · `https://teenage.engineering/`
- *Mahal karena:* **20 `@font-face`** (TechnoType, ttregular, Unicode) + HTML 146 KB; 0 animasi hidup saat diukur, hanya **3 elemen transisi** → "mewah dari tipografi dan tata letak, bukan gerak"; grid 12 kolom; `filter` 2; `@keyframes` `bulge`, `_load_…`, `_mrq-scroll_…` (marquee) [T]. 1.032 KB / 85 req.
- *Pemicu:* sedikit — hover/marquee; `animation-timeline` 1 aturan (static) [T].
- *Catatan:* 9 origin luar termasuk `ad.doubleclick.net`/googleads → contoh yang tidak boleh ditiru; `h1` kosong (judul pakai elemen lain).

**17. www.bang-olufsen.com/en — Bang & Olufsen** · `https://www.bang-olufsen.com/en`
- *Mahal karena:* BeoSupreme + BeoLogue (12 `@font-face`), **41 `@keyframes`**, 72 trans, GSAP (60×) + ScrollTrigger (29×) + barba, 1 video; 6.078 KB / 101 req / **12 origin luar**; 480 KB HTML + 3.137 KB JS [T].
- *Pemicu:* scroll (`wheel` 34×, rAF 27×), pointer (5×/14×), hover.
- *Catatan:* **0 aturan reduced-motion**; scroll virtual desktop; `load` 9,4 dtk.

**18. www.polestar.com — Polestar** · `https://www.polestar.com/`
- *Mahal karena:* Polestar Unica (1 `@font-face`), **21 aturan `:has()`** (state CSS murni), 76 trans, **14 req / 1.004 KB** (paling hemat request di 20) tapi 2.659 KB JS dalam satu bundle; grid 12 kolom; easing `cubic-bezier(.15,1,.35,1)` 4× [T].
- *Pemicu:* hover (76 trans), scroll; tanpa animasi saat load.
- *Catatan:* **0 aturan reduced-motion**; `innerText` 495 karakter; h1 30 px ("Select your region" — halaman region-selector, bukan beranda penuh).

**19. www.apple.com/vision-pro — Apple Vision Pro** · `https://www.apple.com/vision-pro/`
- *Mahal karena:* **26 `<video>`** (22 loop), **624 elemen transisi**, **63 `@font-face`** (SF Pro + AR/JP/KR), 29 `@keyframes` globalnav, **2 aturan `animation-timeline`**, `scroll-snap` 9, `backdrop-filter` 79 sebutan; **tinggi dokumen 31.381 px** di 1280 (≈39 layar) → 22.714 px di ponsel; `innerText` 21.619 karakter [T]. 2.230 KB / 41 req — **paling hemat per byte di 20** (1 origin luar).
- *Pemicu:* scroll (scroll-driven CSS + snap), hover (624 trans), video loop; 3 aturan reduced-motion.
- *Catatan:* pola "satu halaman panjang, satu produk" — pelajaran: **panjang bukan masalah kalau tiap layar punya gambar**.

**20. www.leica-camera.com — Leica Camera** · `https://www.leica-camera.com/`
- *Mahal karena:* **481 `<img>`** (halaman berat gambar/editorial), 219 elemen transisi, FontProduktdesign + Outfit 76 px, barba (1×), 9 `@keyframes`; 13.256 px scroll height (12.352 di ponsel); `innerText` 10.694 karakter — **kaya teks** (produk, berita, katalog); 1.745 KB / 45 req [T].
- *Pemicu:* hover (219 trans), scroll (`wheel` 17×), gambar lazy.
- *Catatan:* 1 aturan reduced-motion; `backdrop-filter` 15×; tanpa canvas/video.

### 2.5 Lintas 20 — apa yang benar-benar membuat "mahal"

- **Tipografi dulu, bukan 3D.** Dari 20 situs: **18 memakai wajah huruf yang dirancang khusus (kustom atau berlisensi)** — Saol Display, PPMori, Suisse Intl, Aeonik, AS Therma, LocomotiveNew, Obys, Dennis Sans, PP Editorial New, Avant Garde, Polestar Unica, BeoSupreme/BeoLogue, TechnoType, SF Pro, FontProduktdesign, ocr-a-std, HelveticaNeueLTPro, Card hand; 2 sisanya: basement.studio (Geist, open-source) dan jhey.dev (font sistem) [T dari CSS]. Ukuran `h1` yang terukur: 192 px (denniss), 178 px (darkroom), 104 px (minhpham), 87 px (basement), 76 px (leica), 70 px (locomotive), 72 px (cuberto), 64 px (utsubo) — tetapi **7 situs tidak punya `<h1>` yang terukur** (3 di antara 20: obys, henryheffernan, teenage; 4 di luar 20: klim, grillitype, vanmoof, readymag) [T].
- **Grid: 12 kolom + banyak container.** Container `display:grid` yang terhitung: olivierlarose 83, darkroom 61, basement 54, pangrampangram 53, polestar 38, are.na 32, studiofreight 31, locomotive 29; leica 0 (tak ada container grid terbaca di DOM awal). Grid 12 kolom terbaca di 5 situs: locomotive, lusion, polestar, teenage, nothing.
- **Warna: 8 gelap pekat, 7 terang, sisanya gading/transparan.** Latar #000000 di 4 dari 20 (basement, darkroom, henryheffernan, teenage, monogrid #000) dan #0D0D0D (minhpham) [T].
- **Material halus: `mix-blend-mode`.** Terukur di 11 dari 29 situs: studiofreight 131 elemen (`exclusion` 126), are.na 15 (`screen`), grillitype 12 (`multiply`), cuberto 6 (`lighten`/`exclusion`), obys 3 (`difference`), locomotive 2, + sisanya 1. Ini "mahal yang tak terlihat" — dengan 0 library [T].
- **Gerak berbasis scroll makin native**: `animation-timeline` (CSS scroll-driven) terbaca di 9 dari 29: pangrampangram 6 aturan, locomotive 3, darkroom 2, apple 2, studiofreight/nothing/teenage/bang-olufsen/are.na 1 [T].
- **3D bukan monopoli**: 11 dari 20 punya `<canvas>`; WebGL/three disebut di JS unseen, utsubo, basement, monogrid, lusion (3 canvas), locomotive (2), henryheffernan (2), minhpham, mengto, jhey — dan **tanpa** WebGL: darkroom (7 video), cuberto (11 video), apple (26 video), leica (481 img) juga terasa "mahal".
- **Kecepatan tetap bisa**: load `darkroom` 0,94 dtk (108 KB), `olivierlarose` 0,8 dtk (66 KB), `jhey` 1,2 dtk (91 KB) — lawan `unseen` 13 dtk (7.373 KB) dan `bang-olufsen` 9,4 dtk [T].

### 2.6 Diukur tapi tidak masuk 20 — dan yang gagal

| Situs | KB D / M | req | origin luar | canvas | video | anims | rm | Kenapa tidak masuk 20 |
|---|---|---|---|---|---|---|---|---|
| www.merci-michel.com | 1456 / 1098 | 16 | 2 | 1 | 0 | 1 | 0 | studio hebat (WebGL + satu easing `cubic-bezier(0.19,1,0.22,1)` 146×), tapi teks statis hanya 130 karakter; CSS tak terbaca di percobaan ke-2 → angka statis tidak lengkap |
| www.studiofreight.com | 2168 / 1509 | 114 | 6 | 0 | 0 | 0 | 0 | 131 blend `exclusion`; 60 `@font-face`; 0 animasi saat load → menarik tapi cadangan |
| pangrampangram.com | 3526 / 1917 | 133 | 13 | 0 | 0 | 25 | 9 | foundry: 546 elemen transisi, 6 aturan animation-timeline, 22 kf — cadangan kuat |
| grillitype.com | 3051 / 6617 | 123 | 7 | 0 | 0 | 0 | 3 | foundry: lottie (1.193 sebutan), 12 blend multiply, 78 `:has()`, 9 view-transition |
| klim.co.nz | 3603 / 2456 | 51 | 8 | 1 | 1 | 0 | 2 | foundry: SOEHNE, 24 container grid, 9 sebutan view-transition |
| nothing.tech | 3525 / 3254 | 158 | **26** | 0 | 0 | 0 | 0 | produk: contoh "berat karena pihak ketiga" — 158 req/26 origin (Shopify, Mux, clarity, forter…) |
| www.vanmoof.com | 12921 / 9327 | 83 | 8 | 0 | 2 | 1 | 0 | 12.929 KB + 15 request gagal; 16 elemen kelas cursor |
| www.are.na | 7956 / 13850 | 114 | 5 | 0 | 0 | 68 | 0 | platform: 68 animasi, 15 blend `screen`, 41 infinite; ponsel 13.850 KB |
| readymag.com | 34234 / **57632** | 458 | 27 | 1 | 6 | 1 | 0 | paling berat yang saya ukur (57 MB di ponsel) — contoh batas atas |

**Gagal diukur (tidak saya kira-kira):** `immersive-garden.com` (HTTP 521, server down), `rimowa.com` (403 Access Blocked), `aesop.com` (Cloudflare "Just a moment…"), `iwc.com`, `hermes.com`, `rolex.com` (403), `adhamdannaway.com` (502), `arjunkhedekar.com`, `studio-nz.com`, `kiel.design` (koneksi gagal), `montblanc.com` (koneksi gagal). `leica.com` hanya halaman pemilih perusahaan (6 KB) → saya pakai `leica-camera.com`.

---

## 3. Katalog pola 2026 — yang belum banyak dibahas

Format: **apa** · **bukti [T] 2026-12-28** · **ongkos & risiko** · **skill terpasang** (di profil `rupa`/`laras`: `scroll-craft`, `gsap-core`/`timeline`/`scrolltrigger`/`plugins`/`utils`/`performance`/`frameworks`/`react`, `threejs-scene`, `hallmark`, `ui-styling`, `ui-ux-pro-max`, `design-system`, `design`, `brand`, `creative/p5js`, `creative/popular-web-designs`, `creative/claude-design`, `creative/framer-motion`, `creative/ui-mockup-token-measure`, `creative/mockup-scroll-record`, `creative/sloplint-run`, `creative/ui-ux-design`, `design/ui-anti-slop`).

### 3.1 Scroll storytelling bab-per-bab — *page grammar* ala `scroll-craft`

- **Apa.** Bukan "efek scroll": **grammar** — apa yang disebut satu bab — dipilih lebih dulu, lalu tiap bab diberi satu *device*. `scroll-craft` mendefinisikan **8 grammar** (filmic one-shot · chaptered editorial · live surface · continuous world · typographic poster · gallery/catalog · split stage · rhythmic cutlist) dan **10 device** (`scrub`, `pin`, `pan`, `reveal`, `kinetic`, `parallax`, `count`, `flow`+`in`, pointer, `drift`), masing-masing dengan **larangan** (mis. grammar tertentu melarang `pin`). Ada gerbang "fingerprint" (beda ≥4 dari 6 dimensi dari build sebelumnya), kurva perasaan ditulis sebelum tabel device, dan engine `scrollcraft.js` memublikasikan `--sc-p` per bab supaya CSS bisa menggerakkannya. [T: SKILL.md + references/]
- **Bukti 2026.** Scroll-driven CSS native (`animation-timeline`) sudah dipakai 9 dari 29: pangrampangram 6 aturan, locomotive 3, darkroom 2, apple 2, studiofreight 1, nothing 1, teenage 1, bang-olufsen 1, are.na 1. Panjang cerita: apple 31.381 px (≈39 layar), leica 13.256 px, cuberto 11.854 px, utsubo 10.764 px, monogrid 10.715 px [T].
- **Ongkos & risiko.** GSAP ScrollTrigger 17,6 KB gzip (angka lama, tetap berlaku). Grammar `filmic one-shot` (pin + scrub) adalah yang paling sering menimbulkan "scroll ditahan"; `scroll-craft` sendiri melarang lebih dari 2 bab `scrub`, mewajibkan ≥4 keluarga device berbeda dan tidak dua berurutan sama. [D] Untuk CV/proyek: 1 bab `pin` maksimum; sisanya `flow`/`reveal`.
- **Skill:** `scroll-craft` (grammar + device + engine + gerbang fingerprint), `gsap-scrolltrigger`, `gsap-timeline`, `gsap-utils`, `gsap-performance`; verifikasi: `mockup-scroll-record` (rekam scroll), `sloplint-run`.

### 3.2 3D / WebGL *art direction* — bukan sekadar node

- **Apa.** Kanvas bukan hiasan "node+garis": ia **material utama** — dunia 3D (lusion 3 canvas), objek fisik (threejs-scene: geometri prosedural, lathe, instancing, langit/sun PBR, bayangan lunak, AO, bloom, kamera terbang, *quality tiers*), atau medan (shader). Alternatif tanpa WebGL: video loop sebagai "render" (darkroom 7 video, cuberto 11, apple 26).
- **Bukti.** Canvas di 11 dari 20: lusion 3 (10.865 KB), basement 3 (3.092 KB), locomotive 2, henryheffernan 2, unseen 1, utsubo 1, monogrid 1, obys 1, minhpham 1, mengto 1, jhey 1. Di 390 px **canvas tetap dimuat** di hampir semuanya (lusion 3, basement 2, unseen 1, utsubo 1, monogrid 1, henryheffernan 2, minhpham 1, mengto 1, jhey 1) — lusion 8.865 KB di ponsel [T]. Obys kebalikannya: canvas 0 di ponsel → 760 KB.
- **Ongkos & risiko.** Three.js tree-shake 134,8 KB gzip (lama, tetap). GPU/baterai HP, WebGL gagal → perlu fallback gambar/SVG; teks di kanvas tidak terbaca AT. `threejs-scene` punya resep *quality tiers* dan starter 60 fps.
- **Skill:** `threejs-scene` (geometri prosedural, shader patch, tekstur kanvas, kamera, quality tier), `creative/p5js` (sketsa/ shader), `gsap-plugins` (DrawSVG/MorphSVG untuk fallback SVG).

### 3.3 Kinetic typography

- **Apa.** Huruf besar sebagai objek gerak: baris/bab naik dari mask, kata pindah, huruf di-scramble/decode, marquee. Beda dengan 2023: sekarang dikombinasikan dengan scroll-driven CSS, bukan hanya JS.
- **Bukti.** `h1` 70–192 px (denniss 192, darkroom 178, minhpham 104, basement 87, leica 76, cuberto 72, locomotive 70); keyframes bernama: darkroom `glyph-strip-cycle`, `reveal-menu-item`; jhey `telemetry-marquee`, `ride`; mengto `receiver-sweep`, `phosphor-dust`; Denniss `globe`, `digitalball`; utsubo 21 kf; basement 11 kf. SplitText disebut di JS: lusion 23×, unseen 6×, locomotive 6×, minhpham 1× [T].
- **Ongkos & risiko.** SplitText 3,6 KB gzip, Splitting 1,7 KB. Risiko: urutan baca pembaca layar (bungkus `aria-hidden` untuk lapisan pecah + sediakan teks asli), kata terpotong di 390 px, dan kontras saat teks `opacity` 0 sebelum animasi. [D]
- **Skill:** `gsap-plugins` (SplitText, ScrambleText), `scroll-craft` (device `kinetic`), `gsap-timeline`, `ui-styling`/`canvas-fonts` (font), `design/ui-anti-slop` (jangan italic di tengah judul, dsb.), `hallmark`.

### 3.4 Text reveal

- **Apa.** Baris/kata/paragraf muncul lewat mask, `clip-path`, atau `translateY` — sekarang juga bisa tanpa JS: `animation-timeline: view()` + `@starting-style` (0 KB).
- **Bukti.** Keyframes/keluarga bernama 'reveal'-ish: darkroom `reveal-menu-item`, `reveal-theme-line`; jhey `reveal`; olivierlarose `reveal-fallback`; cuberto/utsubo `astroFadeIn*`; `clip-path` count: darkroom 5, cuberto 9, minhpham 44, apple 24, apple `mask-image` 22, minhpham 2, mengto 10, jhey 4. 7 situs dari 29 punya view-transition (utsubo 3 aturan, locomotive 3, cuberto 1, jhey 1, studiofreight 1, nothing 1, are.na 1) [T].
- **Ongkos & risiko.** CSS murni 0 KB, JS 1–2 KB. Menyembunyikan teks sampai animasi = risiko konten hilang bila JS mati → pola aman: mulai dari **terlihat**, animasi hanya "menata ulang". [D]
- **Skill:** `gsap-scrolltrigger` (batch reveal), `gsap-core` (from/stagger), `scroll-craft` (`reveal` device, cue `data-sc-cue`), `hallmark` (aturan 7: konten terlihat dengan script off).

### 3.5 Image / photo treatment

- **Apa.** Foto bukan kotak persegi: duotone/grayscale→warna saat hover, halftone, potong tepi, bingkai, parallax lapisan, atau video menggantikan foto. Sejak batasan "tanpa foto" dicabut, ini lapisan "mewah" termurah.
- **Bukti.** img: leica 481, apple 71, basement 40, obys 38, pangrampangram 37, cuberto 36, are.na 25, studiofreight 26, minhpham 21, bgo 17, klim 16, nothing 15, vanmoof 13, darkroom 11. video: apple 26 (22 loop), cuberto 11 (1 autoplay, 11 loop), darkroom 7 (loop), minhpham 3, henryheffernan 2. blend: studiofreight 131 `exclusion`, are.na 15 `screen`, grillitype 12 `multiply`, cuberto 6 `lighten`, obys 3 `difference`. `filter` (blur/grayscale dsb.): cuberto 5, darkroom 6, klim 7, jhey 4, mengto 4 [T].
- **Ongkos & risiko.** Satu JPEG 922 KB pernah lebih berat dari seluruh beranda lama (69,5 KB) — kompresi wajib (WebP/AVIF, `srcset`), `loading="lazy"`, dimensi tetap (CLS). Foto orang butuh izin + alt beneran. [D]
- **Skill:** `scroll-craft/references/assets.md` (generate + encode), `ui-styling` (canvas-based visual), `creative/p5js` (halftone/duotone), `design-system` (token warna untuk duotone).

### 3.6 Audio

- **Apa.** Suara sebagai lapisan: klik tombol = putar pendek, atau ambience halus. Hanya boleh **setelah gestur pengguna** (autoplay diblokir browser) dan selalu ada mute.
- **Bukti.** Di 29 situs **hanya 1** punya `<audio>`: `minhpham.design` (1 elemen) [T]. Tidak ada satu pun yang memaksa suara saat load (autoplay `<video>`: cuberto 1, sisanya 0). Referensi lama: petrillo "Volume: drag", Kualo 404 "Turn sound on".
- **Ongkos & risiko.** 0 KB library (WebAudio/`<audio>`); file suara 50–300 KB [D]. WCAG 1.4.2 kontrol suara; autoplay dilarang browser; jangan jadikan suara syarat navigasi.
- **Skill:** tidak ada skill khusus suara di profil. Tangani manual (+ `gsap-utils` untuk memetakan scroll→gain).

### 3.7 View transitions

- **Apa.** Transisi antar-halaman/konten native (`@view-transition`, `view-transition-name`) — 0 KB library, didukung Chrome/Edge/Safari/Firefox (single-document 93,33% di caniuse, angka lama 2026-12-28) [K].
- **Bukti.** 7 dari 29 punya aturan `view-transition` yang terbaca: utsubo 3, locomotive 3, cuberto 1, jhey 1, studiofreight 1, nothing 1, are.na 1; sebutan CSS: utsubo 14, cuberto 9, basement 9, vanmoof 9, grillitype 9, klim 9; `@starting-style` juga ada (grillitype 4 aturan, locomotive 1) [T].
- **Ongkos & risiko.** 0 KB; durasi pendek (≤0,3–0,4 dtk), hormati `prefers-reduced-motion`. Di situs multi-halaman statis (kita: index/proyek/cv, ID/EN) ini paling pas untuk berpindah view — tanpa library.
- **Skill:** tidak ada skill khusus (native); kerjakan dengan `gsap-timeline` (kalau butuh fallback JS) + `ui-ux-design`/`hallmark` (gerbang aksesibilitas).

### 3.8 Custom cursor

- **Apa.** Kursor buatan (cincin/titik/label) mengikuti pointer — hanya untuk `(pointer: fine)`; sentuh tidak punya hover.
- **Bukti.** Kelas `cursor` di DOM: utsubo 0, unseen 11, basement 3, cuberto 1 (kelas `Cursor`), minhpham 44 (+ `body.no-system-cursor`), grillitype 27, vanmoof 16, nothing 8, henryheffernan 2, mengto (aturan `cursor:none` 1), apple (4 aturan `cursor:none`) [T]. **Uji pointer CDP ke 6 situs: 0 dari 6 menunjukkan elemen kursor bergerak** — jadi "kursor kustom berfungsi" belum terbukti [T negatif]. `hardwareoperations.com` (riset lama) pakai `* { cursor:none !important }` + label koordinat.
- **Ongkos & risiko.** JS sendiri 2–4 KB; jangan `cursor:none` global (kursor hilang = pengguna buta posisi), sediakan fallback di `(pointer: coarse)`, dan fokus keyboard tetap terlihat.
- **Skill:** tidak ada skill khusus; `design/ui-anti-slop` + `hallmark` (jangan sembunyikan fokus), `gsap-utils` (`quickTo` untuk interpolasi).

### 3.9 Noise / grain

- **Apa.** Lapisan butir film/noise untuk menghangatkan warna datar: SVG `feTurbulence` sebagai latar, atau tekstur PNG/WEBP kecil berulang, atau noise di shader.
- **Bukti 2026-12-28.** **Saya tidak menemukan bukti yang bisa dipertanggungjawabkan** bahwa 20 situs ini memakai grain: hasil `feTurbulence` di polestar/klim/locomotive ternyata **daftar nama tag SVG di dalam library** (bukan pemakaian), dan `noise` di unseen (117×), lusion (254×), locomotive (69×) kemungkinan fungsi noise GLSL — saya tidak memilah itu. Yang **terukur** hanya `filter` non-none (cuberto 5, darkroom 6, klim 7, jhey 4, mengto 4) — belum tentu grain [T untuk hitungan, **dugaan** untuk arti]. Referensi lama: webdesign.tutsplus, css-tricks, "Perfect Grain" (27 Apr 2026) [K]. **Label: pola yang saya sarankan dicoba [D], bukan temuan.**
- **Ongkos & risiko.** Tekstur 5–20 KB atau 0 KB (SVG filter); SVG `feTurbulence` penuh layar itu mahal di GPU ponsel → pakai tekstur statis kecil yang di-`repeat` dan `opacity` 0,04–0,08. Jangan di atas teks [D].
- **Skill:** `creative/p5js` (bikin tekstur), `ui-styling` (canvas), `design-system` (token opacity).

### 3.10 Halftone / blend modes

- **Apa.** `mix-blend-mode` (`multiply`/`screen`/`difference`/`exclusion`/`lighten`) + halftone (titik raster) sebagai material cetak — bukan hiasan.
- **Bukti (terkuat di seluruh dokumen).** studiofreight **131** elemen (exclusion 126, difference 5); are.na **15** (`screen`); grillitype **12** (`multiply`); cuberto **6** (lighten 5, exclusion 1); obys **3** (`difference`); locomotive 2 (`difference`); lusion, olivierlarose, henryheffernan, mengto, nothing 1; + `backdrop-filter`: apple 79 sebutan, vanmoof 17, leica 15, jhey 7, nothing 6, basement 6 [T]. Semua 0 library.
- **Ongkos & risiko.** CSS murni 0 KB. Blend mode + `filter`/`backdrop-filter` di banyak elemen = biaya kompositing; `backdrop-filter` di ponsel sering bikin jank. Halftone sebaiknya gambar/tekstur statis, bukan filter per frame [D].
- **Skill:** `creative/p5js` (halftone), `ui-styling` (canvas), `design/ui-anti-slop` (melarang "gradient orbs"/glass by default — blend mode harus punya alasan), `hallmark`.

### 3.11 Shaders

- **Apa.** Fragment shader untuk medan/ material (gradient fluida, noise displacement, refraksi) — bisa lewat Three.js (`ShaderMaterial`) atau WebGL mentah tanpa library (0 KB).
- **Bukti.** Tidak terukur langsung. Indikasi: kanvas di 11/20; `noise` disebut ratusan kali di JS unseen/lusion/locomotive → mungkin GLSL [D]. Referensi lama: 4–5 canvas mariavasilyeva (distorsi gambar), ntch 3 canvas (843 KB JS).
- **Ongkos & risiko.** 0 KB library kalau WebGL mentah (~5–12 KB shader), atau 134,8 KB Three tree-shake. GPU/baterai; `prefers-reduced-motion` dan **fallback gambar statis** wajib; batasi `dpr` ≤1,5 dan matikan di layar kecil kalau perlu [D].
- **Skill:** `threejs-scene` (shader patch + quality tier), `creative/p5js` (sketsa shader), `gsap-performance`.

### 3.12 Ringkas — pola × skill × contoh × biaya

| Pola | Contoh terukur (2026-12-28) | Biaya [T] | Skill |
|---|---|---|---|
| Bab-per-bab / grammar | pangrampangram 6 aturan `animation-timeline`, apple 31.381 px | GSAP ScrollTrigger 17,6 KB gzip; CSS 0 | `scroll-craft`, `gsap-scrolltrigger`, `gsap-timeline`, `gsap-utils` |
| 3D/WebGL art direction | lusion 3 canvas / 10.865 KB; darkroom 0 canvas / 108 KB | Three 134,8 KB; video = MB | `threejs-scene`, `creative/p5js` |
| Kinetic type | denniss h1 192 px; darkroom 178 px; SplitText di 4 situs | SplitText 3,6 KB | `gsap-plugins`, `scroll-craft` (`kinetic`) |
| Text reveal | cuberto 86 trans; apple 624 trans; 7 situs view-transition | 0–2 KB | `gsap-scrolltrigger`, `gsap-core`, `scroll-craft` |
| Foto/video treatment | leica 481 img; apple 26 video; cuberto 11 video; 6 blend situs | KB–MB media | `scroll-craft/assets.md`, `ui-styling`, `creative/p5js` |
| Audio | minhpham 1 `<audio>`; 0 autoplay | 0 KB lib + berkas | manual |
| View transitions | utsubo 3 aturan; locomotive 3; cuberto 1 | 0 KB | manual + `hallmark` |
| Custom cursor | minhpham 44 kelas + `no-system-cursor`; unseen 11 | 2–4 KB | manual + `design/ui-anti-slop` |
| Noise/grain | **belum terbukti** di 20 situs | 0–20 KB | `creative/p5js` |
| Blend / halftone | studiofreight 131; are.na 15; grillitype 12; cuberto 6 | 0 KB | `creative/p5js`, `ui-styling` |
| Shader | indikasi kanvas 11/20; belum terverifikasi | 0–12 KB (raw) | `threejs-scene`, `creative/p5js` |

---

## 4. Enam arah baru bernama

Semua enam adalah **kandidat arah** (penilaian tiga terkuat ada di §7). Semua beda dari K1 (gelap, 3D topologi), K2 (terang, 5 bab scroll), K3 (terang, patch-panel drag), dan dari 5 arah lama (`riset-desain.md`: Editorial Ivory, Cinematic Charcoal, Swiss Atelier, Kinetic Poster, Technical Terminal). Font yang saya sebut diambil dari daftar **OFL terverifikasi 2026-12-22** di `riset-desain.md` §4 (Fraunces, Instrument Serif, Cormorant Garamond, Playfair Display, Libre Baskerville, Inter, Manrope, JetBrains Mono, IBM Plex Mono) — selain itu saya beri tanda **belum diverifikasi**.

### R1 — **RUMAH GELAP** (darkroom: foto sebagai material)

Gelap hampir hitam (`#0B0A09`) dengan satu lampu safelight merah-jingga (`#E4572E`) — fotonya sendiri yang harus "timbul": foto profil/tangkapan layar proyek masuk lewat sapuan mask (`clip-path: inset`) 0,9 dtk saat terlihat, duotone redup → warna penuh saat hover, butir film tipis di atas foto. Tipografi: **Playfair Display** 700 (judul, italic untuk keterangan) + **Manrope** (isi) + **JetBrains Mono** (tanggal seperti "EXPOSURE 2026-12-28"). Gerak: foto berparallax ringan (0,15), tidak ada 3D, tidak ada pin. **Ditolak:** WebGL, kursor kustom, marquee, preloader, pin scroll. *Karena* K1 gelap tapi dingin dan 3D; ini gelap dan **panas, fotografis, statis** — "mewah" dari bahan, bukan dari gerak.

### R2 — **LEMBAR CETAK** (riso: dua tinta, blend mode multiply)

Terang kertas (`#F4F0E6`), dua tinta cetak — biru riso (`#1D4ED8`) dan merah bara (`#E03C31`) — bertumpuk `mix-blend-mode: multiply`; huruf sangat besar **Manrope 800** (judul, uppercase rapat) di atas halftone; **JetBrains Mono** untuk label; foto (kalau ada) di-duotone dua tinta yang sama. Gerak: misregistrasi (offset 4–6 px) bergeser halus saat scroll lewat `animation-timeline: view()`, tinta "menyerap" pada hover (warna blok berubah 180 ms) — tanpa pin, tanpa library. **Ditolak:** gelap, 3D, grain, kursor kustom, preloader. *Karena* K1/K2/K3 tidak ada yang memakai **blend mode dan kertas** sebagai bahannya; ini juga memberi arah desain paling ringan (CSS murni).

### R3 — **INDEKS TERBUKA** (katalog: proyek sebagai indeks yang hidup)

Terang hampir putih (`#FAFAF8`), **tanpa display face**: semuanya **Inter** 400/500 kecil-rapi + **IBM Plex Mono** untuk kolom tanggal/status — keputusan radikal: "tidak ada poster, yang ada daftar". Halaman beranda = daftar proyek & sertifikat yang bisa disaring (`chip`), hover baris memunculkan thumbnail di kolom kanan (hanya `pointer:fine`), pindah halaman pakai **view transitions native** 300 ms. Gerak hanya: hover 150 ms, reveal 250 ms (baris bergeser 6 px), tidak ada animasi scroll, tidak ada pin. **Ditolak:** scroll storytelling, 3D, grain, kursor kustom, preloader, animasi masuk berlebihan. *Karena* tiga kandidat K1–K3 semuanya punya "pertunjukan"; ini **anti-teater** — tercepat dibaca HRD (semua di lipatan), paling aksesibel, dan tetap mahal lewat grid dan spasi (grammar `gallery/catalog`).

### R4 — **TERANG CAIR** (shader: satu medan, bukan node)

Latar terang gading (`#F6F4EE`) dengan **satu kanvas penuh** berisi medan shader — gradien tinta yang mengalir lambat (2 warna: hijau-teal `#1F6F6B`, amber `#D79A3C`) —, tanpa objek, tanpa partikel, tanpa node; scroll mengubah satu `uniform` (`uProgress`), pointer mengubah gradien 2–4 px. Teks di atasnya: **Manrope 800** untuk judul (bukan di dalam kanvas) + **JetBrains Mono** untuk label teknis. Fallback: gradien CSS statis sebagai latar, kanvas dimatikan di layar < 768 px atau reduced-motion. **Ditolak:** 3D mesh, partikel, teks di dalam kanvas, kursor kustom, shader di ponsel. *Karena* ini menjawab "3D/WebGL art direction bukan sekadar node": teknis (cocok untuk profil jaringan yang menulis kode), tapi satu kanvas saja — bukan dunia.

### R5 — **SIARAN SUARA** (audio: pita dan gelombang)

Gelap arang hangat (`#131210`), amber (`#E0A458`) — radio: setiap bab punya **pita gelombang** (canvas 2D/SVG) yang digambar dari osilator nyata, bukan berkas audio; suara baru menyala setelah klik pertama ("Nyalakan suara", selalu ada tombol mute); scroll menggerakkan kepala pita dan nomor bab. Tipografi **Instrument Serif** (judul, italic) + **Inter** (isi) + **JetBrains Mono** (frekuensi/bab). Satu *signature move*: pita yang bisa diklik untuk melompat bab (tombol, bukan drag). **Ditolak:** autoplay audio, video, 3D, pin lebih dari satu layar, kursor kustom. *Karena* ini memperkenalkan dimensi yang tidak ada di K1–K3 (bunyi) tanpa memintanya sebagai syarat — dan tetap bisa dinikmati tanpa suara.

### R6 — **POTONGAN RITMIS** (cutlist: 12–16 potongan cepat)

Terang-abu (`#EDEAE4`) dan hitam, **Cormorant Garamond** 600 (judul raksasa, kapital) + **Inter** — "gerak" bergaya potongan trailer: 12–16 **potongan** pendek bergantian gambar penuh dan bidang huruf, masing-masing setinggi 60–90 vh, sehingga scroll terasa "potong … potong … potong" (grammar `rhythmic cutlist`, device `flow`+`reveal`+`kinetic`, **tanpa pin**). Tiap potongan punya satu `animation-timeline: view()` untuk tipe plus satu angka/satuan; `scroll-snap` hanya di potongan penanda. **Ditolak:** marquee, 3D, blok warna pekat (ala Kinetic Poster lama), scroll-jacking, pin panjang. *Karena* K2 menahan satu cerita lima bab; ini **ritme cepat tanpa tahanan** — untuk pembaca 10–30 dtk.

### Perbandingan enam arah

| Arah | Terang/gelap | Font (OFL) | Material | Gerak utama | Ditolak | Risiko utama |
|---|---|---|---|---|---|---|
| R1 RUMAH GELAP | gelap | Playfair + Manrope + JBM | foto duotone, grain, mask reveal | reveal mask 0,9 s, hover duotone | 3D, kursor, marquee, pin | butuh foto bagus; berat gambar |
| R2 LEMBAR CETAK | terang | Manrope 800 + JBM | kertas, 2 tinta, blend multiply, halftone | misregistrasi scroll-driven, hover tinta | gelap, 3D, grain | blend mode harus diuji kontras di ponsel |
| R3 INDEKS TERBUKA | terang | Inter + IBM Plex Mono | grid, teks, thumbnail hover | hover 150 ms; view transitions 300 ms | semua teater scroll | bisa terasa "biasa" tanpa disiplin grid |
| R4 TERANG CAIR | terang | Manrope 800 + JBM | 1 kanvas shader (gradien cair) | scroll→uniform, pointer 2–4 px | mesh, partikel, teks di kanvas | GPU/baterai; fallback wajib |
| R5 SIARAN SUARA | gelap | Instrument Serif + Inter + JBM | pita gelombang kanvas, suara | scroll→kepala pita; suara setelah klik | autoplay, video, 3D | audio = aksesibilitas + izin |
| R6 POTONGAN RITMIS | terang | Cormorant 600 + Inter | bidang huruf + gambar, potongan | cutlist scroll-driven, snap | marquee, 3D, pin | ritme bisa terasa gelisah di 390 px |

**Bedanya dari K1/K2/K3:** K1 = gelap + 3D topologi + pin + tiga font yang sama dengan situs sekarang (Fraunces/Inter/IBM Plex Mono). K2 = terang editorial + lima bab pinned + SplitText. K3 = terang alat + drag-snap + preloader + kursor label. Enam arah di atas **tidak mengulang satu pun dari tiga itu**: R1 fotografi (bukan 3D/topologi), R2 cetak + blend (bukan fotografi/editorial), R3 katalog tanpa teater, R4 shader (bukan node), R5 audio, R6 ritme potong (bukan lima bab satu cerita). Nama arah lama (Kinetic Poster, Editorial Ivory, Swiss Atelier, dll.) juga tidak dipakai ulang.

---

## 5. Risiko jujur

### 5.1 Yang bikin lambat atau rusak di ponsel

| Bukti terukur (2026-12-28) | Angka | Pelajaran |
|---|---|---|
| Berat ponsel naik >50% vs desktop | monogrid 3.236 → **11.742 KB** (197 req); henryheffernan 7.810 → 11.884; grillitype 3.051 → 6.617; are.na 7.956 → 13.850; readymag 34.234 → 57.632; jhey 91 → 266 | srcset/video/kanvas versi ponsel bisa lebih berat — **uji 390 px, bukan hanya desktop** |
| Scroll virtual (`scrollHeight` = viewport) | 10 dari 29 di desktop: unseen, merci-michel, lusion, obys, studiofreight, denniss, henryheffernan, jhey, mengto, bang-olufsen | merusak PageDown/keyboard, find-in-page, tautan `#anchor`, restore posisi tombol Back, zoom; **jangan** tanpa alasan kuat |
| Kanvas tetap dimuat di 390 px | lusion 3, basement 2, henryheffernan 2, unseen 1, utsubo 1, monogrid 1, minhpham 1, mengto 1, jhey 1 | canvas harus boleh mati di ponsel; obys membuktikan bisa (2.892 → 760 KB, 0 canvas) |
| Animasi infinite | basement 37, are.na 41, pangrampangram 25, monogrid 10, lusion 6, jhey 5 | baterai & WCAG 2.2.2 (konten bergerak >5 dtk harus bisa dijeda) |
| Video banyak | apple 26 (22 loop), cuberto 11, darkroom 7, minhpham 3, vanmoof 2 | poster + `preload="none"`; jangan autoplay bersuara (cuberto 1 autoplay) |
| `load` lama di headless | unseen 13,0 dtk; bang-olufsen 9,4; readymag 7,6; monogrid 7,0; vanmoof 6,9 | indikasi, bukan angka pengguna — tapi korelasi dengan byte besar |
| Font banyak | teenage 20 `@font-face`, studiofreight 60 (CSS menyebut 210), apple 63, basement 15 | bundel ≤3 family (OFL) untuk situs kita; `font-display: swap` |
| Origin luar | nothing.tech 26 origin / 158 req; readymag 27; pangrampangram 13; bang-olufsen 12; teenage 9 (termasuk googleads) | tracker pihak ketiga = bobot + privasi; kita: 0 perlu |

### 5.2 Yang bikin aksesibilitas turun

- **Tidak ada `prefers-reduced-motion`** di 8 dari 20 situs (unseen, lusion, obys, denniss, olivierlarose, henryheffernan, bang-olufsen, polestar) dan 14 dari 29 — termasuk yang paling banyak animasinya. Yang punya pun jumlah aturannya kecil (cuberto 2, jhey 2, minhpham 1, teenage 1, leica 1).
- **Judul tidak di `<h1>`**: 3 dari 20 tidak punya `<h1>` terukur (obys, henryheffernan, teenage) + 5 di luar 20 (klim, grillitype, vanmoof, readymag, merci-michel); `h1` unseen = "Home" 28 px; `h1` mengto 24 px; `h1` bang-olufsen 24 px; `h1` polestar 30 px ("Select your region"). Judul besar ada di kanvas/SVG → tidak terbaca pembaca layar.
- **Teks tidak ada di DOM** (`innerText` saat 4,5 dtk, JS hidup): utsubo **27** karakter, mengto 116, merci-michel 130, studiofreight 119, polestar 495 — bandingkan olivierlarose 8.114, cuberto 9.226, apple 21.619. Artinya judul/isi ada di kanvas atau gambar → tidak terbaca pembaca layar, dan kalau JS gagal dimuat isi itu tidak muncul. (Uji "tanpa JS" belum diulang di r2 — angka no-JS lama ada di `riset-interaktif.md` §2.)
- **Kursor**: `cursor:none` global (mengto 1 aturan; apple 4 aturan; readymag 15 elemen `cursor:none`), 44–27 elemen berkelas cursor di minhpham/grillitype. Uji pointer CDP tidak membuktikan kursor kustom bekerja → kursor sistem bisa hilang tanpa pengganti.
- **Kanvas/3D** = teks tidak terbaca AT, focus ring tak terlihat, tidak ada fallback keyboard (lusion 3 canvas, basement 3, locomotive 2, henryheffernan 2).
- **Blend mode & `backdrop-filter`** (`studiofreight` 131, `apple` 79 sebutan backdrop) bisa menurunkan kontras teks — harus dicek ≥4.5:1 di latar bertekstur. `design/ui-anti-slop` melarang glass/backdrop default.
- **Scroll virtual** (10 situs) = keyboard/AT tidak bisa lompat per layar; `scroll-snap` di 9 elemen (apple) juga bisa menjebak pengguna keyboard.
- **Video loop** 22 di apple, 11 di cuberto: konten bergerak tanpa kontrol pause (WCAG 2.2.2).

### 5.3 Risiko per pola (ringkas)

| Pola | Mobile lambat/rusak | A11y turun |
|---|---|---|
| 3D/WebGL | GPU/baterai, kanvas di 390 px (lusion 8.865 KB) | teks di kanvas tak terbaca; perlu fallback |
| Scroll pin / virtual | scroll ditahan, PageDown rusak | keyboard, find-in-page, anchor |
| Kinetic type | kata terpotong 390 px | urutan baca; `aria-hidden` untuk lapisan pecah |
| Kursor kustom | tidak ada di sentuh (tak masalah) | `cursor:none` global, fokus hilang |
| Audio | autoplay diblokir | WCAG 1.4.2; butuh kontrol |
| Blend/backdrop | jank, kompositing berlapis | kontras turun |
| Video | MB (apple 26 video) | konten bergerak tanpa pause |
| Grain/halftone | SVG filter fullscreen berat | kontras teks |
| Shader | GPU; dpr | fallback statis wajib |

---

## 6. Yang belum pasti & saran cek termurah

1. **Kursor kustom** — 0/6 uji pointer menunjukkan gerakan. Cek termurah: buka 2 situs di Chromium berjendela (bukan headless) 10 dtk, gerakkan tetikus, lihat ada elemen mengikuti atau tidak. Atau cukup baca kelas `body.no-system-cursor` (minhpham) sebagai tanda [T].
2. **Grain/noise** — tidak ada bukti yang layak; `feTurbulence` yang ditemukan = daftar tag SVG library. Cek termurah: grep nama berkas jaringan untuk `noise|grain|.png` saat load (CDP `Network.requestWillBeSent`) di 3 situs (darkroom, unseen, cuberto).
3. **Arti `noise` di JS unseen/lusion/locomotive** — kemungkinan GLSL noise; cek dengan membaca 20 baris di sekitar kemunculan (butuh unduhan JS).
4. **Video/ media di bawah lipatan** — pengukuran berhenti 4,5 dtk tanpa scroll; angka total situs bisa lebih besar. Cek termurah: satu kali scroll ke bawah (atau `window.scrollTo(0, document.body.scrollHeight)`), catat ulang bytes.
5. **Diperlukan apa untuk "reduced motion" lolos** — tidak diukur perilaku (hanya keberadaan aturan). Cek: Chromium dengan `Emulation.setEmulatedMedia({features:[{name:'prefers-reduced-motion',value:'reduce'}]})` lalu bandingkan `getAnimations()` sebelum/sesudah.
6. **LCP / CLS / kontras** — tidak diukur di r2 (di luar lingkup); cek nanti di mockup `rupa` dengan Lighthouse atau `performance.getEntriesByType('largest-contentful-paint')`.

---

## 7. Ringkasan 10 baris untuk direktur

1. Saya mengukur **29 situs baru** (semua belum ada di riset-interaktif/riset-desain), 17 dari 29 lebih dari 3 MB; median 20 situs acuan **2.992 KB**, rata-rata 4.084 KB — dan tiga yang paling terasa mahal justru **108 KB (darkroom), 66 KB (olivierlarose), 91 KB (jhey)** [T, 2026-12-28].
2. Yang membuat mahal: font display kustom/berlisensi (18/20), h1 70–192 px, grid 12 kolom (5 situs) + 20–83 container grid, `mix-blend-mode` (studiofreight 131, are.na 15, grillitype 12 elemen), dan scroll-driven CSS `animation-timeline` (9 dari 29) — **bukan library**.
3. Bahaya ponsel nomor satu bukan byte: **10 dari 29** punya scroll virtual (tinggi dokumen = viewport) dan **6 situs naik >50%** di 390 px (monogrid 3.236 → 11.742 KB, 197 req).
4. Aksesibilitas: 8 dari 20 tanpa `prefers-reduced-motion`; 3 dari 20 tanpa `<h1>`; teks tidak ada di DOM di utsubo (27 karakter), mengto (116), bang-olufsen (3.097); uji pointer saya tidak membuktikan kursor kustom bekerja (0/6).
5. **Tiga arah terkuat: LEMBAR CETAK (R2) — cetak riso terang, dua tinta + `multiply`, huruf Manrope 800, misregistrasi scroll-driven, 0 library.**
6. **Alasan R2:** satu-satunya yang memakai **blend mode + kertas** sebagai material (tidak ada di K1/K2/K3 dan 5 arah lama), paling ringan dibangun (CSS murni), paling beda dari K1 yang gelap-3D.
7. **RUMAH GELAP (R1) — fotografi duotone + grain + mask reveal, Playfair Display + Manrope, tanpa 3D/pin/kursor.** Alasan: memakai kebebasan "boleh foto" yang belum pernah dipakai K1/K2/K3, tetap gelap tapi hangat dan *statis*.
8. **INDEKS TERBUKA (R3) — katalog Inter + IBM Plex Mono, hover thumbnail, view transitions 300 ms, tanpa animasi scroll.** Alasan: paling cepat dibaca HRD (10–30 dtk), paling aksesibel, sengaja anti-teater — penyeimbang yang tidak dimiliki tiga kandidat sebelumnya.
9. Cadangan: R4 TERANG CAIR (satu kanvas shader, 1 uniform, fallback CSS) untuk kesan "teknis 2026"; R5 SIARAN SUARA dan R6 POTONGAN RITMIS saya taruh paling akhir karena risiko audio/ritme di ponsel.
10. Saran untuk `rupa`: mulai dari R2 + R1 tentang satu sistem token (dua kandidat harus berbagi header/footer/error), dan wajib memenuhi: 0 scroll virtual, 1 kanvas maksimum (matikan di 390 px), ≤3 font OFL, `prefers-reduced-motion` di semua animasi, uji 390 px tanpa overflow. Detail pola + skill per pola di §3; angka mentah di workspace `t_63f204bb`.
