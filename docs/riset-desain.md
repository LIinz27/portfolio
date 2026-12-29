# Riset Desain — Rasa Premium Beranimasi untuk Portofolio Dasril

| | |
|---|---|
| Penulis | nara (kartu kanban `t_0b8ae991`) |
| Tanggal akses semua sumber | **2026-12-22** |
| Subjek | situs portofolio Muhammad Dasril Asdar — teknisi jaringan & infra, juga menulis kode; bilingual ID/EN; situs statis di homelab; **tanpa foto** |
| Status dokumen | riset & bahan keputusan. Bukan desain, bukan kode. |
| Alat ukur | Chromium headless lewat browser tool di VM otak; viewport 1440×900 (desktop), 390×844 (mobile, deviceScaleFactor 2); JS dimatikan untuk uji "tanpa JS"; `getComputedStyle`, `document.getAnimations()`, `performance.getEntriesByType('resource')`, `document.fonts` |

Kode baca: **terverifikasi** = dibaca langsung dari halaman yang terbuka di browser (hasil ada di log mentah `probe.jsonl` / `deep.jsonl` di workspace kerja kartu ini); **klaim pihak lain** = ditulis pihak lain (galeri/Dokle/pemilik situs), tidak saya ukur sendiri; **dugaan** = penalaran saya.

---

## 0. Ringkasan untuk Sir

**TEMUAN:** dari 21 situs yang benar-benar dibuka (semua hidup pada 2026-12-22), rasa "mewah" paling sering datang dari tiga kombinasi yang sama: (1) tipografi display besar + satu aksen serif, (2) bidang kosong luas dengan latar gading atau arang, (3) gerak lambat satu arah (reveal sekali jalan, 0.6–1.2 s, tanpa bounce). Animasi yang paling banyak muncul di situs berat (GSAP/Lenis/WebGL) justru yang **paling sulit ditiru** di situs statis 250 KB — tapi tujuh animasi paling sering terlihat hanya butuh CSS + JS vanilla.

**Rekomendasi saya (dugaan berbasis bukti di bawah):** pilih salah satu dari tiga arah di §5 — *Editorial Ivory* (serif gading), *Blueprint Charcoal* (arang + mono + diagram SVG), atau *Swiss Atelier* (kertas + grid + status bar). Ketiganya bisa dijalankan **tanpa library** dan **tetap terbaca dengan JS mati**.

---

## 1. Metode, dan apa yang tidak bisa saya pastikan

**Yang diukur per situs (semua 2026-12-22):** judul halaman; font yang benar-benar dipakai (tally `getComputedStyle` per elemen terlihat + `document.fonts`); warna latar `body`/`html`; jumlah request & byte transfer (`transferSize`); daftar script/stylesheet yang memuat `gsap|three|lenis|barba|framer|motion|…`; keberadaan objek global (`gsap`, `Lenis`, `ScrollTrigger`, `SplitText`, `THREE`, `motion`); jumlah `<canvas>`, `<video>`, `<svg>`, elemen `position: sticky`, elemen dengan `clip-path`/`mask`, `mix-blend-mode`, `blur`; nama `@keyframes` & `Web Animations` yang aktif; satu screenshot 1440×900; lebar dokumen di 390 px (deteksi overflow horizontal); panjang teks & `<h1>` dengan **JavaScript dimatikan**.

**Yang TIDAK bisa saya buktikan dari luar:**

- Saya menilai animasi dari **jejaknya** (library yang termuat, keyframe, canvas, clip-path, kelas DOM) + satu frame diam. Saya tidak merekam video scroll per situs. Jadi "animasi yang terlihat" di §2 = **jejak yang terukur**, bukan klaim "saya lihat matahari terbit".
- Apakah situs itu *terasa* mewah bagi Sir — itu penilaian, bukan ukuran. Yang saya sajikan: ciri yang bisa diperiksa (font, palet, ruang, detail) + skor yang saya beri dasarnya.
- Screenshot beberapa situs tertangkap **saat animasi/loader berjalan** (Maria Vasilyeva, Huy Phan, Ilnaz Khasanshin, Brittany Chiang, Paco Coursey). Saya sebut di catatan per situs; hasilnya tetap saya pakai sebagai bukti, tetapi bukan tampilan akhirnya.

**Galeri yang bisa dipakai vs yang menolak** (semua dicoba 2026-12-22):

| Sumber | Hasil |
|---|---|
| `minimal.gallery` (tag portfolio, personal, programming, animation, editorial, magazine) | **bisa** — sumber 15 dari 21 referensi |
| `dokle.design/awards` | **bisa** — sumber Huy Phan, Maria Vasilyeva, Extrafazant (tiga pemenang Awwwards SOTD Okt–Nov 2026, klaim Dokle) |
| `onepagelove.com/inspiration/portfolio` | **bisa dibuka** (3.809 contoh), kartu situsnya tidak terjangkau tautannya dari DOM → dipakai hanya untuk cek daftar gaya |
| `godly.website` | **dialihkan** ke `recent.design` (feed harian) — itu sekarang alamatnya |
| `awwwards.com/websites/portfolio/` | **ditolak**: HTTP 403 "Forbidden" di browser headless |
| `land-book.com/websites/portfolio` | **ditolak**: challenge Cloudflare "Just a moment…" |
| `dribbble.com` (shot "luxury portfolio") | tidak saya gunakan: tidak bisa dibuka tanpa login/anti-bot |
| `mobbin.com` | tidak saya gunakan: butuh akun |

