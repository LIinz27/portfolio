# Riset Putaran 5 — Dua Arah Baru: PETA PELAYARAN (terang) & KALIBER (gelap)

| | |
|---|---|
| Versi | v1 — 2026-12-30 (WITA) |
| Penulis | nara (kartu `t_d29e8c9e`) |
| Pembaca | direktur; `rupa` — kartu `t_ec620613` (r5-2 PETA PELAYARAN) dan `t_4a90c876` (r5-3 KALIBER) |
| Repo | `LIinz27/portfolio`, file ini `docs/riset-r5.md`, branch `r5` (dibuat dari `r4`; `main` tidak disentuh, tidak deploy) |
| Masukan | `docs/riset-r2.md`, `docs/riset-r3.md`, `docs/riset-interaktif.md` (§6, §13), `docs/riset-desain.md` §2, `docs/desain-r2.md`, `docs/desain-r3.md`, `docs/desain-r4.md`, `docs/desain-r3-plus.md`, `docs/desain-r3-sanitasi.md` |
| Data mentah | `probe_r5.py` (probe statis: HTML + CSS same-origin) + keluaran per situs — di workspace kartu, **tidak di-commit** |
| Tanggal akses semua situs | **2026-12-30** |
| Lingkup | RISET saja — tidak ada mockup, tidak ada kode situs diubah |

**Cara baca.** **[T]** = diukur langsung 2026-12-30 oleh saya dari HTML/CSS yang terbaca (probe statis). **[K]** = klaim pihak lain (disebut sumbernya). **[D]** = dugaan/penilaian saya, termasuk semua perkiraan byte dan risiko.

**Tidak ada satu pun situs referensi di dokumen ini yang dipakai di `riset-r2.md`, `riset-r3.md`, `riset-interaktif.md`, atau `riset-desain.md`** — dicek dengan `grep` nama domain keempat dokumen: 0 cocok [T].

---

## 0. Inti temuan (sebelum detail)

1. **Dua arah ini menempati dua sudut yang belum terpakai.** Dari 25 nama arah yang sudah tercatat (5 arah riset-desain, 8 kandidat riset-interaktif, 6 kandidat riset-r2, 5 kandidat riset-r3, 1 kandidat r4), **belum ada satu pun yang objeknya instrumen navigasi** (peta, kompas, jalur ukur) dan **belum ada satu pun yang objeknya mesin/gerak mekanis** (escapement, roda gigi, kaliber). Yang terdekat — `PETA LAPISAN` (keahlian sebagai lapisan OSI, 2026-12-28, tidak pernah jadi kandidat) dan `CHASSIS DIBONGKAR` (3D exploded, r3) — dibedakan di §2.4.
2. **Bahasa "mewah gelap" di jam tangan hampir tidak dipakai maison besar.** Dari 24 situs jam yang saya coba, 17 terbaca: **4 dari 5 maison besar yang terbaca memakai latar terang** (A. Lange & Söhne `theme-color #dfe2e6`, De Bethune `#fcf9f1`, H. Moser `#f7f7f7`, Grand Seiko `#f6f6f6`) [T]. Yang gelap justru **independen**: F.P. Journe `#00121a`, URWERK `theme-color #000000`, MB&F latar `#101010`, Greubel Forsey `#1a1a1a` [T]. Artinya arah B harus mengambil rasa dari **independen**, bukan dari "maison" yang di layar putih gading.
3. **Kuningan di atas kertas gagal kalau asal pilih.** `#8A6A2E` (kuningan yang biasa dipakai untuk "aksen emas") di atas vellum `#F3EAD6` = **4,20:1** → gagal 4,5 [D-hitungan]. Yang lolos untuk teks: `#73541F` (5,82 di paper, 5,26 di panel, 4,66 di hover) [D]. Kuningan terang (`#B08A3E`) hanya boleh untuk garis — 2,68:1 kalau dipakai teks.
4. **Emas di atas hitam: ambangnya bukan "emas gagal", tapi "emas redup gagal".** Di `#0A0A0C`, `#D4AF37` = 9,41 dan `#C9A961` = 8,79 (lolos) [D-hitungan], tapi **`#8A6F3C` = 4,16** dan `#3A3230` = 1,58 [D-hitungan]. Ambang teks emas di obsidian ≈ **`#927741`** (4,65); di panel `#131317` ≈ **`#96793F`** (4,50) [D-hitungan]. Ruby `#B4253B` sebagai *teks* = 3,08 → hanya isi/aksen, teks ruby perlu `#DE6A7E` (6,09).
5. **"Escapement 1 Hz" bukan angka mesin jam.** Laju standar 28.800 bph = 4 Hz = **8 beat per detik** (18.000 = 2,5 Hz; 21.600 = 3 Hz; 36.000 = 5 Hz) [K: escapement.watch, 2025-12-18, "What BPH Means", diakses 2026-12-30]. Yang berdetak **1× per detik** adalah jarum detiknya (dan komplikasi *seconde morte*), bukan escapement-nya [D]. Peta gerak yang benar: jarum detik melompat sekali per detik, roda escapement bergerak 8 langkah per detik — dan karena itu bisa **disinkronkan ke detik nyata** (`Date.now()`), bukan animasi loop buta.
6. **Situs jam secanggih apa pun jarang memakai reduksi gerak.** Dari 5 referensi inti B, hanya **2 dari 5** punya aturan `prefers-reduced-motion` (MB&F 18, Lange 4; F.P. Journe 0, URWERK 0, Greubel Forsey 0) [T]. Di A: 3 dari 5 (Imray 21, Stamen 4, ANMM 1; RMG 0, David Rumsey 0) [T]. Ini justru peluang kualitas untuk kita, bukan contoh untuk ditiru.
7. **Berat: yang "mewah" tidak harus berat, tapi yang museum berat.** URWERK **47.580 B HTML + 20.663 B CSS** (gerak lewat GSAP/ScrollTrigger/SplitText) [T]; sebaliknya Australian National Maritime Museum **768.365 B HTML + 4.405.564 B CSS** dan A Collected Man **1.459.308 B HTML** [T]. Angka CSS museum itu ukuran file yang saya baca (3 file same-origin) — bukan total muat.
8. **Kartografi yang "berkelas" memakai kertas + tinta + satu aksen hangat, bukan gradien.** Palet terukur: David Rumsey `#f3f2e5` (30×) + `#251807` (16×) + `#be4026` (19×) + `#c1773e` [T]; Imray `#4a3a8c` (99×) + `#e30513` + `#007339` [T]; RMG `#0b1131` + `#29303b` [T]. Ini dasar kuadrat palet A (adan penyesuaian kontras): vellum `#F3EAD6` + indigo `#17293D` + kuningan `#73541F`.
9. **Tiga gerak khas A dan B bisa dibangun tanpa library berat** — perkiraan saya 5–9 KB JS + SVG di dalam HTML [D]; *kalau* `rupa` memakai GSAP yang sudah di-vendor di branch `r4` (72.435 B → gzip-9 28.109 B [T]), tambahan itu opsional, bukan syarat. Semua gerak punya fallback tanpa gerak yang **tetap membawa info yang sama**.
10. **Saran satu baris untuk direktur:** keduanya layak diuji; A paling berbeda dari semua yang pernah dibuat (instrumen navigasi 2D) dan B paling berisiko jadi gimik (skeuomorphism) — lihat §3.7 dan §4.7.

---

## 1. Metode, dan yang tidak bisa dipastikan

**Satu lapis ukur, 2026-12-30.** Skrip `probe_r5.py`: unduh HTML (requests, UA Chrome 145, timeout 25 dtk), ambil semua `<link rel=stylesheet>` **same-origin** (maks 20 berkas) + blok `<style>`, lalu hitung dari teks CSS/HTML: byte, `font-family` (8 teratas), `@font-face`, hex warna (14 teratas), `@keyframes` (jumlah + nama), `animation … infinite`, aturan `prefers-reduced-motion`, `view-transition`, `animation-timeline`, `mix-blend-mode`, `clip-path`, `cursor: none`, `:has(`, `grid-template-columns`, `<canvas>`, `<video>`, `<svg>`, `h1` (teks), `theme-color`, dan string nama library (`gsap`, `three`, `lenis`, `swiper`, `mapbox`, `leaflet`, `lottie`, …).

**Yang tidak bisa saya pastikan**