**Kandidat yang gagal saya ukur** (halaman terbuka tapi screenshot/DOM timeout, atau koneksi browser putus): marioalcala.com, gaspardcourrier.com, leslie.world, stephenbarkan.com, grids03.obys.agency, gianlucaboccia.me, mareksevcik.com, jay.tel, doc.cc, backofthehouse.com, ajournalon.co, leerob.io. **Tidak ada satu pun klaim tentang situs-situs itu di dokumen ini.**

---

## 2. Referensi terverifikasi, dikelompokkan 5 arah

Semua baris: **halaman dibuka di browser 2026-12-22, masih hidup**. "Byte" = `transferSize` resource yang tercatat saat muat pertama (bukan ukuran total situs). "Teks tanpa JS" = jumlah karakter `innerText` dengan JavaScript dimatikan.

### Arah A — **Editorial Ivory**
*(kertas gading, serif display besar, satu aksen warna; gerak lambat satu arah)*

| # | Situs | URL | Font terukur | Latar | Bobot / lib |
|---|---|---|---|---|---|
| A1 | Frank Bach — Design & code | https://francoisbach.com/ | PP Neue Montreal (PPNM 500/600), PP Neue Bit (PPNB 700), Mondwest (pixel) | `#FAFAFA` + krem `#EFECE6` | 758 KB, 32 res; **GSAP + ScrollTrigger + SplitText + Lenis** (global); Webflow |
| A2 | Extrafazant (studio Tilburg) | https://www.extrafazant.nl/ | Helvetica Now Subset + "Serrif Subset" (serif pengganti 1 kata) | `#F4F4F4` | 588 KB, 55 res; **GSAP + Lenis + Barba + SplitText**; 7 video |
| A3 | Maria Vasilyeva | https://www.mariavasilyeva.com/ | `synt`, `feat`, `suo` (font kustom pemilik) | `#131313` (gelap) | 1,09 MB, 26 res; **tanpa library terdeteksi**; 5 canvas, 24 svg |
| A4 | Julie Richoz (desainer produk) | https://julierichoz.com/ | ABC Schengen A Light (11,4 px, uppercase) | `#FFFFFF` | 389 KB, 30 res; Next; **69 svg** |

**Kenapa terasa mewah (terverifikasi):**

- **A1 Frank Bach** — screenshot: hero "Shaping vision. / Building with **purpose.**" di atas orb sian ber-grain (blur/noise), kata `purpose.` diganti serif sementara sisa headline grotesk; seksi bawah `#EFECE6` dengan batas bergelombang. Detail: 4 sticky, 39 `clip-path`, 60 `filter: blur`, 12 canvas, keyframe `hero-drift-back`, `hero-drift-front`, `hero-btn-in`, `logo-arc`, `livecam-pulse`, `spin`; kelas `logo_marquee`, `nav_menu_word`. `h1` di 390 px tersusun **per huruf** (`p\u006e\u0072…` → split-text per karakter). Teks tanpa JS: 4.254 karakter (terbaca).
- **A2 Extrafazant** — headline 144 px: kata biasa Helvetica Now 700, kata "BEWEGING" (gerak) diganti serif tipis — *swap font per kata*; kelas DOM `custom-cursor`, `cursor-marquee-css`, `text-reveal`, `draw-line`, `transition-css`; keyframe `translateXCursor`. Teks tanpa JS 1.008 karakter; `h1` tetap tampil ("BRENGT JE MERK IN BEWEGING").
- **A3 Maria Vasilyeva** — layar masuknya sendiri objek desain: tiga pita teks serif kapital (`LOADING THE PLAYLIST / IT MIGHT TAKE SOME TIME / FINDING THE RIGHT TUNE / BE READY TO HIT PLAY / ENJOY THE EXPERIENCE`) dipotong 6 garis rambut, plus penghitung `▶ 1%` yang **maju saat di-scroll**; setelahnya daftar proyek `PHANTOM(2024)`, `SIERRA(2025)`… (klaim Dokle 2026-10-10: SOTD Awwwards 9 Okt 2026, skor 7.28 — *klaim pihak lain*). 5 canvas = distorsi gambar.
- **A4 Julie Richoz** — katalog produk: grid gambar, teks 11 px kapital, murni tipografi; 69 svg, keyframe `menuShine`. Bukti "luxe" lewat kekangan, bukan hiasan.

**Animasi khas arah ini:** split-text/SplitText per huruf (butuh library di A1/A2; vanilla memungkinkan untuk kata saja), mask/clip reveal, hairline rule yang menggambar, font-swap per kata, marquee teks, scroll-driven preloader. **Risiko:** A1/A2 memakai font komersial (Pangram Pangram, Helvetica Now) — **tidak boleh dibundel**; A1 758 KB + 12 canvas; A3 tanpa JS hanya 205 karakter dan preloadernya menutup konten; A4 butuh foto produk dan huruf 11 px buruk untuk paragraf. Di 390 px keempatnya **tidak overflow** (`scrollWidth = 390`).

**Skor (1–5, 5 terbaik):** tanpa-foto **4** · angka CV terbaca **4** · kekuatan animasi **5** · ringan **3** · aman di 390px **4**.

---

### Arah B — **Cinematic Charcoal**
*(arang hampir hitam, tipografi tanpa serif yang sangat besar, gerak pelan, glow)*

| # | Situs | URL | Font terukur | Latar | Bobot / lib |
|---|---|---|---|---|---|
| B1 | Kevin Hipke (Design Director, London) | https://kevinhipke.com/ | Söhne (`soehne-web` 400/900) | `#0A0A09` | **2,09 MB**, 20 res; jQuery; 1 video |
| B2 | Ilnaz Khasanshin | https://ntch.design/ | `condensed` (font kustom) | `#000000` | 835 KB, 33 res; Next; 3 canvas |
| B3 | Ryodgie Barnatia | https://ryodgie.com/ | DM Sans (1 keluarga) | `#0B0B0B` | **65,6 KB, 5 request**; Astro |
| B4 | Gleb Kuznetsov | https://glebich.com/ | Inter + Inter Tight | `#FFFFFF` (terang, tapi bahasa geraknya sinematik) | 1,43 MB, 54 res; Next; **37 video**, 35 clip, 2 canvas |

**Kenapa terasa mewah (terverifikasi):**

- **B1** — screenshot: `KEVIN` menempel tepi kiri, `HIPKE` menempel tepi kanan, nav kapsul kecil di tengah, satu panel besar berbingkai garis tipis yang kosong. Keyframe `archiveTileEnter`; kelas `preloader_graphic`, `cursor_label`, `landing_pill_reveal`, `landing_orbit_reveal`; 31 transisi. **Risiko terukur:** di 390 px lebar dokumen 1.298 px → **tidak responsif** untuk HP; preloader menutup layar; 2 MB.
- **B2** — hitam tulus `#000`, tipografi *condensed* 384 elemen, keyframe `ntch-shake`, 4 clip-path, 3 canvas (kemungkinan efek kanvas di hero). Screenshot tertangkap hitam pekat (gerbang masuk animasi) — jadi *belum saya lihat tampilan akhirnya*.
- **B3** — bukti bahwa arang + gerak tidak harus berat: **5 request, 65,6 KB**, keyframe `rise-in` dipakai berulang, kelas `work reveal`, `cap-line`, `tagline`; teks tanpa JS 2.990 karakter; 390 px aman.
- **B4** — putih bersih tapi sinematik: hero gradasi hangat dengan orb/pil bercahaya, 37 video, 35 clip-path, keyframe `reelIn/reelOut/barIn/lineUp`, preloader `SiteLoader__orb/ring`. Teks tanpa JS 2.888. Berat.

**Animasi khas:** staggered rise per baris, reveal opacity, preloader, parallax/clip, video loop, kursor label. **Cocok untuk Dasril?** Setengah: B3 dan B2 bisa jadi dasar (teks mono/kondens, arang), tapi B1/B4 melanggar target 250 KB dan butuh video/foto yang Dasril tidak punya.

**Skor:** tanpa-foto **3** · angka CV **4** · kekuatan animasi **5** · ringan **2** · 390px **2** (B1 dan B4 bermasalah; B3 lulus).

---

### Arah C — **Swiss Atelier (kertas & grid)**
*(kertas netral, grotesk + mono, garis rambut, status bar teknis, ruang kosong disiplin)*

| # | Situs | URL | Font terukur | Latar | Bobot / lib |
|---|---|---|---|---|---|
| C1 | Vincent Wagner — Hardware Operations | https://hardwareoperations.com/ | **Geist Mono** + GT Pressura Extended | `#E4E2DE` (gading hangat) | 506 KB, 27 res; React; 1 video; keyframe `fade-in`, `fade-up`, `scroll`, `preloader-spin` |
| C2 | Chris Halaska | https://chrishalaska.com/ | **Geist** + Suisse Intl | `#FFFFFF` | 334 KB, 19 res; Next; 6 canvas; keyframe `sheet-in`, `chip-in` |
| C3 | Yihui Hu | https://www.yihui.work/ | SuisseIntl | `#EEEEEE` | 327 KB, 15 res; tanpa lib; keyframe `toss-0..2`, `header-animation` |
| C4 | Noteworthy Studio | https://noteworthy.studio/ | Inter 500 | kertas hangat `lab(98.27…)` ≈ `#FAFAF9` | 276 KB, 12 res; Next |

**Kenapa terasa mewah (terverifikasi):**