- **Computed style tidak terukur.** Peramban headless yang tersedia di sesi ini tidak menerapkan CSS (hasil `getComputedStyle(body).fontFamily` = `"Times New Roman"`, `backgroundColor` = `rgba(0,0,0,0)` untuk dua situs yang saya coba [T]) → jadi "tema" saya simpulkan dari `meta theme-color` + deklarasi CSS yang terbaca, **bukan** dari layar. Tidak ada screenshot, tidak ada cek visual.
- **Byte = HTML + CSS same-origin saja.** Tidak termasuk gambar, font, video, JS eksternal, iframe. Bukan ukuran muat, bukan LCP.
- **Gerak JS tidak dihitung.** Jumlah `@keyframes` hanya gerak CSS; situs yang menggerakkan semuanya lewat GSAP (URWERK, Greubel Forsey) terlihat "0 keyframes" padahal bergerak [T untuk CSS-nya].
- **Ponsel dan interaksi tidak diukur** — tidak ada uji 390 px, tidak ada uji pointer, tidak ada uji keyboard.
- **Kontras dihitung dari hex solid**, bukan dari layar: vellum bertekstur atau guilloché akan **menurunkan** kontras nyata dari angka di §3.3 / §4.3.
- Ukuran WOFF2 diambil dari CDN `@fontsource` (subset **latin**) dengan `HEAD content-length` [T 2026-12-30] — bisa beda beberapa KB dari file `google/fonts` utuh.
- 4 situs menolak saya (HTTP 403: Vacheron Constantin, Panerai, Zenith, Hublot) dan 1 timeout (Audemars Piguet) [T] → tidak ada data, tidak saya kira-kira.

**Label bukti**: [T] terverifikasi · [K] klaim pihak lain · [D] dugaan.

---

## 2. Arah yang SUDAH dipakai — dan kenapa dua arah ini bukan re-skin

### 2.1 Daftar lengkap (25 nama; 7 di antaranya pernah jadi kandidat mockup)