- **C1** — screenshot: bilah status kecil monospaced dua baris "● Available for new projects / ● Online" (titik hijau), link `→ vincent@hardwareoperations.com` di kanan, lalu kanvas besar hasil render 3D mekanik di atas gading `#E4E2DE`. Kelas `marquee`. **Tapi:** teks tanpa JS = **0 karakter** (SPA React) — konten hilang total tanpa JS.
- **C2** — screenshot: satu kolom 560 px di tengah putih, avatar bulat kecil, nama 30 px, paragraf, 3 tombol, baris tiga **angka counter** (0+ / 0+ / $0+ saat tertangkap — indikasi animasi counter belum selesai), divider rambut, grid "Ventures" 3 kolom. Teks tanpa JS 1.913. Butuh satu foto (avatar); tanpa itu ganti monogram.
- **C3** — pita horizontal panel-panel `are.na` di atas `#EEEEEE` (iframes); sangat tipografis, tanpa animasi agresif; teks tanpa JS 0 (isi di iframe).
- **C4** — Inter 500, 12 request, hampir tanpa hiasan; teks tanpa JS 81 karakter (kosong tanpa JS).

**Animasi khas:** fade/rise ringan, `fade-up` per elemen, counter, sticky, hairline & border draw, shimmer/pulse (C2: `chip-in`, `sheet-in`), marquee lambat. **Cocok untuk Dasril?** Ini arah paling dekat dengan "teknisi jaringan yang rapi": mono untuk label/IP/sertifikat, grotesk untuk isi, gading untuk mahal. Tapi C1/C3/C4 **tidak terbaca tanpa JS** — buat Dasril animasi harus lapisan, bukan syarat konten.

**Skor:** tanpa-foto **5** · angka CV **5** · kekuatan animasi **3** · ringan **5** · 390px **5**.

---

### Arah D — **Kinetic Poster**
*(tipografi raksasa sebagai gambar, satu warna blok, marquee, potong tepi)*

| # | Situs | URL | Font terukur | Latar | Bobot / lib |
|---|---|---|---|---|---|
| D1 | Flayks — Art Director | https://flayks.com/ | Nohemi + **Mango Grotesque 700** (518 px di desktop, 152 px di 390) | `#00381C` (hijau tua) + coral `#FF8370` | 165 KB, 38 res; Astro; 11 video, 21 svg; keyframe `jump-cut`, `flip-360`, `pulse`, `turnaround`; kelas `split-word`, `line-1..4` |
| D2 | Petrillo.studio | https://petrillo.studio/ | Clash Grotesk 400/700 + Suisse Intl + Suisse Intl Mono | `#FF0000` + hitam | 779 KB, 32 res; 35 svg; 26 clip; 13 video; keyframe `marquee`, `marquee-y`, `dn-bob`, `tamberHeroIntro` |
| D3 | Ben Elwyn | https://www.elwyn.co/ | `haptik` + `orbit` | `#FFFFFF` + biru `#0000FF` | 830 KB, 59 res; Next + `motion`; 1 canvas; 8 sticky; keyframe `spin`, `pulse`, `shimmer` |
| D4 | 108 Supply | https://108.supply/ | Diatype + Geist Mono | `#000000` | 790 KB, 74 res; Astro + `motion`; **102 svg**, 38 video, 31 clip; keyframe `rv-settle`, `sp-word` |

**Kenapa terasa mewah (terverifikasi):**

- **D1** — screenshot: "ART / DIR / –ECTOR" setinggi 518 px, huruf coral di hijau tua, ruang kosong besar sebagai bahan; kernel keterbacaan karena teksnya tetap teks nyata: **tanpa JS 6.652 karakter**. `h1` di 390 px masih 152 px dan **tidak overflow**.
- **D2** — merah penuh, grid titik, teks raksasa "10 / 32 / DEC / SEP / 22 / 16" di empat sudut, orb jam hitam di tengah; kelas `tk-line`, `rl-lines`, `lp-hero-word`, `lp-reveal`; marquee berjalan.
- **D3** — header biru elektrik, kanvas bergaris emboss dengan distorsi cairan (canvas 1, kemungkinan shader), 8 sticky bersambung.
- **D4** — etalase template: 102 svg, 38 video, `rv-settle` (reveal settle), `sp-word` (split per kata); teks tanpa JS 7.359.

**Animasi khas:** split-text per kata + baris, marquee, clip/mask, warna blok, video loop, sticky section. **Cocok untuk Dasril?** Sebagian: satu kata display raksasa (nama "DASRIL") + mono untuk angka = mewah tanpa foto, dan **D1 lulus berat (165 KB) + tetap terbaca tanpa JS**. Tapi bahasa poster cenderung *art-directed*; untuk lamaran kerja jaringan/infra, warna blok penuh (merah) bisa terasa pameran, bukan portofolio teknis.

**Skor:** tanpa-foto **4** · angka CV **3** · kekuatan animasi **5** · ringan **4** · 390px **4** (D1 lulus; D2/D3 lebih rapuh).

---

### Arah E — **Technical Terminal / dev-mono**
*(hampir tanpa dekorasi; mono sebagai identitas; jam, status, indeks; animasi halus)*

| # | Situs | URL | Font terukur | Latar | Bobot / lib |
|---|---|---|---|---|---|
| E1 | Aitor Murillo (front-end, Barcelona) | https://aitormurillo.com/ | **Geist Mono** (satu-satunya font) | `#000000` | 199 KB, 30 res; Nuxt; 3 canvas; 10 clip; keyframe `stagger-rise` |
| E2 | Mathias Adolfsson | https://mathiasadolfsson.dev/ | Inter | `#080808` | **5,54 MB**, 43 res; Nuxt; 27 svg |
| E3 | Brittany Chiang | https://brittanychiang.com/ | Inter (400–700) | `#0F172A` (slate-900) | 1,36 MB, 31 res; Next; 29 svg; 31 blur; sticky 1; keyframe `wobble` |
| E4 | Rauno Freiberg | https://rauno.me/ | font `X` (kustom) | `#EDEDED` | 241 KB, 15 res; Next; keyframe `fade`, `animate`, `index_fadeFrames` |
| E5 | Paco Coursey | https://paco.me/ | Söhne + **Newsreader** (serif) + Inter | `#FFFFFF` | 318 KB, 20 res; Next; 5 clip; keyframe `enter`, `opacityIn`, `tooltipIn` |

**Kenapa terasa mewah (terverifikasi):**

- **E1** — screenshot: seluruh UI monospace kecil di tiga pita (header, panel tengah, footer), jam lokal `Tue 22 Dec 12:48 / GMT+1`, pemilih bahasa `EN ES CA`, nomor versi `EST+6`; tanpa foto, tanpa kartu, dan tetap kaya. Kelas `router-link`, `uppercase`, 3 canvas untuk latar berasap. 390 px lulus; tanpa JS 671 karakter.
- **E2** — arang `#080808`, Inter, panah-hover marquee (`group-hover:opacity-45`), animasi `fade-in-on-ready`; tapi 5,54 MB dan **tanpa JS hanya 65 karakter**.
- **E3** — klasik dua kolom: kolom kiri `lg:sticky` berisi nama + nav dengan indikator garis (`nav-indicator … group-hover:w-16`), kolom kanan scroll; keyframe `wobble` + 31 elemen blur = spotlight mengikuti kursor. Tanpa JS 4.335 karakter → lulus.
- **E4** — nyaris kosong: `+` di tengah, 12 tick sebagai indikator, kartu putih besar terpotong di tepi kanan (carousel horizontal). **Risiko terukur:** di 390 px lebar dokumen **5.598 px** → bukan situs untuk HP.
- **E5** — putih hampir kosong; memakai **Newsreader (serif)** bersama Söhne → serif sebagai aksen di antara mono/teknis; keyframe `enter`, `tooltipIn`; tanpa JS 1.297; 390 px lulus. Screenshot tertangkap sebelum fade-in selesai (teks `Paco Coursey` nyaris transparan) — jadi tampilan akhirnya tidak saya lihat.

**Animasi khas:** stagger rise per baris, ketik/reveal, jam & status hidup, spotlight kursor, indikator garis nav, hover-marquee, tooltip. **Cocok untuk Dasril?** Paling jujur dengan identitasnya: ini bahasa "terminal", dan angka CV (100+, 20–40, 97, 10 ms, 3.61) bisa tampil sebagai baris data. Tapi tanpa disiplin, arah ini jadi *developer dark theme* biasa — mewahnya datang dari tipografi & spasi, bukan dekorasi.

**Skor:** tanpa-foto **5** · angka CV **5** · kekuatan animasi **3** · ringan **4** (E2 berat) · 390px **4** (E4 gagal).

---

### Rekap skor 5 arah

| Arah | Tanpa foto | Angka CV terbaca | Kekuatan animasi | Ringan | Aman 390px | Total /25 |
|---|---|---|---|---|---|---|
| A Editorial Ivory | 4 | 4 | 5 | 3 | 4 | **20** |
| B Cinematic Charcoal | 3 | 4 | 5 | 2 | 2 | 16 |
| C Swiss Atelier | 5 | 5 | 3 | 5 | 5 | **23** |
| D Kinetic Poster | 4 | 3 | 5 | 4 | 4 | **20** |
| E Technical Terminal | 5 | 5 | 3 | 4 | 4 | **21** |

Skor ini penilaian saya (dugaan) dengan dasar angka di tabel; bukan ukuran objektif.

---

## 3. Taksonomi animasi — yang boleh dipakai, dan yang jangan

Kolom **Biaya** = usaha meniru **tanpa library** (CSS/JS vanilla, tulis sendiri). Kolom **Fallback** = perilaku saat `prefers-reduced-motion: reduce` (dan saat JS mati). Semua baris harus mengikuti aturan dasar: **konten final ada di HTML; animasi hanya menambah kelas** (`html.js`), jadi JS mati/reduced-motion = konten langsung terlihat.

### 3.1 Boleh dipakai