| # | Nama | Sumber | Terang/gelap | Material | Gerak khas | Dikirim? |
|---|---|---|---|---|---|---|
| 1 | Editorial Ivory | `riset-desain.md` §2 | terang | kertas gading, serif display, satu aksen | split-reveal, hairline | kandidat lama (tidak dipilih) |
| 2 | Cinematic Charcoal | `riset-desain.md` §2 | gelap | arang, grotesk besar, glow | stagger, parallax | kandidat lama |
| 3 | Swiss Atelier | `riset-desain.md` §2 | terang | kertas netral, grid, mono, status bar | fade/rise, counter | kandidat lama |
| 4 | Kinetic Poster | `riset-desain.md` §2 | terang/merah | blok warna, tipografi raksasa, marquee | marquee, clip | kandidat lama |
| 5 | Technical Terminal | `riset-desain.md` §2 | gelap | mono, jam, indeks | ketik, stagger | kandidat lama |
| 6 | SINYAL HIDUP | `riset-interaktif.md` §6.1 | terang/gelap | SVG topologi sebagai kontrol | node hover, packet pulse | kandidat |
| 7 | KONSOL NOC | `riset-interaktif.md` §6.2 | terang/gelap | panel status, label mono | cek jaringan, counter | kandidat v1 (jadi **KONSOL SHIFT**) |
| 8 | PROMPT GADING | `riset-interaktif.md` §6.3 | terang/gelap | blok prompt mono | type-on setelah klik | kandidat |
| 9 | RAK & KABEL | `riset-interaktif.md` §6.4 | terang/gelap | patch panel, 6 port | hover kabel | kandidat |
| 10 | PETA LAPISAN | `riset-interaktif.md` §6.5 | terang/gelap | keahlian = lapisan L1–L7 | pemilih lapisan | kandidat |
| 11 | KONSTELASI HOP | `riset-interaktif.md` §13.1 | terang/gelap | graf 3D (Three.js) | scroll → kamera | kandidat |
| 12 | TEROWONGAN PAKET | `riset-interaktif.md` §13.2 | terang/gelap | 5 seksi pinned + video | pinned scroll | kandidat |
| 13 | MEJA OPERATOR | `riset-interaktif.md` §13.3 | terang/gelap | kabel magnet, kursor label | drag magnet | kandidat |
| 14 | RUMAH GELAP | `riset-r2.md` §4 R1 | gelap | foto duotone, safelight | mask reveal | kandidat r2 |
| 15 | LEMBAR CETAK | `riset-r2.md` §4 R2 | terang | 2 tinta riso, multiply | misregistrasi | kandidat r2 |
| 16 | INDEKS TERBUKA | `riset-r2.md` §4 R3 | terang | katalog, tabel, tanpa teater | hover 150 ms | kandidat r2 |
| 17 | TERANG CAIR | `riset-r2.md` §4 R4 | terang | 1 kanvas shader, medan cair | scroll → uniform | **live `main`** (r2-3+) |
| 18 | SIARAN SUARA | `riset-r2.md` §4 R5 | gelap | pita gelombang, suara | scroll → kepala pita | kandidat r2 |
| 19 | POTONGAN RITMIS | `riset-r2.md` §4 R6 | terang | bidang huruf + gambar | cutlist scroll | kandidat r2 |
| 20 | RAK PINTU KACA | `riset-r3.md` §5 A | terang | rak 19" 3D, kaca | orbit + dolly | **kandidat r3** (RAK) |
| 21 | JALUR KABEL | `riset-r3.md` §5 B | terang | kabel 3D, dolly POV | traceroute scroll | kandidat r3 |
| 22 | CHASSIS DIBONGKAR | `riset-r3.md` §5 C | gelap | switch 1U 3D, exploded | explode/assemble | kandidat r3 (dasar **CETAK BIRU**, bersama #24) |
| 23 | JARING KAWAT | `riset-r3.md` §5 D | gelap | graf 3D emissive | orbit | **kandidat r3** (TITIK) |
| 24 | DENAH ISOMETRIK | `riset-r3.md` §5 E | terang | diorama clay isometrik | pan ortografis | **kandidat r3** (CETAK BIRU, bersama #22) |
| 25 | KONSOL SHIFT | `desain-r4.md` §1 | gelap | konsol NOC, log, tiket, hijau phosphor | log mengetik, topologi, veil | **kandidat r4** — dinilai kurang |

*(Baris 22–24 dicocokkan ke `desain-r3.md` §0: r3-1 = A (RAK), r3-2 = D (JARING KAWAT → TITIK), r3-3 = C/E (CHASSIS DIBONGKAR + DENAH ISOMETRIK → CETAK BIRU) [T].)*

### 2.2 Yang dipakai `rupa` sampai r4 (yang tidak boleh diulang)

- **r2** (3 kandidat): LEMBAR CETAK (riso, Manrope + JetBrains Mono), RUMAH GELAP (Playfair + Inter), TERANG CAIR (Space Grotesk + IBM Plex Mono, kanvas shader) [T: `desain-r2.md` §1].
- **r3** (3 kandidat, Three.js): RAK, TITIK, CETAK BIRU — ketiganya Space Grotesk + IBM Plex Mono [T: `desain-r3.md` §1].
- **r4** (1 kandidat): KONSOL SHIFT — hitam grafit `#090c0b` + phosphor hijau `#6df0a6`, Space Grotesk + IBM Plex Mono, 41 komponen interaktif [T: `desain-r4.md` §3, §4.4].
- **Font yang sudah dipakai kandidat**: Space Grotesk, IBM Plex Mono (live, r3, r4), Manrope, JetBrains Mono (r2-1), Playfair Display, Inter (r2-2), Fraunces/Instrument Serif/Cormorant (riset-desain). **Dua arah r5 sengaja memakai tiga family yang belum pernah dipakai kandidat mana pun** — Marcellus/Barlow Semi Condensed/DM Mono (A) dan Bodoni Moda/Bodoni Moda SC/JetBrains Mono* (B). *JetBrains Mono sempat dipakai kandidat r2-1/r2-2 yang tidak dipilih — kalau dianggap "sudah dipakai", ganti dengan DM Mono (14.304 B) atau Overpass Mono (13.228 B); lihat §4.4.

### 2.3 Uji "bukan re-skin" — A (PETA PELAYARAN)

| Tetangga terdekat | Yang sama | Yang **beda** (dan itu yang menentukan) |
|---|---|---|
| LEMBAR CETAK (r2-1) | terang, kertas, "dua tinta" | LEMBAR CETAK = **estetika cetak** (misregistrasi, halftone, multiply), tanpa objek. A = **instrumen**: garis ukur, angka kedalaman, rute, kompas, dan bisa di-pan/zoom. Palet A indigo+kuningan di vellum, bukan biru riso + merah. |
| Editorial Ivory / Swiss Atelier | terang, serif, kertas | Keduanya **editorial/grid**: tanpa objek navigasi, tanpa koordinat, tanpa lapisan peta. A punya **sumbu bacaan** (bearing/koordinat) dan satuan (nm, derajat). |
| TERANG CAIR (live) | terang, ada gerak penuh | TERANG CAIR = **satu kanvas shader cair**; A = **vektor 2D** (path, titik, garis), tanpa shader, tanpa WebGL. |
| PETA LAPISAN (§6.5, kandidat 2026-12-28) | kata "peta", konsep lapisan | PETA LAPISAN hanya **satu seksi** (keahlian sebagai L1–L7, palet ivory/charcoal lama), tanpa peta, tanpa skala, tanpa zoom. A mengikat **semua permukaan**, memakai lapisan sebagai *toggle ENC* (kategori tampilan), dan memakai sumbu kartografis nyata. Ini tetangga terdekat A — perbedaan ini wajib dijaga `rupa`. |
| DENAH ISOMETRIK / RAK (r3) | "ruang", "titik" | Ketiganya 3D/WebGL; A **2D datar** (proyeksi Mercator), 0 kanvas 3D. |

### 2.4 Uji "bukan re-skin" — B (KALIBER)

| Tetangga terdekat | Yang sama | Yang **beda** |
|---|---|---|
| KONSOL SHIFT (r4) | gelap, "sistem yang jalan terus", uptime | KONSOL SHIFT = **konsol operator**: mono hijau phosphor, log, tiket, tabel, 0 serif. B = **objek mekanis**: didone serif, emas champagne, ruby, roda gigi, pelat; tidak ada log, tidak ada LED hijau. |
| Cinematic Charcoal | gelap, "mewah" | Charcoal = grotesk besar + glow + video. B = serif tinggi-kontras + permukaan mesin (guilloché, Côtes de Genève) — mewah dari **bahan & proporsi**, bukan dari glow. |
| RUMAH GELAP (r2-2) | gelap hangat, aksen merah | RUMAH GELAP = **foto** (darkroom, safelight `#E4572E`), foto sebagai material utama. B = **tanpa foto**; merah hanya batu ruby kecil `#B4253B` (isi) — bukan lampu. |
| CHASSIS DIBONGKAR (r3) | "exploded", komponen saling mengunci | CHASSIS = switch 1U **3D WebGL** (explode/assemble). B = **2D/SVG & CSS** (pelat, jembatan, roda gigi), tanpa WebGL; sumbunya waktu (detik nyata) dan tenaga (winding), bukan port jaringan. |
| JARING KAWAT / KONSTELASI | gelap, node menyala | Graf 3D; B tidak punya graf. |

### 2.5 Satu tabel: A vs B (janji tidak boleh tertukar)

| | A · PETA PELAYARAN | B · KALIBER |
|---|---|---|
| Terang/gelap | terang, hangat (vellum) | gelap, mewah (obsidian) |
| Objek | instrumen navigasi (peta, kompas, rute) | mesin (dial, roda gigi, crown) |
| Sumbu utama | **ruang** (utara, jarak, kedalaman) | **waktu** (detik, tenaga, frekuensi) |
| Huruf | serif lapidar + sans sempit + mono | didone + small caps + mono teknis |
| Gerak khas | rute menggambar, kompas, pan/zoom | escapement, gear train, crown |
| Nada | tenang, terukur, hangat | gelap, presisi, mewah |
| Bahaya utama | kitsch peta harta karun; garis terlalu ramai | skeuomorphism jadi gimik; teks dial kecil |

---

## 3. ARAH A — **PETA PELAYARAN** (terang, hangat)

**Kalimat konsep.** Situs ini adalah **peta laut (chart) milik penjaga jalur** — Deretan angka CV adalah *sounding* (angka kedalaman), pengalaman adalah *log pelayaran*, proyek adalah *pelabuhan*, keahlian adalah *lapisan peta* yang bisa dinyalakan, dan 404 adalah **terra incognita**.

### 3.1 Referensi terukur (5 inti + 4 pendukung), diakses 2026-12-30

Semua angka [T] dari probe statis. "Hex" = warna paling sering muncul di CSS yang terbaca, urut frekuensi.

**Inti**

| # | Situs | URL | Tema | Font terbaca | Hex teratas | Gerak (CSS) |
|---|---|---|---|---|---|---|
| A1 | **Royal Museums Greenwich** (museum maritim) | https://www.rmg.co.uk/ | `theme-color #29303b`; hex navy `#0b1131`, slate `#494f58` | CeraPRO (custom, 12 `@font-face`) | `#494f58`·`#29303b`·`#0b1131`·`#fff4f4` | 13 `@keyframes` (accordionOpen, branchOpen, contentreveal, tilereveal…), 0 infinite; **0** aturan RM; 22 `clip-path`; 44 `<svg>`; HTML 131.966 B + CSS 587.100 B; `h1` "Royal Museums Greenwich" |
| A2 | **Australian National Maritime Museum** | https://sea.museum/en/home | terang, batu-hangat | Matter, Hind, Noto Serif, Espuma (33 `@font-face`) | `#1c1917` (41×)·`#f5f5f4` (36×)·`#d6d3d1`·`#7bbfc5` (teal air)·`#c8d4c6` (sage) | 11 keyframes (pulse, enter, exit, accordion-up/down, loading-pulse…), 8 infinite; **1** RM; 87 `<svg>`; HTML 768.365 B + CSS **4.405.564 B** (3 file); leaflet, swiper |
| A3 | **Imray** (penerbit peta laut & pilot book) | https://imray.com/en_uk/ | terang; tema `#4a3a8c` (indigo) | Lato (31×), Lora (3×) | `#4a3a8c` (99×)·`#313030`·`#e30513`·`#d0d0d0`·`#007339`·`#392d6c`·`#ede8ed` | 12 keyframes, 12 infinite; **21** RM; HTML 77.797 B + CSS 404.898 B; `h1` "Explore with Imray App" |
| A4 | **David Rumsey Map Collection** (arsip kartografi) | https://www.davidrumsey.com/ | terang, kertas arsip | (tak terbaca — hanya `Lucida Console` 1×) | `#f3f2e5` (30×) · `#76a3a3` (30×) · `#be4026` (19×) · `#251807` (16×) · `#c1773e` (6×) | 1 keyframe; **0** RM; HTML 166.048 B + CSS 81.292 B |
| A5 | **Stamen** (studio kartografi & data-viz) | https://stamen.com/ | terang, putih | Helvetica Neue | `#ffff00` (125×!) · `#c02b0a` · `#607382` · `#112337` · `#2f4054` | 5 keyframes (lightbox-zoom-in/out…), 0 infinite; 4 RM; HTML 124.810 B + CSS 345.764 B (20 file); barba |

**Pendukung (chartplotter modern & kartografer perorangan)**

| # | Situs | URL | Yang terbaca [T] |
|---|---|---|---|
| A6 | **B&G** (electronics pelayaran) | https://www.bandg.com/ | `theme-color #101201` (hijau-hitam malam) + lime `#c9db30` (103×) + `#d24127`; Kanit; **89 keyframes**, 3 infinite, 1 RM; HTML 142.809 B + CSS 569.931 B; string `chartplotter` ada di HTML; mapbox |
| A7 | **Raymarine** | https://www.raymarine.com/en-gb | tema gelap-slate `#232a31`/`#3c404b`, aksen `#ffa400`; ProximaNova; 21 RM; scrolltrigger; HTML 172.963 B + CSS 332.604 B |
| A8 | **Savvy Navvy** (aplikasi navigasi) | https://www.savvy-navvy.com/ | HTML 82.008 B; satu font: Inter; `h1` "It's like Google Maps for boats."; isi halaman bergantung JS |
| A9 | Daniel P. Huffman (kartografer lepas) | https://somethingaboutmaps.com/ | Libre Baskerville + `Dolly Pro` (serif); `h1` "somethingaboutmaps the cartographic concern of daniel p. huffman…" |

**Dicoba, tidak dipakai:** `atlasofplaces.com` → redirect ke `orthoslogos.fr` (toko buku, bukan peta) [T]; `navionics.com` → redirect ke Garmin, **HTTP 404** ("We lost you") [T]; `orcatech.com` = Orcatec (software jasa kebersihan — bukan Orca chartplotter) [T]. `eleanorlutz.com` (200, 91.388 B, Mapbox/D3) dan `themaphouse.com` (200, galeri peta, banyak iframe JS) terukur tapi tidak saya jadikan inti.

**Pelajaran terukur dari tabel ini**

- Yang "kartografis" di layar **bukan** gaya vintage: A1–A5 semuanya situs modern bersih (satu sans/serif utama + satu aksen; A2 paling ramai: Matter + Hind + Noto Serif + Espuma, 33 `@font-face` [T]) — tanpa ornamen *old map*. Gaya lama ada di *aset peta*-nya (A4), bukan di UI.
- **Tidak satu pun** dari 9 referensi memakai `animation-timeline` (scroll-driven CSS) — semua 0 [T]. Gerak mereka datang dari JS (GSAP/ScrollTrigger/slick/swiper/barba) atau tidak ada. Jadi kalau A ingin "rute menggambar ikut scroll" dengan CSS scroll-driven, A akan lebih baru dari referensinya.
- Situs museum **paling berat** (CSS 4,4 MB) dan **paling sedikit reduksi gerak** (A1 0 aturan, A2 1 aturan) [T] — bukan model untuk diikuti.

### 3.2 Kosakata visual (istilah + di mana dipakai di situs)

| Istilah | Arti (sumber) | Dipakai untuk |
|---|---|---|
| *sounding* (angka kedalaman) | Angka kedalaman laut pada peta, diukur terhadap **chart datum** [T: en.wikipedia "Nautical chart", diakses 2026-12-30] | **4 angka CV** sebagai angka ukur: 100+ (kamera), 20–40 (kasus PC), 3.61 (IPK), 2602NA6309 (MTCNA). Tiap angka diberi satuan gaya peta (contoh: `100+ titik`) |
| *isobath* | Garis kedalaman (kontur) [K: istilah hidrografi standar; padanan *contour line*] | Garis latar halus di belakang seksi; **tidak boleh** menempel di teks |
| *rhumb line* | Jalur dengan sudut tetap ke utara sejati; garis lurus di proyeksi Mercator [T: en.wikipedia "Rhumb line"] | **Garis rute** (garis lurus antar-titik) — beda dari *great circle* (lengkung) yang lebih "dekoratif" tapi salah arti untuk dikontraskan |
| *compass rose* | Mawar kompas: derajat + arah utara sejati/magnetis | Kompas interaktif (§3.5-2); **satu-satunya** arah utara di halaman |
| *waypoint* / rute | Titik-titik yang membentuk rute kapal | Tiap proyek = satu waypoint (6); urutan enam = urutan rute pada peta |
| *title block* + *neatline* | Blok judul di margin peta (nama, skala, datum) dan garis bingkai peta [K: glossary kartografi; Esri GIS Dictionary "neatline"] | **Header**: nama, peran, koordinat, tanggal, "SKALA 1:…", nomor lembar. Neatline = bingkai tipis halaman |
| Koordinat | Derajat-menit-detik | Makassar **5°08′S 119°25′E** [T: Nominatim/OSM 2026-12-30, `lat -5.1343`, `lon 119.4124`] — boleh ditulis, bukan angka hias |
| *IALA Region A* | Sistem pelampung lateral: Eropa, Afrika, **Asia & Oceania** — merah di kiri, hijau di kanan saat masuk pelabuhan [T: en.wikipedia "Lateral mark", diakses 2026-12-30] | Kalau memakai pilah warna kiri/kanan, **pakai merah-kiri** (Region A) — Indonesia masuk Region A |
| Tabel warna ECDIS | IHO S-52 mendefinisikan **tiga tabel warna** (day/dusk/night) [T: iho-ohi.net "ENC Presentation", 2026-12-30: "three colour tables"; nama hari/senja/malam = [D]] | **Toggle malam** yang autentik (bukan dark-mode gaya-gayaan): gradasi vellum → indigo redup. Bonus: memenuhi aksesibilitas baca malam |
| *Notice to Mariners* | Koreksi peta terbitan berkala hidrografi resmi [K: en.wikipedia "Nautical chart": "sometimes weekly manual updates"] | Gaya **footer**: "PERBAIKAN TERAKHIR / EDISI 2026-12" |

**Kosakata yang dilarang** (kitsch): peta harta karun, “X menandai titik”, tengkorak, bendera bajak laut, aksara hias, huruf "berbau dongeng", *teh tarik* efek kertas remuk. Rasa Makassar/Bugis **cukup** dari: koordinat asli, garis pantai Sulawesi (data Natural Earth/OSM), nama musim/angin (muson) — bukan kostum.

### 3.3 Palet usulan + kontras WCAG (dihitung dari hex)

**Metode.** Basis 3 warna dari palet referensi terukur: kertas `#F3EAD6` (turunan `#f3f2e5` A4 yang dipanaskan sedikit), indigo `#17293D` (dari `#0b1131` A1 + `#4a3a8c` A3 yang dijernihkan), kuningan sebagai aksen hangat (dari `#c1773e` A4). Lalu **secara sistematis** saya geser hingga semua pasangan teks ≥4,5:1 — dan saya **laporkan yang gagal** (dua baris terakhir).

| Token | Hex | Dipakai untuk | Catatan |
|---|---|---|---|
| `--paper` | `#F3EAD6` | latar | vellum |
| `--paper-2` | `#EADFC7` | panel/kartu | |
| `--paper-3` | `#E0D2B4` | hover / baris aktif | |
| `--sea` | `#CCDAD4` | bidang "air dangkal" | **bukan** untuk teks |
| `--ink` | `#17293D` | teks utama, garis utama | |
| `--ink-2` | `#2E4257` | teks sekunder | |
| `--muted` | `#515C69` | label kecil, tanggal, satuan | |
| `--brass` | `#73541F` | **aksen teks** (tautan, nomor, label aktif) | lolos 4,5 di semua permukaan kertas |
| `--brass-deco` | `#B08A3E` | garis, ornamen, arsir | **dilarang** untuk teks (2,68 di paper) |
| `--magenta` | `#8E2C49` | peringatan / "chart magenta" | |
| `--ok` | `#2E6A4F` | status baik / "laut aman" | |

**Tabel kontras (WCAG 2.x, dihitung dari hex; 2026-12-30)**

| Teks | Latar | Rasio | Lolos teks normal (4,5) |
|---|---|---|---|
| ink `#17293D` | paper `#F3EAD6` | **12,35** | ya |
| ink | paper-2 `#EADFC7` | **11,17** | ya |
| ink | paper-3 `#E0D2B4` | **9,89** | ya |
| ink | sea `#CCDAD4` | **10,24** | ya |
| ink-2 `#2E4257` | paper | **8,63** | ya |
| ink-2 | paper-2 | **7,81** | ya |
| ink-2 | sea | **7,16** | ya |
| muted `#515C69` | paper | **5,69** | ya |
| muted | paper-2 | **5,15** | ya |
| muted | paper-3 | **4,55** | ya (tipis) |
| muted | sea | **4,72** | ya |
| brass `#73541F` | paper | **5,82** | ya |
| brass | paper-2 | **5,26** | ya |
| brass | paper-3 | **4,66** | ya |
| brass | sea | **4,82** | ya |
| magenta `#8E2C49` | paper | **6,73** | ya |
| magenta | paper-2 | **6,09** | ya |
| magenta | sea | **5,58** | ya |
| ok `#2E6A4F` | paper | **5,33** | ya |
| ok | paper-2 | **4,83** | ya |
| **paper** `#F3EAD6` | ink (tombol terbalik) | **12,35** | ya |
| **paper** | magenta | **6,73** | ya |
| ~~brass `#73541F`~~ | ~~ink~~ | **2,12** | **tidak** — jangan taruh teks kuningan di tombol indigo; pakai paper |
| ~~brass `#8A6A2E`~~ | ~~paper~~ | **4,20** | **tidak** — ini "kuningan cantik" yang gagal; jangan dipakai teks |
| ~~brass-deco `#B08A3E`~~ | ~~paper~~ | **2,68** | **tidak** — garis/ornamen saja |

Catatan: semua angka di atas dari **hex solid**. Karena vellum bisa bertekstur/berbutir, kontras nyata lebih rendah — aturan untuk `rupa`: area di belakang teks **bertekstur 0 atau dibungkus bidang solid**.

### 3.4 Font OFL (diverifikasi ada `OFL.txt` di google/fonts)

Diverifikasi lewat GitHub API `google/fonts/contents/ofl/<slug>/OFL.txt` → **HTTP 200** untuk semuanya (2026-12-30) [T]; ukuran WOFF2 = subset latin dari `@fontsource`, `HEAD content-length` [T].

| Peran | Font | Perintah | `OFL.txt` | Ukuran WOFF2 (latin) | Catatan |
|---|---|---|---|---|---|
| Display serif (lapidar) | **Marcellus** | `ofl/marcellus` | ada | **14.220 B** (400, satu weight) | 1 weight, tanpa italic → hierarki lewat ukuran + `letter-spacing` (0,01–0,04em). Hanya untuk judul ≥28 px |
| Sans sempit (label/peta/isi) | **Barlow Semi Condensed** | `ofl/barlowsemicondensed` | ada | **22.256 B** (400) · **22.356 B** (500) | 18 weight tersedia; label peta cocok (sempit 400/500); paragraf 16–17 px |
| Mono koordinat | **DM Mono** | `ofl/dmmono` | ada | **14.304 B** (400) · **14.436 B** (500) | angka tabular, 0 bergaris miring; label koordinat "5°08′S 119°25′E" |
| Alt. display | Libre Caslon Display | `ofl/librecaslondisplay` | ada | 24.832 B | 1 weight juga; lebih "buku", kurang lapidar |
| Alt. serif teks | EB Garamond | `ofl/ebgaramond` | ada | 25.668 B (400) | kalau paragraf ingin serif |

**Total latin set A**: satu weight per family = 14.220 + 22.256 (Barlow 400) + 14.304 (DM Mono 400) ≈ **50,8 KB**; kalau 400+500 ikut dibundel (5 file) ≈ **87,6 KB** [T ukuran file; [D] untuk "total bundle"] — sebagai pembanding, aset font live = Space Grotesk 22.288 B + IBM Plex Mono 14.904 B ≈ 37,2 KB [T: `desain-r3.md` §1].

**Jebakan font A:** Marcellus tanpa bold → jangan pakai `font-weight:700` (akan disintesis → buram); ukuran minimum label Marcellus 18 px; Barlow Semi Condensed di 16 px dengan 60 karakter/baris; DM Mono untuk angka **dan** koordinat supaya satuan sejajar; semua `font-display: swap`.

### 3.5 Tiga gerak khas + ongkos byte, fallback, ponsel

Semua gerak **harus menjawab satu pertanyaan**; kolom "Jawab" diisi dulu sebelum dipilih.

| # | Gerak | Jawab (info/fungsi) | Pemicu | Ongkos [D] | Fallback reduced-motion | Ponsel |
|---|---|---|---|---|---|---|
| A-1 | **Rute menggambar** — garis polyline menyusuri waypoint seketika seksi masuk layar | Urutan karier 2020 → 2026 + urutan proyek (6); jadi **timeline**, bukan hiasan | `IntersectionObserver` / `animation-timeline: view()` | path `d` ~200–400 B + CSS ~0,3 KB (scroll-driven), atau **0,8–1,2 KB JS** kalau memakai rAF + `@supports` fallback | garis penuh dari awal, nomor waypoint tetap | `pointer: coarse` → gambar sekali saat masuk (tanpa rAF) |
| A-2 | **Kompas** — mawar berputar ke *bearing* waypoint berikutnya / bagian aktif; jarum mengikuti pointer dengan pegas lambat | Menunjukkan "kemana halaman ini mengarah" + bearing (derajat) dari seksi aktif → **satu-satunya arah utara** | scroll (bagian aktif) + `pointermove` (fine) | SVG 1,2–2,0 KB inline + **0,4–0,8 KB JS** (lerp) | statis menunjuk utara; angka bearing tetap ditulis | di sentuh: hanya ikut bagian aktif, tanpa pointer |
| A-3 | **Pan/zoom peta + inersia** — seret peta, roda/pinch zoom, "lepas → meluncur" (decay), label muncul saat zoom > 1,4× (LOD) | Pengunjung bisa **melihat peta lebih dekat** (proyek & lokasi) atau menjauh untuk gambaran total; keyboard `+ − 0` | pointer drag / wheel / pinch | **2,5–4 KB JS** + SVG peta 8–20 KB di HTML [D] | tombol zoom `100% / 140%` tanpa inersia; tanpa drag | pinch OK; inersia dimatikan di `pointer: coarse`; `touch-action: none` **hanya** di dalam bidang peta (bukan halaman) |
| A-4 (bonus) | **Tabel warna malam** (ECDIS day/dusk/night) | Baca malam (kesesuaian asli S-52); aksesibilitas: pengunjung pilih gelap/terang | tombol 3 state di header | 0 KB (token CSS `[data-palette]`), ~0,2 KB JS | sama — ini pengganti gerak | sama |

**Ongkos total perkiraan (A):** 5–9 KB JS + SVG 10–25 KB di dalam HTML — **0 library wajib** [D]. Kalau `rupa` memakai GSAP yang sudah di-vendor di `r4` (gsap core 72.435 B → gzip-9 **28.109 B**; ScrollTrigger 44.157 → **17.827 B**; SplitText 7.247 → **3.439 B** [T, dijeniskan 2026-12-30 dari jsDelivr 3.13.0]), itu opsional.

**Bukan gimmick — ujian cepat:** kalau A-1 dihapus, pengunjung kehilangan urutan waktu; kalau A-2 dihapus, kehilangan bearing; kalau A-3 dihapus, kehilangan kemampuan melihat peta → semuanya menjawab. Kalau A-3 hanya jadi "gooyang saat scroll", itu hiasan → **tolak**.

### 3.6 Padanan objek untuk semua permukaan (A)

| Permukaan | Objek peta | Isi CV nyata yang dipegang |
|---|---|---|
| **Header** | **title block** + neatline: nama, peran, koordinat `5°08′S 119°25′E`, terbitan `2026`, skala, nomor lembar `01/06` | "Muhammad Dasril Asdar · Teknisi jaringan & infrastruktur yang juga menulis kode · Makassar" |
| **Hero** | **peta utama**: judul + rute utama menggambar diri (A-1), kompas (A-2), 4 waypoint besar | 3 fakta: MTCNA 2602NA6309 · 100+ titik CCTV · 20–40 kasus PC |
| **Data (4 angka)** | **4 sounding** — angka ukur dengan satuan (seperti `12₅` di peta): 100+ / 20–40 / 3.61 / 2602NA6309 | "100+ titik CCTV", "20–40 kasus perbaikan PC", "IPK 3.61 (S1 Informatika)", "MTCNA 2602NA6309" |
| **Pengalaman** | **log pelayaran** — 2 leg (waypoint + tanggal + bearing): Prima Karya (sejak Des 2025 → aktif), Sinar Galesong (Okt–Des 2024) | CV: 2 posisi + isi |
| **Keahlian** | **lapisan peta / toggle ENC** — 4 grup (IT Support & Infrastruktur, Server & Jaringan, Pemrograman & Web, Database & Tools) + 19 chip | 19 keahlian CV, 4 grup |
| **Proyek** | **pelabuhan/waypoint** di peta + kartu rute: 6 proyek; filter = "kategori peta" (Semua/Infra/Web/Tool/App) | 6 proyek + repo: Kedaiin POS, PC Monitor, Sceatt, Race Engineer Tool, Code-Turnitin, Situs Portofolio |
| **Sertifikat** | **piagam pelabuhan / sertifikat terdaftar**: 5 kartu, 6 tautan PDF `assets/sertifikat/`; nomor **hanya** yang benar-benar ada (MTCNA 2602NA6309) | 5 sertifikasi + 6 PDF |
| **Pendidikan & bahasa** | **catatan peta** (blok "NOTA"): UM Makassar (S1 Informatika, lulus Jan 2026, IPK 3.61), SMK Muh. 2 Bontoala 2020; Indonesia 100, Inggris 66 (EF SET C1) | as is |
| **Kontak** | **sinyal & manifes**: kirim email, salin email, unduh CV, GitHub | `dasril.hasdar27@gmail.com`, CV PDF, github.com/LIinz27 |
| **View Proyek** | **peta besar**: semua 6 waypoint + garis rute, filter sama, deskripsi panjang | sama dengan kartu beranda |
| **View CV** | **lembar rute lengkap / sailing directions**: judul, tabel, catatan, semua fakta | setara satu lembar CV |
| **Error 403–503** | **TERRA INCOGNITA / RUTE PUTUS** — satu templat, 6 akhir: 403 area terlarang, 404 belum dipetakan, 410 dihapus dari peta (Notice to Mariners), 500 suara kedalaman gagal, 502 stasiun pasang diam, 503 pelabuhan tutup | satu parameter `?code=`, 6 teks; tombol "Kembali ke peta" |
| **Palette Ctrl+K** | **kotak pencarian peta / indeks koordinat** | 40 entri seperti r3+ (halaman, bagian, proyek, keahlian, sertifikat) |

### 3.7 Jebakan A (semua sudah diukur atau dihitung di atas)

1. **Kitsch peta harta karun** — "X", tengkorak, kompas raksasa bergoyang, font kaligrafi, kertas "terbakar". Aturan: kalaupun ada satu ornamen, itu **alat** (kompas A-2 dengan bearing; angka sounding dengan satuan).
2. **Garis ramai di belakang teks** — A4 (Rumsey) punya peta yang indah, tapi teks di atas peta garis = tidak terbaca. Aturan: area teks ber-latar solid (`--paper`, `--paper-2`); isobath hanya di luar kolom teks.
3. **Kontras kertas** — angka di §3.3 hanya berlaku untuk hex solid; **bertekstur = turun**. Uji: timpa kontras nyata via `getComputedStyle` setelah build; jangan pakai `--brass-deco` untuk teks (2,68).
4. **Kuningan "cantik" gagal** — `#8A6A2E` = 4,20 di paper. Ini jebakan nomor satu: tetap pakai `--brass #73541F`.
5. **Performa garis SVG** — kontur peta nyata bisa 10.000+ titik; batasi path (≤2.000 perintah per path, `path` di-minify), hindari menulis atribut per frame (pakai `transform`/CSS var), jangan `filter`/`feDropShadow` di peta.
6. **Klaim palsu tentang jaringan** — peta jangan menampilkan "POP Makassar–Jakarta–Singapura" atau topologi internal sebagai kenyataan: itu (a) bukan isi CV, (b) bocoran infra. Peta hanya fakta CV: Makassar, UM Makassar, Prima Karya (kota tidak disebut di CV → tulis "Prima Karya, Makassar" saja seperti CV) [D].
7. **"Mil laut" dan derajat** harus benar: 1 nm = 1.852 m; bearing 0–359°; jangan angka acak (hitung dari koordinat kalau dipakai).
8. **Toggle malam** jangan duplikasi "dark mode" situs live (TERANG CAIR bukan situs tema gelap) — kalau dipakai, 3 state + label teks, bukan ikon matahari/bulan saja.

---

## 4. ARAH B — **KALIBER / HOROLOGI** (gelap, mewah)

**Kalimat konsep.** Situs ini adalah **gerakan jam (movement) yang tidak boleh berhenti**: dial = hero, subdial = 4 angka, roda gigi = pengalaman, jewel = keahlian, sertifikat = sertifikat keaslian bernomor, dan 404 adalah **CALIBRE NOT FOUND** (mesin berhenti).

### 4.1 Referensi terukur (5 inti), diakses 2026-12-30

| # | Situs | URL | Tema gelap (bukti) | Font terbaca | Hex teratas | Gerak (CSS) |
|---|---|---|---|---|---|---|
| B1 | **F.P. Journe** | https://www.fpjourne.com/ | latar **#00121a** (teal gelap), aksen rose-gold **#daaf9e** (7×), #002838, #f1f1ee | `editorial` (68×, serif editorial), `suisse-intl` | `#00121a`·`#daaf9e`·`#002838`·`#f1f1ee`·`#00435f`·`#bc816c` | 5 keyframes; **0** RM; lenis; HTML 246.109 B + CSS 295.756 B |
| B2 | **URWERK** | https://www.urwerk.com/ | `theme-color #000000`; hex `#232323` | (tak terbaca di CSS) | — | **0** keyframes CSS; gerak via **GSAP + ScrollTrigger + SplitText**; **0** RM; HTML **47.580 B** + CSS **20.663 B** |
| B3 | **MB&F** | https://www.mbandf.com/ | `theme-color #000000`; latar `.body-bg.artist` = **#101010**; `:root` transparent | Antique-Legacy (custom; 6 weight: Thin…Bold) | `#101010` (131×)·`#146e8f` (88×)·`#f0f0f0`·`#313131`·`#212121` | 19 keyframes (bubbleCta, fadeInShow, goAway, comeOn, MenuAnimIn/Out, MainMenuAnimIn…, pulse, loader-show/hide); 6 infinite; **18** RM; HTML 286.382 B + CSS 602.025 B; gsap, swiper |
| B4 | **Greubel Forsey** | https://greubelforsey.com/en | `body class="… bg-[#1a1a1a]"`; aksen merah **#e40b30** (21×) | Minion Pro (serif), Lato, Italianno | `#e40b30`·`#101010`·`#b7b7b7`·`#e4e4e4` | 2 keyframes; **0** RM; three, lenis; HTML 122.111 B + CSS 73.236 B |
| B5 | **A. Lange & Söhne** | https://www.alange-soehne.com/eu-en | `.theme-black { background: var(--color-black) }`; `theme-color #dfe2e6` (default terang; tema gelap per-seksi) | `ALangeUndSoehne-Headline`, `UniversforALS` | `#00b2ff`·`#e6e6e6`·`#4a5464`·`#569ff7`·`#fcf5e8` | **35** keyframes — termasuk `lumen-text-color--enter/leave`, `lumen-surface-background--enter`, `lumen-assets-enter`, **`moonphase-lumen-assets-enter`**; 12 infinite; 4 RM; 10 `mix-blend-mode`; 134 `<svg>`; CSS 466.398 B; gsap, three |

**Pendukung & pembanding (semua terukur [T])**

| Situs | Bukti yang relevan |
|---|---|
| **A Collected Man** (dealer editorial) https://www.acollectedman.com/ | serif `GT Alpina Fine` (23×) + Helvetica Now; `#f6f6f6`·`#515151`·`#3f533a`·`#cb3441`; **47 keyframes, 90 infinite, 0 RM**; HTML **1.459.308 B**; locomotive |
| **Hodinkee** (editorial jam) | HTML 249.066 B; **CSS 0 terbaca** (isi lewat JS) → tidak dipakai sebagai acuan |
| **Richard Mille** | Neue Haas Grotesk + Interstate; `#282828`·`#a1a1a1`·`#0e0e0e`; 3 keyframes; 0 RM; HTML 52.707 B |
| **Romain Gauthier** | `wedding-gothic-atf` (11×?) + Cormorant Garamond; `#2d2925`·`#eee8e2`·`#6b675f`; gsap/scrolltrigger; 0 RM |
| **Jacob & Co** | `Tobias` + `PP Editorial New` (didone/editorial); `#d9d9d9`·`#0e0e0e`; `theme-color #ffffff` |
| **De Bethune** | terang `#fcf9f1` (57×) → **bukan** rujukan gelap; 24 keyframes; 4 RM; gsap+lenis |
| **H. Moser & Cie** | terang `#f7f7f7`; `#ad855d` (1×) — emas mati |
| **Grand Seiko** | `#000040` (129×) biru-navy + `#f6f6f6`; 7 keyframes; 2 RM; HTML 5.052 B (shell JS) |
| **Czapek** | 69 keyframes; 27 RM; `#000000` 309× |
| **Armin Strom** | `Fellix`; `#1f2124`; 14 keyframes |
| **Girard-Perregaux** | `fontInterstate`; `#1a1a1a`·`#0c0c0c`; 9 keyframes |
| **Bovet** | `area-normal`; `#10233f` (111×) biru tua; 17 keyframes |
| **Louis Moinet** | `adam-bold` + `futura-pt`; 37 keyframes; 17 RM |

**Gagal dibuka [T]:** Vacheron Constantin **403**, Panerai **403**, Zenith **403**, Hublot **403**, Audemars Piguet **timeout**. **Tidak terbaca CSS:** Hodinkee (0 B), Grönefeld (hanya 9.032 B inline; `@font-face` tidak terbaca) → keduanya tidak dijadikan bukti.

**Pelajaran terukur:** (i) yang gelap adalah **independen** (B1–B4), maison besar terang (De Bethune, H. Moser, Grand Seiko, Lange default) [T]; (ii) **2 dari 5** referensi inti punya aturan RM [T]; (iii) URWERK membuktikan **gelap + mewah tanpa byte besar** (HTML 47 KB) [T]; (iv) Lange memakai `mix-blend-mode` 10× dan 35 keyframes (lumen/moonphase) — gerak "cahaya" ala maison [T]; (v) tidak satu pun memakai `animation-timeline` [T].

### 4.2 Kosakata (istilah + definisi bersumber)

| Istilah | Arti | Dipakai di situs |
|---|---|---|
| **guilloché** | Pola ukir mesin (engine turning) yang presisi & berulang [T: en.wikipedia "Guilloché"] | **tekstur latar** hero/dial (SVG/CSS, halus, 4–6% opacity), **jangan** di belakang teks |
| **Côtes de Genève** | Stria paralel bergelombang pada pelat movement; dulu penangkap debu, sekarang dekoratif [T: fr.wikipedia "Côtes de Genève"] | **pelat pengalaman** & permukaan kartu (garis diagonal halus, satu arah) |
| **applied indices** | Indeks jam yang **ditempel** (logam) di dial, bukan dicetak [K: dialtone.app & auldhour.com, glosarium, diakses 2026-12-30] | **4 angka CV** = 4 indeks terpasang (bukan angka mengambang) |
| **subdial** | Register kecil di dalam dial (detik, power reserve) [K: glosarium jam] | 4 subdial = 4 angka; satu subdial = detik hidup |
| **power reserve** | Sisa tenaga mainspring; indikatornya komplikasi [T: en.wikipedia "Power reserve indicator"] | **progres baca** halaman / tenaga "winding" (§4.5-3) |
| **escapement** | Mekanisme yang melepas roda gigi sedikit tiap ayunan balance wheel — asal bunyi "tik" [T: en.wikipedia "Escapement"] | roda **escape** + pallet fork di hero; detak = detik nyata |
| **bridge** (jembatan) | Pelat penahan poros roda gigi [D: istilah umum horologi] | **seksi pengalaman** (2 jembatan = 2 posisi kerja) & "exploded movement" |
| **jewel** | Bantalan permata (safir/ruby sintetis) di poros, gesekan rendah [T: en.wikipedia "Jewel bearing"] | **keahlian** = 19 jewel tersebar; hover = menyorot skill |
| **crown** | Kepala putar untuk memutar (wind) & set waktu | **header** (posisi kanan atas) & interaksi "wind" (§4.5-3) |
| **serial** | Nomor seri individual | **sertifikat** — hanya nomor yang benar-benar ada (MTCNA 2602NA6309); lainnya "berkas: nama.pdf" — **jangan mengarang nomor** |
| beat rate | 28.800 bph = 4 Hz = **8 beat/detik**; 18.000 = 2,5 Hz; 21.600 = 3 Hz; 36.000 = 5 Hz [K: escapement.watch, 2025-12-18] | label spec sheet; **jangan tulis "1 Hz" untuk escapement** |

### 4.3 Palet usulan + kontras (dihitung)

**Metode.** Dasar: gunakan **bukan** hitam tulus `#000` (B2) — lebih "mewah" dan menghindari banding OLED; obsidian `#0A0A0C` (dekat `#101010` B3, `#1a1a1a` B4 [T]). Champagne `#D4BC8B` dari keluarga emas (B1 `#daaf9e` rose, B3 `#146e8f` teal). Ruby `#B4253B` dari merah Greubel Forsey `#e40b30` yang digelapkan ke arah batu, lalu **dihitung**: ruby isi ≠ ruby teks.

| Token | Hex | Dipakai untuk |
|---|---|---|
| `--obsidian` | `#0A0A0C` | latar |
| `--panel` / `--panel-2` | `#131317` / `#1A1A20` | kartu, gulungan, field |
| `--hairline` | `#2A2A31` | garis 1 px (bukan teks) |
| `--fg` | `#ECEAE4` | teks utama (ivory) |
| `--silver` | `#C9CBD1` | teks sekunder |
| `--muted` | `#8E9199` | label kecil, satuan |
| `--champagne` | `#D4BC8B` | aksen teks utama (angka, judul kecil, tautan) |
| `--champagne-2` | `#B99B5E` | aksen sekunder (label orang, kapital) |
| `--ruby` | `#B4253B` | **isi** (dot, jewel, garis 2 px) — bukan teks |
| `--ruby-ink` | `#DE6A7E` | teks status/peringatan (kalau perlu) |
| `--steel` | `#7E828B` | label paling redup (batas ±4,5) |

**Tabel kontras**

| Teks | Latar | Rasio | Lolos 4,5 |
|---|---|---|---|
| fg `#ECEAE4` | obsidian | **16,44** | ya |
| fg | panel `#131317` | **15,40** | ya |
| fg | panel-2 `#1A1A20` | **14,40** | ya |
| silver `#C9CBD1` | obsidian | **12,19** | ya |
| silver | panel | **11,42** | ya |
| muted `#8E9199` | obsidian | **6,27** | ya |
| muted | panel | **5,88** | ya |
| muted | panel-2 | **5,49** | ya |
| champagne `#D4BC8B` | obsidian | **10,71** | ya |
| champagne | panel | **10,03** | ya |
| champagne | panel-2 | **9,37** | ya |
| champagne-2 `#B99B5E` | obsidian | **7,45** | ya |
| champagne-2 | panel | **6,98** | ya |
| champagne-2 | panel-2 | **6,53** | ya |
| ruby-ink `#DE6A7E` | obsidian | **6,09** | ya |
| ruby-ink | panel | **5,71** | ya |
| ruby-ink | panel-2 | **5,33** | ya |
| steel `#7E828B` | obsidian | **5,14** | ya |
| steel | panel | **4,81** | ya |
| steel | panel-2 | **4,50** | ya (tepat) |
| **obsidian** | champagne (tombol) | **10,71** | ya |
| ~~ruby `#B4253B`~~ | ~~obsidian~~ | **3,08** | **tidak** — isi/aksen saja |
| ~~ruby `#D4556B`~~ | ~~panel-2~~ | **4,38** | **tidak** di panel-2 (5,00 di obsidian; 4,69 di panel) |
| ~~`#8A6F3C`~~ (emas redup) | ~~obsidian~~ | **4,16** | **tidak** — kegagalan khas "quiet luxury" |
| ~~`#3A3230`~~ (bronze gelap) | ~~obsidian~~ | **1,58** | **tidak** — tak terbaca |
| ~~`#C9A961`~~ (emas mewah) | obsidian | **8,79** | ya (memang lolos — jangan asal sebut "emas selalu gagal") |

**Ambang terukur [D]:** emas sebagai teks lolos mulai **`#927741`** di obsidian (4,65) dan **`#96793F`** di panel (4,50). Jadi kalau ingin "redup", sebut *redup tapi sadar ambang*; di bawah itu hanya boleh untuk garis.

Catatan: guilloché/Côtes di belakang teks **menurunkan** kontras → teks hanya di `--panel` datar.

### 4.4 Font OFL (diverifikasi `OFL.txt`)

| Peran | Font | `ofl/` | `OFL.txt` | WOFF2 latin | Catatan |
|---|---|---|---|---|---|
| Display didone | **Bodoni Moda** (var, `opsz,wght`) | `bodonimoda` | ada | **14.388 B** (instance 400 latin) | didone sejati; pakai `opsz` besar untuk judul; hairline sangat tipis di bawah 28 px |
| Small caps / label | **Bodoni Moda SC** | `bodonimodasc` | ada | **16.716 B** | 1 file untuk semua label kapital |
| Mono teknis | **JetBrains Mono** | `jetbrainsmono` | ada | **20.312 B** (400) | angka tabular; dipakai r2-1/r2-2 (tidak dipilih) — kalau mau benar-benar baru: **DM Mono** 14.304 atau **Overpass Mono** 13.228 |
| Alt. small caps | Cormorant SC | `cormorantsc` | ada | 21.268 B (500) | lebih klasik, kurva tinggi |
| Alt. display | Prata | `prata` | ada | 19.708 B | didone 1 weight |

**Total latin set B ≈ 51,4 KB** untuk 3 file (Bodoni Moda 14.388 + Bodoni Moda SC 16.716 + JetBrains Mono 20.312) [T ukuran file; [D] total] — varian variable bisa lebih besar dan belum saya ukur. **Jebakan:** didone hairline < 24 px hilang di latar gelap (+anti-alias) → teks isi pakai sans/serif teks, didone hanya untuk judul; `font-synthesis: none` supaya tidak ada bold palsu; `font-variant-caps: all-small-caps` lokal? **tidak** — pakai file SC (lebih benar).

### 4.5 Tiga gerak khas + ongkos/fallback/ponsel

| # | Gerak | Jawab (info/fungsi) | Detail teknis yang benar | Ongkos [D] | RM | Ponsel |
|---|---|---|---|---|---|---|
| B-1 | **Escapement berdetak** — jarum detik melompat 1× per detik **tersinkron jam nyata**; roda escape melangkah 8×/detik (opsional, hanya di desktop) | Jam = waktu nyata, dan "sistem berjalan terus": detiknya tidak pernah bohong | `requestAnimationFrame` + `Date.now()`, snap ke `Math.floor(ms/1000)`; jangan pakai `setInterval` (drift). Kalau tab tidak terlihat: hitung ulang saat balik. Label jujur: "4 Hz · 28.800 bph" [K] | JS **0,4–0,8 KB** + SVG escape wheel/pallet 1–2 KB | jarum statis di detik yang benar (tidak animasi) | lanjut (1 rAF ringan); kalau `hardwareConcurrency` tidak diketahui, cukup 1 update/detik |
| B-2 | **Gear train saat scroll** — 4–6 roda gigi berputar sebanding jumlah gigi (rasio, mis. 12:40:60); roda ini = kemajuan baca | **posisi baca** + "mesin yang bekerja": gulir menggerakkan mesin | sudut = `(scrollY/scrollMax) * 360 * rasio`; tulis via `transform`; gear dari `repeating-conic-gradient` (0 B aset) atau SVG 1–2 KB/roda | JS **0,6–1,0 KB** + 0–8 KB SVG | gear diam, progress bar 2 px | ya, 3 roda saja; `will-change` mati kalau RM |
| B-3 | **Crown diputar (wind) dengan inersia** — seret kepala jam ke bawah berulang → "tenaga" (power reserve) naik 0→100% ; lepas → berhenti dengan inersia; tenaga = **progres gulir halaman** (sinkron dua arah) | Pengunjung bisa "memutar ulang" halaman ke atas/– ke bawah = **scrub posisi baca**; tenaga = di mana dia berada | pointerdown/move (hanya di elemen crown, `touch-action:none` di situ), sudut → delta energi; decay 0,92/frame; `prefers-reduced-motion` → tombol "Putar +10%" | JS **1,5–2,5 KB** | tombol `+10%` / `ke akhir` | drag di crown OK; scroll halaman **tidak** diserobot di luar crown |
| B-4 (bonus) | **Exploded movement** saat seksi pengalaman masuk | 2 posisi kerja = 2 jembatan yang terangkat menampilkan detail | translate/opacity per lapisan (CSS), 400–600 ms, tanpa WebGL | 0 KB JS (CSS) | lapisan tampil di tempat (bukan meledak) | ringan |

**Ongkos total B ≈ 4–6 KB JS + SVG 2–10 KB di dalam HTML**, 0 library wajib [D]. Kalau memakai GSAP 3.13.0 yang sudah ada di branch `r4`: core 28.109 + ScrollTrigger 17.827 = 45,9 KB gzip [T] — lebih berat dari kode sendiri, jadi **tidak wajib**.

**Uji "bukan gimmick":** B-1 menjawab "jam berapa sekarang" (nyata, bukan palsu); B-2/B-3 menjawab "di mana saya" (progres) dan bisa dilihat angkanya. Kalau crown hanya "berputar biar keren" tanpa mengubah apa pun → **tolak**.

### 4.6 Padanan objek untuk semua permukaan (B)

| Permukaan | Objek jam | Isi CV nyata |
|---|---|---|
| **Header** | **crown + tanda tangan kaliber**: `DASRIL · CAL. 27` · crown di kanan (posisi 3) | nama + peran |
| **Hero** | **dial**: nama, 3 jarum (jam/menit/detik), detik hidup (B-1), 4 indeks terpasang | MTCNA 2602NA6309 · 100+ titik CCTV |
| **Data (4 angka)** | **4 subdial** (register kecil): 100+ / 20–40 / 3.61 / MTCNA — dengan sudut penuh (arc 100%) | 4 angka CV |
| **Pengalaman** | **jembatan/roda gigi** (exploded movement, B-4): 2 jembatan = 2 posisi | Prima Karya (Des 2025–sekarang) · Sinar Galesong (Okt–Des 2024) |
| **Keahlian** | **roda gigi & jewel**: 19 jewel, 4 kelompok (roda utama + 3 satelit) | 19 keahlian, 4 grup |
| **Proyek** | **komplikasi**: 6 proyek = 6 komplikasi; filter = memilih komplikasi | 6 proyek + repo |
| **Sertifikat** | **sertifikat keaslian bernomor seri**: 5 kartu, 6 PDF; serial hanya yang ada | 5 sertifikasi + 6 tautan `assets/sertifikat/` |
| **Pendidikan & bahasa** | **pelat grafit / pelat jembatan berukir**: UM Makassar S1 Informatika (lulus Jan 2026, IPK 3.61), SMK Muh. 2 Bontoala 2020; Indonesia 100 / Inggris 66 (C1) | as is |
| **Kontak** | **kartu registrasi / winding**: isi kartu = email + salin + CV + GitHub; "putar untuk mengirim" = fokus ke form | `dasril.hasdar27@gmail.com` |
| **View Proyek** | **lembar spesifikasi movement (spec sheet)**: tabel proyek lengkap, kolom = komplikasi | sama |
| **View CV** | **movement spec sheet**: `calibre`, `jewels`, `frequency`, `power reserve` sebagai baris tabel CV | setara satu halaman CV |
| **Error 403–503** | **CALIBRE NOT FOUND** — jarum berhenti, gear macet, tombol "Putar ulang"; satu templat parameter, 6 kode | 6 teks + `?code=` |
| **Palette Ctrl+K** | **indeks katalog kaliber** (daftar entri dengan nomor) | 40 entri (seperti r3+) |

### 4.7 Jebakan B

1. **Skeuomorphism jadi gimik.** Setiap bevel/bayangan/kilau harus membawa info: jarum = waktu nyata; subdial = angka CV; power reserve = progres baca. Bevel yang hanya "biar kelihatan 3D" → **tolak**. Target: maksimal 1 gerak besar + 3 kecil.
2. **Teks dial kecil.** Isi CV tidak boleh berada di dalam dial kecil; 4 angka di subdial boleh, tapi angka harus ≥ 14 px di desktop / 12 px di 390 px dan judul/huruf label kecil ≥12 px. Jangan menaruh paragraf di lingkaran.
3. **Jangan meniru merek.** Nama/logo/istilah khas tidak boleh: "Royal Oak", "Nautilus", "Speedmaster", "Lange 1", "Calibre 89", segel/Poinçon de Genève, "COSC certified", "Swiss Made" (kalau tidak benar). "Kaliber 27" dengan angka karangan sebagai **nomor kaliber** — sebut `CAL. 27` hanya kalau itu jelas nama konsep (saya sarankan pakai `CAL. DSR` atau `KD-01` ala proyek, bukan angka tahun/usia yang bisa dibaca sebagai klaim spesifikasi).
4. **Kontras emas di gelap: bedakan isi vs teks** (§4.3): `#B4253B` 3,08 → isi saja; `#DE6A7E` untuk teks. `#8A6F3C` = 4,16 jangan teks. Ambang: `#927741` (obsidian) / `#96793F` (panel).
5. **Teks di atas guilloché/garis** menurunkan keterbacaan → pakai panel datar.
6. **Jangan mengarang nomor seri & klaim kualifikasi** (lihat 3): sertifikat punya nomor hanya 2602NA6309 (MTCNA); lainnya pakai nama berkas PDF.
7. **Animasi `infinite` tanpa tombol jeda** → jangan; WCAG 2.2.2 (sudah tercatat di `riset-interaktif.md` §7: gerak >5 dtk harus bisa dijeda) [K/dokumen]. Detik hidup adalah info waktu (bukan dekorasi), tapi semua yang berulang lain wajib berhenti di RM.
8. **Hindari "console" bocor silang** — jangan bawa grid mono hijau/istilah log dari r4; kalau ada angka di kartu, pakai tabular-nums (bukan mono untuk semua teks).
9. **Tema gelap B ≠ tema situs live** — jangan ubah situs live; ini kandidat terpisah (branch `r5`).

---

## 5. Yang belum pasti & saran cek termurah

1. **Tampilan nyata tiap referensi belum dilihat** (computed style & screenshot tidak ada). Cek termurah: buka 5 URL inti A + 5 URL inti B di Chromium desktop/mobile, 2 tangkapan layar tiap situs (10 menit), bandingkan palet/gerak dengan tabel di atas.
2. **Byte CSS ANMM 4,4 MB** — mengukur apa saja (font base64? sumber CSS). Cek: `curl -sI` dua file terbesar; bukan penting untuk keputusan.
3. **Ukuran font WOFF2** dari `@fontsource` bisa beda dari `google/fonts` TTF (Google Fonts menyajikan woff2 varian sendiri). Cek: unduh 6 file dari google/fonts (2 menit), hitung byte.
4. **Kontras di atas tekstur** — angka §3.3/§4.3 dari hex solid. Cek: setelah mockup jadi, ukur piksel latar belakang teks kecil (tinypng/eyedropper → hitung ulang) atau `getComputedStyle` + pastikan latar solid.
5. **Jumlah gerak sebenarnya** dari situs yang bergerak lewat JS (URWERK 0 keyframes CSS). Cek: buka DevTools → Animations, atau baca bundel GSAP (butuh menelusuri `gsap.to`).
6. **Nama tabel warna ECDIS** (day/dusk/night) — saya hanya membaca "three colour tables" + "use at night" di halaman IHO [T]; nama persisnya [D]. Cek: S-52 Appendix 2 §3 (satu PDF, cari "dusk").
7. **Tingkat dukungan `animation-timeline` scroll-driven** di 2026 — belum saya uji; semua referensi contohnya 0. Cek: caniuse + 1 uji di Safari/Firefox desktop.
8. **Apakah `rupa` harus memakai GSAP** — tidak wajib (§3.5, §4.5). Cek: hitung gzip kode sendiri setelah mockup, bandingkan 28.109 B [T].

---

## 6. Ringkasan 10 baris untuk direktur

1. **Dua arah sudah diperiksa terhadap 25 nama yang tercatat di §2.1**: tidak ada yang berbentuk instrumen navigasi (A) atau mesin (B); tetangga terdekat `PETA LAPISAN` (satu seksi, kandidat 2026-12-28) dan `CHASSIS DIBONGKAR` (3D exploded, r3) — dibedakan di §2.3–2.4 [T dokumen].
2. **38 situs dicoba malam ini** (A 14 → 11 terbaca; B 24 → 17 terbaca; gagal: 4× HTTP 403, 1 timeout, 2 CSS tak terbaca, 2 redirect + 1 salah alamat) — semua angka [T] 2026-12-30; **0** nama domain yang pernah muncul di keempat dokumen riset sebelumnya.
3. **A (terang)**: palet vellum `#F3EAD6` + indigo `#17293D` + kuningan teks **`#73541F`** (5,82 paper) — `#8A6A2E` gagal (4,20) dan `#B08A3E` hanya garis (2,68); muted `#515C69` (≥4,55 di semua kertas) [D-hitungan]. Font: **Marcellus + Barlow Semi Condensed + DM Mono** (semua OFL terverifikasi, ±51 KB latin) [T].
4. **A gerak**: rute menggambar (A-1), kompas ber-bearing (A-2), pan/zoom + inersia (A-3) + tabel warna malam ECDIS (A-4, autentik S-52) — **5–9 KB JS**, 0 library wajib; semua fallback statis bermakna [D].
5. **B (gelap)**: obsidian `#0A0A0C` + champagne `#D4BC8B` (10,71) + champagne-2 `#B99B5E` (7,45) + ruby `#B4253B` **isi saja** (3,08); teks ruby `#DE6A7E` (6,09); ambang emas redup `#927741`/`#96793F` [D-hitungan]. Font: **Bodoni Moda + Bodoni Moda SC + JetBrains Mono** (±51 KB) [T].
6. **B gerak**: escapement **tersinkron detik nyata** (bukan "1 Hz" — laju benar 4 Hz/8 beat per detik [K]), gear train = progres baca, crown wind = scrub posisi baca dengan inersia — **4–6 KB JS**, 0 library wajib [D].
7. **Fakta temuan yang mengubah keputusan**: maison besar (Lange, De Bethune, Moser, Grand Seiko) **terang**; gelap = independen (F.P. Journe, URWERK, MB&F, Greubel Forsey) — arah B ambil dari independen [T]. Dan RM langka: 2/5 B, 3/5 A [T] → kita bisa lebih baik dari referensi.
8. **Kedua arah bisa mengikat semua permukaan** — tabel padanan §3.6 dan §4.6: header, hero, 4 angka, pengalaman, keahlian, proyek, sertifikat (5 kartu, 6 PDF), pendidikan/bahasa, kontak, view Proyek/CV, error 403–503, palette Ctrl+K; semua pakai konten CV nyata, tanpa infra.
9. **Risiko terbesar**: A → kitsch & garis ramai (dijaga §3.7); B → skeuomorphism & teks dial kecil (§4.7). Keduanya **tidak** butuh WebGL; keduanya ringan (SVG + JS kecil), cocok dengan batas mobile & RM.
10. **Saran ke `rupa`**: A = kompas+zoom nyata (bukan peta hias) dengan rute sebagai timeline; B = jam yang detiknya benar-benar nyata + crown yang mengubah posisi baca; jangan bawa satu pun ornamen yang tidak menjawab pertanyaan. Detail angka, hex, font, dan jebakan di §3–§4.