| Nama | Pemicu | Kedalaman | Biaya vanilla | Fallback reduced-motion | Catatan |
|---|---|---|---|---|---|
| **Fade + rise on scroll** (`translateY 12–24px` + opacity, IntersectionObserver, sekali jalan) | masuk viewport | halus | sangat rendah (~15 baris) | langsung tampil | Dipakai hampir semua 21 situs; aman untuk 390 px |
| **Staggered hero reveal** (eyebrow → h1 → sub → CTA, `transition-delay` 60–120 ms) | load | halus | sangat rendah (CSS) | delay 0 / langsung tampil | Jangan lebih dari 5 langkah |
| **Split-text reveal per kata** (`span` per kata, `translateY(100%)` di dalam `overflow:hidden`) | load / scroll | sedang | sedang (~60 baris; bungkus kata di JS) | teks utuh | Per huruf **hanya untuk h1**; di 390 px matikan (kata terpotong aneh) |
| **Mask / clip reveal** (`clip-path: inset(0 0 100% 0)`→`inset(0)`, atau `scaleY` wrapper) | scroll | sedang | rendah | langsung tampil | Jangan pakai pada blok teks panjang |
| **Hairline draw / underline grow** (`scaleX(0)`→`1`, `transform-origin:left`) | scroll / hover | halus | sangat rendah | garis langsung penuh | Ciri "mewah" paling murah; dipakai di A1, B1, E3 (`nav-indicator`) |
| **SVG stroke draw** (`stroke-dasharray` + `stroke-dashoffset` atau `pathLength`) | scroll | sedang | rendah–sedang | garis jadi (offset 0) | **Khas Dasril**: diagram topologi VM/homelab, kurva throughput |
| **Counter angka** (rAF + easing-out, 0.9–1.2 s) | scroll | halus–sedang | rendah (~30 baris) | angka final | Angka asli sudah ada di HTML; `3.61` & `10 ms` jangan dibulatkan |
| **Parallax ringan** (≤ 8% beda kecepatan, rAF + `getBoundingClientRect`) | scroll | sedang | sedang | mati (`transform:none`) | Maks 12–24 px; lebih dari itu bikin pusing |
| **Smooth anchor scroll** (`scroll-behavior:smooth` + `scroll-margin-top`) | klik tautan | halus | sangat rendah (CSS) | `auto` | Tanpa library; jangan pakai Lenis |
| **Marquee lambat** (duplikat konten `aria-hidden`, keyframe `translateX`, 30–60 s, pause saat hover/focus) | terus-menerus | halus | sangat rendah | `animation:none` | Untuk pita sertifikasi/stack; kecepatan > 60 px/s = mengganggu baca |
| **Hover magnetic / tilt** (pointer:fine, translate ±6 px / rotate ±4°) | hover | halus | rendah | tidak ada transform | Hanya di `@media (hover:hover)` |
| **Cursor follower / spotlight** (elemen + `lerp` di rAF) | pointer | sedang | sedang | jangan tampilkan | **Opsional**: JANGAN mengganti kursor asli; jangan pernah menghalangi klik (E3 `wobble`, A2 `custom-cursor`) |
| **Blur-in** (`blur(6–8px)`→0) | scroll | sedang | rendah | tanpa blur | Blur mahal di HP; maks 1–2 elemen per layar |
| **Ambient glow / aurora CSS** (`radial-gradient` besar + keyframe 20–40 s) | terus-menerus | halus | rendah (CSS) | gradient statis | Ganti orb WebGL; 1–2 blob, opacity ≤ 0.35 |
| **Sticky section / progress baca** (`position:sticky` + garis progres) | scroll | sedang | rendah | tetap sticky (tidak beranimasi) | E3 kolom sticky kiri; bukan scroll-jacking |
| **Text scramble / decoder singkat** | load / hover | sedang | rendah–sedang | teks jadi | Hanya label mono kecil; jangan headline |
| **Rotating seal / circular text** (SVG `rotate`) | terus-menerus | halus | sangat rendah | berhenti | Bintang berputar ala A1; mewah, murah |
| **Reveal via clip untuk gambar/SVG diagram** | scroll | sedang | rendah | tampil | Cocok untuk diagram homelab |

### 3.2 **JANGAN dipakai**

| Nama | Alasan |
|---|---|
| **Custom smooth scroll (Lenis/Locomotive)** | Butuh library; merusak scroll keyboard & pembaca layar; di situs 3 halaman tidak ada untungnya. Dipakai A1 & A2 — jangan ikut. |
| **Preloader layar penuh** (A3 `LOADING THE PLAYLIST`, B1 `preloader_graphic`) | Menutup konten; tanpa JS konten hilang; menambah waktu tunggu; perekrut tidak menunggu. |
| **WebGL/Three.js background** (D3, A1 canvas) | Target beranda ≤ 250 KB dan HP; GPU tidak selalu ada; tanpa fallback gambar jadi kosong. |
| **Video hero / image sequence** | Dasril tanpa foto; 7–37 `<video>` di situs referensi adalah 1–5 MB. |
| **Scroll-jacking horizontal / pinned scroll panjang** (E4, D3) | Bikin pusing; merusak navigasi keyboard; E4 meluber 5.598 px di 390 px. |
| **Parallax besar (>50 px) & scale bounce** | Gangguan baca; memicu mabuk gerak. |
| **Marquee cepat / teks berkedip / glitch berat** | Foto-sensitif; mengganggu baca; A3 memakai stutter huruf hanya untuk loader. |
| **Kursor kustom yang menggantikan kursor asli** | Menghilangkan affordance klik; di touch tidak ada. |
| **Animasi 3D flip kartu / Card tilt besar** | Klise template (persis yang Sir tolak) dan mahal di HP. |
| **Page transition (Barba)** | Situs statis 3 halaman; butuh router + prefetch; tanpa JS = putih. |

**Kedalaman keseluruhan yang saya sarankan (dugaan):** dalam satu layar maksimal **satu** animasi sedang + dua halus; durasi 0,6–1,2 s; easing `cubic-bezier(0.16, 1, 0.3, 1)`; tidak ada loop cepat.

---

## 4. Font open-license untuk dibundel lokal

Semua kandidat di bawah berlisensi **SIL Open Font License 1.1** — diverifikasi dengan mengunduh `OFL.txt` dari repo `google/fonts` (HTTP 200, 2026-12-22). Lisensi ini membolehkan bundel & embed di situs; **wajib sertakan file `OFL.txt`** di repo.

Ukuran di bawah = **byte asli file WOFF2** yang saya unduh dari `cdn.jsdelivr.net/npm/@fontsource/...` (subset *latin*; cukup untuk ID/EN tanpa aksen). Kalau memakai versi *variable*, satu file mencakup semua weight.

| Pasangan | Display serif | Sans | Mono | Total WOFF2 (var) | Total WOFF2 (static) |
|---|---|---|---|---|---|
| **F1 · Editorial tegas** | Fraunces var 400–900 — 36,4 KB | Inter var — 48,4 KB | JetBrains Mono var — 40,4 KB | **125 KB** | **61,5 KB** (Fraunces 600 18,1 + Inter 400 23,7 + JBM 400 21,2) |
| **F2 · Editorial ringan** | Instrument Serif 400 — 21,0 KB | Manrope var — 24,5 KB | IBM Plex Mono 400 — 14,6 KB | **60 KB** | **50 KB** (Manrope 500 14,3) |
| **F3 · Klasik tajam** | Cormorant Garamond 500 — 23,3 KB | Manrope 500 — 14,3 KB | IBM Plex Mono 400 — 14,6 KB | — | **52 KB** |
| **F4 · Editorial ramai** | Playfair Display var — 38,4 KB | Inter 400 — 23,7 KB | JetBrains Mono 400 — 21,2 KB | 123 KB | **68 KB** (Playfair 600 23,2) |
| **F5 · Buku & monospace** | Libre Baskerville 400 — 20,1 KB | Inter 400 — 23,7 KB | JetBrains Mono 400 — 21,2 KB | 109 KB | **64,9 KB** |

**URL sumber (unduhan resmi berlisensi):**

| Font | Repo / halaman | Lisensi |
|---|---|---|
| Fraunces | https://github.com/google/fonts/tree/main/ofl/fraunces | OFL 1.1 |
| Instrument Serif | https://github.com/google/fonts/tree/main/ofl/instrumentserif | OFL 1.1 |
| Cormorant Garamond | https://github.com/google/fonts/tree/main/ofl/cormorantgaramond | OFL 1.1 |
| Playfair Display | https://github.com/google/fonts/tree/main/ofl/playfairdisplay | OFL 1.1 |
| Libre Baskerville | https://github.com/google/fonts/tree/main/ofl/librebaskerville | OFL 1.1 |
| Inter | https://github.com/google/fonts/tree/main/ofl/inter | OFL 1.1 |
| Manrope | https://github.com/google/fonts/tree/main/ofl/manrope | OFL 1.1 |
| JetBrains Mono | https://github.com/google/fonts/tree/main/ofl/jetbrainsmono | OFL 1.1 |
| IBM Plex Mono | https://github.com/google/fonts/tree/main/ofl/ibmplexmono | OFL 1.1 (© IBM, Reserved Font Name "Plex") |

**Catatan pengalaman praktis:**

- Mengganti font situs referensi dengan pasangan di atas: A1/A2 → F1 atau F4; B1 (Söhne) → F1 sans (Inter) ; C1 (Geist Mono + GT Pressura) → **F2 atau F3** (Manrope + IBM Plex Mono) — paling dekat ke rasa teknis; E1 (Geist Mono) → IBM Plex Mono / JetBrains Mono.
- **Bundel 3 family static = ±50–68 KB** ≈ 1/4 dari budget 250 KB. Jangan bundel lebih dari 3 family; jangan bundel dua versi (var + static) sekaligus.
- `font-display: swap` + `size-adjust` di `@font-face` untuk mengurangi layout shift saat font dimuat.
- Subset latin di atas **tidak** memuat karakter di luar Latin dasar (mis. panah →, em dash —). Kalau halaman memakai simbol itu, pakai `<svg>`/kode, atau ambil subset `latin-ext` (tambah ±10–20 KB per file).
- Berkas uji yang saya unduh ada di workspace kartu (`fonts/`) — **tidak di-commit** ke repo; dokumen ini tidak mengubah aset situs.

---

## 5. Tiga arah final yang saya rekomendasikan untuk Sir pilih

**Pilihan 1 — *Editorial Ivory*** (dasar: A1 Frank Bach, A2 Extrafazant, A4 Julie Richoz, E5 Paco/A3 Maria)
Untuk mencari kerja di jaringan/infra, arah ini memberi **nama dan kalimat positioning sebagai barang mahal** — serif display besar di atas bidang gading, satu aksen hangat, mono kecil untuk label teknis (MTCNA, MikroTik, 100+ titik). Perekrut non-teknis dapat kesan "orang ini serius" dalam 2 detik; pemanggil teknis tetap menemukan istilah di label mono. Risiko di HP: h1 serif 48–64 px mudah meluber → `clamp()` + `overflow-wrap`, split-text per huruf **matikan** di bawah 640 px, dan angka CV di counter harus sudah ada sebagai teks. Animasi ciri khasnya: staggered split-text hero, mask reveal per seksi, hairline yang menggambar di bawah judul, counter angka, marquee sertifikasi 40 s. Font: **F1 (Fraunces + Inter + JetBrains Mono)** atau **F2**.

**Pilihan 2 — *Blueprint Charcoal*** (dasar: E1 Aitor Murillo, E3 Brittany Chiang, B3 Ryodgie, C1 bag. status bar)
Paling **jujur dengan identitas teknisi jaringan**: arang `#0B0B0B`–`#0F172A`, satu keluarga mono untuk label + satu grotesk untuk isi, diagram topologi SVG yang menggambar sendiri (stroke-dashoffset), jam/status hidup kecil. Perekrut teknis (lead IT/infra) membaca bahasa ini sebagai "orang lapangan", dan angka CV tampil seperti data, bukan iklan. Risiko di HP: tema gelap + glow rapuh kontrasnya (pastikan ≥ 4.5:1), kolom sticky dua-lajur harus runtuh jadi satu, spotlight kursor wajib mati di `pointer:coarse`, dan mono 12 px jangan dipakai untuk paragraf. Animasi ciri khasnya: SVG stroke draw topologi, stagger-rise per baris, counter, spotlight/glow mengikuti kursor, indikator garis nav. Font: **F2 atau F3** (Manrope + IBM Plex Mono) — monospace sebagai pahlawan.

**Pilihan 3 — *Swiss Atelier*** (dasar: C1 Hardware Operations, C2 Chris Halaska, C3 Yihui, B1 Kevin Hipke)
Arah paling **aman untuk tanpa foto**: kertas netral, grid garis rambut, satu kolom teks + panel, bilah status "● Available for new projects" ala C1, inisial monogram menggantikan avatar. Paling ringan dan paling ramah HRD — semua angka dan tautan CV ada di atas layar pertama. Risiko di HP: grid 3 kolom harus runtuh, garis rambut 1 px bisa hilang di layar padat, banyaknya ruang kosong bisa terasa "kosong" di 390 px kalau tidak ada satu elemen besar (nama/nomor). Animasi ciri khasnya: fade/rise ringan, garis yang menggambar, counter, sticky panel kiri yang berganti teks per seksi, shimmer halus. Font: **F3 (Cormorant + Manrope + IBM Plex Mono)** untuk sedikit kehangatan, atau F5 untuk rasa buku.

**Pendapat saya (dugaan, bukan ukuran):** untuk Dasril, **Pilihan 2 + Pilihan 1 sebagai lapisan** paling kuat — arang + mono untuk identitas teknis, serif hanya pada nama/headline. Kalau Sir ingin satu yang paling "memanjakan mata" tanpa risiko, Pilihan 3. Ketiganya bisa dijalankan tanpa library dan tetap terbaca dengan JS mati.

---

## 6. Bukti pendukung & berkas

- `docs/riset-desain/shots/<slug>.png` — 25 screenshot 1440×900 (semua referensi di §2 + kandidat yang sempat terukur). Yang paling mewakili untuk dikirim ke Sir: `frank-bach.png`, `hardware-operations.png`, `chris-halaska.png`, `flayks.png`, `extrafazant.png`, `petrillo.png`, `elwyn.png`, `aitor-murillo.png`, `108-supply.png`.
- Log mentah pengukuran (`probe.jsonl`: font, resource, byte, lib, anims; `deep.jsonl`: desktop, 390 px, tanpa JS) ada di workspace kartu `t_0b8ae991` di VM otak (tidak di-commit ke repo; bisa disalin bila diminta).
- Catatan kejujuran: 5 screenshot tertangkap saat transisi/loader (A3, B2, C2 counter, E3, E5) dan satu (`huy-phan.png`, huyml.co) selalu hitam karena gerbang masuk Framer yang tidak saya tembus — **saya tidak menjadikan tampilan akhir mereka sebagai klaim**.

### Daftar periksa sebelum rupa mendesain (diserahkan ke kartu redesign)

1. Pilih arah (1/2/3) dan font (F1–F5) — keputusan Sir.
2. Bundel maksimal 3 WOFF2 static (≤ 68 KB) + `OFL.txt`; 0 request ke domain luar.
3. Terapkan urutan dari §3.1 paling banyak 8 animasi; semuanya berkelas `html.js` (JS mati = konten final).
4. Uji: 390 px tanpa overflow, kontras ≥ 4.5:1, target tap ≥ 44 px, `prefers-reduced-motion` mematikan seluruh `transform/animation`, teks CV tetap lengkap tanpa JS.
5. Jangan salin: preloader, Lenis/custom smooth scroll, WebGL, video hero, scroll-jacking, cursor yang mengganti kursor.
