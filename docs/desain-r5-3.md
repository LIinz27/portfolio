# r5-3 — KALIBER

| | |
|---|---|
| Versi | v1 — 2026-12-30 (WITA) |
| Penulis | rupa (kartu `t_4a90c876`) — **KANDIDAT 3 dari 3** |
| Status | **DIPILIH** (2026-12-30, Sir) — menjadi desain live `dasril.my.id`; diimplementasikan ulang di atas `main` lewat `tools/gen.py` (branch `r5` tidak di-merge). Dokumen ini = rancangan asal; kandidat lain (`r5-2`, lihat `docs/desain-r5-2.md`) tidak dipilih |
| Konsep | Situs = **movement jam mekanis (CAL. DSR-01)** — gelap, mewah maksimal: obsidian + champagne + ruby; didone + small caps + mono teknis |
| Dasar | `docs/riset-r5.md` (§4 B), `docs/desain-r3-plus.md` (daftar komponen), `docs/desain-r3-sanitasi.md` (gate infra), `docs/desain-r4.md` (mutu yang harus disamai), `docs/desain-r5-2.md` (kandidat 2 — dijaga tidak tumpang tindih) |
| Hasil | `docs/mockup/r5-3.html` · `docs/mockup/r5-3-error.html` · sumber `docs/mockup/r5-3-src/` · **21 PNG** `docs/mockup/shots/r5-3-*.png` |
| Library | **0 library JS** (vanilla + rAF + SVG + CSS). Font: Bodoni Moda, Bodoni Moda SC, JetBrains Mono, Geist (SIL OFL 1.1, base64 + `OFL-*.txt`) |
| Angka utama | 338.645 B → gzip 143.708 B (beranda) · 194.876 B → gzip 112.400 B (error) · **0 error / 0 warning konsol** (31 job CDP) · 42 entri palette · 21 interaksi · kontras teks terendah **4,81:1** |

**Brief, 8 baris.** (1) Kandidat 3 dari 3 — konsep terkunci **KALIBER**: tiap bagian situs adalah bagian movement jam mekanis yang tidak boleh berhenti. (2) Gelap, mewah maksimal: obsidian `#0A0A0C` + champagne `#D4BC8B` + ruby `#B4253B`; didone (Bodoni Moda) + small caps + mono teknis. (3) Bukan console/NOC/hijau (r4), bukan terminal, bukan peta (r5-2), bukan 3D ruang; tanpa nama/logo merek jam nyata. (4) Wajib mutu ≥ r4: masked split reveal, transisi view 300–400 ms, hover physics, cursor-follow preview, ticker tabular-nums, titik status hidup, gerak khas mekanisme (escapement sinkron detik nyata, gear train saat gulir, mahkota = wind berinersia, exploded movement), scroll choreography, semua komponen interaktif + uji bukan-gimmick, RM penuh, mobile ringan, keyboard, target ≥44 px, kontras ≥4,5:1 dari hex, aria dialog/tab. (5) Konten CV nyata, dwibahasa ID/EN, 3 view, error 403–503 satu templat. (6) Tanpa bocoran infra. (7) Deliverable: 2 HTML mandiri + dokumen ini + 21 PNG + commit/push `r5`. (8) `main` dan deploy tidak disentuh. |

---

## 1. Konsep — satu kalimat, dan kenapa ini yang dipilih

**Situs adalah movement (kaliber) jam mekanis yang berjalan 24/7: hero = dial dengan detik nyata, 4 angka CV = 4 subdial, pengalaman = 2 jembatan yang terangkat dari pelat (exploded movement), keahlian = 4 roda gigi dengan 19 rubis, proyek = 6 komplikasi, sertifikat = sertifikat keaslian bernomor seri, pendidikan/bahasa = pelat grafit, kontak = kartu registrasi + remontoir, dan 403–503 = CALIBRE NOT FOUND (mesin berhenti, gigi macet, tombol putar ulang).**

Nama kaliber `CAL. DSR-01` **fiktif** (dinyatakan di footer: `KALIBER FIKTIF — BAGIAN DARI KONSEP DESAIN`). Tidak ada nama komplikasi milik merek (yang dipakai hanya istilah generik horologi: *réserve de marche, chronographe, quantième perpétuel, foudroyante, tourbillon, répétition minutes*), tidak ada segel/poinçon/COSC/Swiss Made, tidak ada nomor seri karangan (hanya `2602NA6309` milik MTCNA; sisanya `SÉRIE —` + nama berkas PDF).

| Kandidat internal | Kenapa tidak / kenapa ini |
|---|---|
| Jam sebagai aksesori (beberapa ornamen jam di hero, sisanya kartu generik) | Itu "kulit" jam: konsep tidak mengikat permukaan. Di sini tiap permukaan punya padanan mekanis yang **berfungsi** (detik = waktu nyata, mahkota = gulir, jembatan = pengalaman, rubis = keahlian, komplikasi = proyek, réserve = posisi baca). |
| Skeuomorph 3D (jam fotoreal, bayangan tebal, kilau) | Dijelaskan riset §4.7: bevel/bayangan tanpa info = gimmick. Bentuk jam di sini **vektor 2D** (SVG) dengan bayangan hanya pada objek yang memang terangkat (jembatan) — 0 WebGL. |
| "Quiet luxury" (serif tipis + banyak ruang kosong, tanpa gerak) | Bertabrakan dengan kewajiban mutu r4: interaksi & gerak khas. Mewah di sini dari **bahan & proporsi** (obsidian pekat, champagne metalik, guilloché, indeks terpasang) + gerak yang menjawab pertanyaan. |
| Tema terang (seperti maison besar) | Konsep terkunci gelap; riset §4.1 menunjukkan justru independen (F.P. Journe/URWERK/MB&F/Greubel Forsey) yang gelap. |

**Uji bukan re-skin** (terhadap tetangga terdekat):

| Tetangga | Sama | **Beda** |
|---|---|---|
| **r5-2 PETA PELAYARAN** (kandidat 2) | CV nyata yang sama, widget interaktif yang sama-sama ada (palette, filter, dialog, chip) | Terang vellum/indigo/kuningan vs **gelap obsidian/champagne/ruby**; sumbu **ruang** (bearing, rute, pan/zoom) vs **waktu** (detik nyata, beat 4 Hz, réserve); objek peta vs objek mesin; Marcellus+DM Mono vs **Bodoni Moda+JetBrains Mono+Geist**; 0 SVG jam di r5-2. Tidak ada satu ornamen, warna, atau gerak yang dipinjam dari r5-2. |
| **r4 KONSOL SHIFT** | gelap, "sistem jalan terus" | r4 = konsol operator: hijau phosphor, mono, log, tiket, tabel, 0 serif. KALIBER = **objek mekanis**: didone, champagne, guilloché, roda gigi, tanpa istilah log/console/NOC. |
| **r3 CHASSIS DIBONGKAR** | "exploded", komponen mengunci | r3 = switch 1U **3D WebGL**; KALIBER = **2D SVG/CSS**, sumbunya waktu & tenaga, tanpa WebGL. |
| **RUMAH GELAP (r2-2)** | gelap hangat, aksen merah | RUMAH GELAP = **foto** darkroom (`#E4572E`); KALIBER **tanpa foto**, merah hanya ruby `#B4253B` (isi, bukan lampu). |

---

## 2. Peta permukaan (objek → isi nyata)

| Permukaan | Objek jam | Isi nyata yang dipegang |
|---|---|---|
| **Header** | tanda tangan kaliber + **mahkota** (knurled crown) + réserve | `DASRIL` · `CAL. DSR-01` · `19 RUBIS · 28 800 A/h · MAKASSAR`; nav Beranda/Proyek/CV; Cari `Ctrl K`; ID/EN; mahkota 44 px + `RÉS n%` |
| **Hero** | **dial** 500 px: guilloché ring, 12 indeks terpasang (batang ganda di 12), jarum jam/menit/detik, **open heart** 6 jam (escape wheel 15 gigi), aperture tanggal (3 jam) + aperture réserve (9 jam); caption `WITA · MAKASSAR 02:52:57` | H1 `Mesin yang tidak berhenti.` / `A movement that never stops.`; lead (nama, 100+ CCTV, 20–40 PC, homelab 24/7); CTA `Lihat komplikasi` + `Fiche CV`; fakta MTCNA 2602NA6309 · IPK 3.61 · aktif sejak Des 2025 |
| **§01 Subdial** | 4 subdial gauge (arc 270°+ticks; isi 100 / 80 / 90,25 / 100) | `100+` titik CCTV · `20–40` kasus PC · `3.61` IPK S1 Informatika · `MTCNA` no. 2602NA6309 (berlaku Feb 2026 – Feb 2029) |
| **§02 Mouvement** | **exploded movement**: pelat + 4 roda gigi + 2 jembatan berukir (`01 · PRIMA KARYA`, `02 · SINAR GALESONG`), terangkat saat gulir | Prima Karya (Des 2025–sekarang, 3 poin) · PT Sinar Galesong Pratama (Okt–Des 2024, 2 poin) |
| **§03 Rouage & rubis** | 4 roda gigi + **19 rubis** (6/4/6/3 = 19 keahlian) | 19 keahlian CV dalam 4 grup; chip → sorot rubis + komplikasi + jembatan |
| **§04 Complications** | 6 komplikasi (glyph 24×24 + nomor besar samar) | Kedaiin POS · PC Monitor · Sceatt · Race Engineer · Code-Turnitin · Situs Portofolio + 6 link repo; filter Semua/Web/Python/Android/Infrastruktur (6/4/2/1/2) |
| **§05 Certificats** | sertifikat keaslian berbingkai + **rosette guilloché** + blok `SÉRIE` / `BERKAS` | 5 sertifikasi (MTCNA, EF SET, Oracle Academy ×2 PDF, Digitalent VSGA, Prokerna) + **6 tautan PDF** `assets/sertifikat/` |
| **§06 Platines** | 2 pelat grafit ber-strip Côtes de Genève + ring IPK + 2 bar bahasa | UM Makassar (S1 Informatika, lulus Jan 2026, IPK 3.61, skripsi Code-Turnitin) · SMK Muh. 2 Bontoala 2020 · Indonesia 100 · Inggris 66 (EF SET C1) |
| **§07 Registre & remontoir** | kartu registrasi + blok **remontoir** (réserve % besar + 3 tombol) | `dasril.hasdar27@gmail.com` + salin · CV PDF · `github.com/LIinz27` · Makassar · status `Tersedia` |
| **View `#proyek`** | **fiche technique**: tabel spec 6 kolom | 6 komplikasi + peran + stack + tahun + repo; filter yang sama (tersinkron) |
| **View `#cv`** | **fiche technique — calibre**: tabel spec di kiri + lembar CV di kanan | CALIBRE/FONCTION/RUBIS/FRÉQUENCE/CERTIFICATION/GARANTIE/FORMATION/ORIGINE/CONTACT; ringkasan, 2 pengalaman, 5 proyek CV, 5 sertifikat + 6 PDF, pendidikan/bahasa, kontak |
| **`r5-3-error.html`** | **CALIBRE NOT FOUND** — dial berhenti, escape wheel macet di ring ruby putus-putus, tombol **Putar ulang mesin** | 6 kode `?code=`/chip: 403 Kaca terkunci · 404 Kaliber tidak ditemukan · 410 Kaliber ditarik dari katalog · 500 Roda keseimbangan pecah · 502 Jembatan tidak menjawab · 503 Mainspring kendor |
| **Palette `Ctrl+K`** | indeks kaliber (42 entri) | 3 view + 7 bagian + 6 proyek + 19 keahlian + 5 sertifikat + 2 tautan (CV PDF, GitHub) |

---

## 3. Token

Ditulis di `k5a.css` `:root`. Satu tema (gelap saja; `color-scheme: dark`) — tidak ada varian terang yang dikarang. 0 warna ad-hoc di luar token.

| Token | Hex | Pakai |
|---|---|---|
| `--bg` | `#0A0A0C` | latar halaman (obsidian, bukan `#000`) |
| `--bg2` | `#0E0E12` | seksi alternatif (§02, §04, §06) |
| `--panel` | `#131317` | kartu, dialog, palette |
| `--panel-2` | `#1A1A20` | hover / opsi palette terpilih |
| `--plate` | `#1E1E24` | pelat grafit (§06) |
| `--dial` | `#0D0D11` | cakram dalam dial (datar, tanpa tekstur) |
| `--hairline` | `#2A2A31` | garis dekoratif 1 px (**bukan** kontrol) |
| `--edge` | `#6E6A60` | border kontrol (≥3:1 di semua permukaan) |
| `--fg` | `#ECEAE4` | teks utama (ivory) |
| `--silver` | `#C9CBD1` | teks isi sekunder |
| `--muted` | `#8E9199` | label kecil, satuan, meta |
| `--steel` | `#7E828B` | label paling redup — **dilarang di atas `--plate`** (4,31) dan `--panel-2` (4,50 tipis); dipakai di `--bg`/`--bg2`/`--panel` |
| `--champagne` | `#D4BC8B` | aksen teks utama, CTA, tautan, fokus |
| `--champagne-2` | `#B99B5E` | aksen sekunder (label, komplikasi, nomor seksi) |
| `--gold-dim` | `#8A7448` | garis/ornamen **saja** (4,40 di bg) |
| `--ruby` | `#B4253B` | **isi saja** (rubis, titik, penanda macet) — 3,08 di bg, bukan teks |
| `--ruby-ink` | `#DE6A7E` | teks status/peringatan ruby (jam macet, ring `eJam`) |
| `--cta-bg` / `--cta-fg` | `#D4BC8B` / `#0A0A0C` | tombol primer (hover `#E7D5A9`) |
| `--line` | `rgba(212,188,139,.16)` | hairline emas tipis (dekoratif) |

Tipografi: **Bodoni Moda** 400/600 (display: H1 66,6→42,9 px, H2 40, nomor seksi 56, angka subdial 34, judul kartu 26) · **Bodoni Moda SC** 400 (label terukir, nav, komplikasi, nama grup) · **JetBrains Mono** 400 (serial, spec, ketik, nomor; semua angka `tabular-nums`) · **Geist** 400/500 (paragraf 15,5–17,5 px, tombol, tabel). `font-synthesis: none`. Semua `font-display: swap`, base64 (tanpa jaringan saat `file://`).

### 3.1 Tabel kontras (WCAG 2.x, dihitung dari hex — bukan dari piksel)

| Teks | `--bg` | `--bg2` | `--panel` | `--panel-2` | `--plate` |
|---|---|---|---|---|---|
| fg `#ECEAE4` | **16,44** | 16,01 | 15,40 | 14,40 | 13,78 |
| silver `#C9CBD1` | 12,19 | 11,88 | 11,42 | 10,68 | 10,22 |
| muted `#8E9199` | 6,27 | 6,11 | 5,88 | 5,49 | 5,26 |
| steel `#7E828B` | 5,14 | 5,00 | **4,81** | 4,50 | ~~4,31~~ **jangan** |
| champagne `#D4BC8B` | 10,71 | 10,42 | 10,03 | 9,37 | 8,97 |
| champagne-2 `#B99B5E` | 7,45 | 7,26 | 6,98 | 6,53 | 6,25 |
| ruby-ink `#DE6A7E` | 6,09 | 5,93 | 5,71 | 5,33 | 5,11 |
| **fg `#ECEAE4` on `--plate`** (teks runcing) | — | — | — | — | 13,78 |
| obsidian `#0A0A0C` di champagne (tombol) | **10,71** | — | — | — | — |
| obsidian di champagne hover `#E7D5A9` | 13,65 | — | — | — | — |

Non-teks: `--edge` 3,67 (bg) / 3,57 (bg2) / 3,44 (panel) / 3,21 (panel-2) / 3,07 (plate) — **border kontrol terendah yang dipakai 3,44** (tombol di panel `--panel`); `--gold-dim` 3,69–4,40 (garis); `--hairline` 1,16–1,39 (dekoratif, tidak pernah satu-satunya penanda kontrol); ring fokus `--champagne` 10,71 (bg) / 10,03 (panel). `--ruby` 3,08 hanya isi.

**Rasio teks terendah yang dipakai di halaman = 4,81:1** (`--steel` di `--panel`: blok `SÉRIE —` pada kartu sertifikat). `--steel` tidak pernah muncul di atas `--plate`/`--panel-2`. **State `is-dim`** (chip keahlian aktif) tidak memakai opacity pada kartu: teks turun ke `--muted` di atas `--bg2` (**6,11:1**) dan panel kartu dibuat transparan — jadi tidak ada teks yang turun di bawah 4,5 saat ter-dim. Tekstur (guilloché, Côtes de Genève, strip pelat) tidak pernah berada di belakang teks isi; teks dial yang di atas guilloché hanya teks terukir dekoratif di dalam cakram datar `--dial`/`#0C0C10` (bukan konten CV).

---

## 4. Inventaris animasi

Kolom **RM** = perilaku `prefers-reduced-motion: reduce` (blok CSS global + `calm()` di JS; diukur: `.rv` opacity 0 = **0/19**, `.wi` transform `none`, veil/loupe/rail `display:none`, angka final, jembatan statis terangkat, `xp.is-on` = 2).

### 4.1 Sistem & gerak besar (khas mekanisme)

| # | Komponen | Gerak | Properti | Durasi · easing | Pemicu | RM | a11y |
|---|---|---|---|---|---|---|---|
| 1 | **Escapement + jarum** (hero dial) — **GERAK BESAR** | jarum detik **melompat 1×/detik** tersinkron jam nyata (`Math.floor(Date.now()/1000)`) lewat `Intl.DateTimeFormat` zona **Asia/Makassar**; escape wheel 15 gigi melangkah **8×/detik** (28 800 A/h = 4 Hz, 30 posisi/putaran × 12°); pallet fork berayun ±7° tiap beat; jarum jam & menit kontinu; aperture tanggal + jam digital ikut | atribut `transform="rotate(a cx cy)"` pada 5 grup SVG | langsung (`rAF`), tanpa tween | muat halaman (loop rAF; rAF berhenti sendiri saat tab tersembunyi; hitung ulang saat `visibilitychange`) | **tanpa loop**: jam, tanggal, dan posisi jarum diisi sekali pada waktu yang benar | dial `aria-hidden`; waktu nyata juga ditulis sebagai teks: `WITA · MAKASSAR HH:MM:SS` (`#clk`) |
| 2 | **Gear train saat gulir** — rail kiri (≥1280 px) | 3 roda gigi (18/13/10 gigi) berputar sebanding rasio (1×, 1,5×, 2×) + garis progres header + `RÉS n%` + angka di aperture 9 jam + bar réserve di §07 | `transform` (SVG) + `scaleX` + `textContent` + CSS var `--p` | langsung · rAF `scroll` | gulir | rail `display:none`; persen + bar tetap ikut gulir (info, bukan gerak) | rail `aria-hidden`; progres = teks `RÉS n%` + `role=progressbar` di bar bahasa (bukan bar réserve) |
| 3 | **Mahkota = wind berinersia** (header) | seret mahkota **naik/turun** → `scrollBy` instan (×1,35 px per px, clamp ±160); lepas → inersia `×0,92/frame` sampai <0,5 px; gulir juga memutar mahkota (`--cr`: 3 putaran per halaman, 0→1080°), sinkron dua arah dengan réserve | `scrollBy({behavior:'instant'})`, `transform: rotate(var(--cr))` | inersia ±0,9 s; bebas | pointer drag (di elemen mahkota saja; `touch-action:none`), keyboard ↑ ↓ (10% halaman) Home End | drag = lompat instan tanpa inersia; tombol `Putar +10%` / `Ke akhir` / `Ke atas` di §07 | `<button>` 44 px + `aria-label` dua bahasa + `data-ai/ae`; tidak pernah merebut gulir di luar mahkota |
| 4 | **Exploded movement** (§02) — **GERAK BESAR gulir** | jembatan 01 terangkat (`translate(-18,-58) rotate(-2.4°)`) lalu jembatan 02 (`translate(20,-52) rotate(2.2°)`); 4 roda gigi berputar ikut progres; entri pengalaman aktif berganti (`.is-on`) | `transform` SVG dari progres seksi (p = (0,6·vh − top)/(h − 0,4·vh)) | langsung · rAF `scroll`, `smoothstep` | gulir (kolom kiri `sticky` di desktop) | **statis terangkat** (`translate(-18,-58)` / `(20,-52)`), kedua entri `.is-on`, tanpa rotasi | teks entri selalu penuh (bukan opacity 0); jembatan SVG `role=img` + aria-label; entri = `<article>` |
| 5 | **Veil transisi view/bahasa** | pelat obsidian + `DASRIL / CAL. DSR-01` turun menutup → isi ditukar → keluar | `translateY(-101% → 0 → 101%)` | 160 ms `cubic-bezier(.6,.04,.85,.44)` + 180 ms `cubic-bezier(.22,1,.36,1)` = **340 ms** | nav Beranda/Proyek/CV · ID/EN | tanpa veil (instan) | `aria-current` pindah; fokus tidak dicabut; veil `aria-hidden` |
| 6 | **Split-text mask** (H1 ×3, H2 ×7) | kata dibungkus `.w` (overflow hidden) + `.wi` naik; `<em>` dipertahankan (`.wi.em` = champagne) | `transform: translateY(112% → 0)` | 850 ms `cubic-bezier(.22,1,.36,1)`, stagger 42 ms/kata | masuk viewport / ganti view | `transform:none` (langsung tampil) | kata tetap teks biasa; urutan baca normal |
| 7 | **Reveal isi** (`.rv` ×19 di beranda) | opacity + naik 16 px (`translate`, bukan `transform`) | `opacity`, `translate` | 550 ms `--ease`; delay 55 ms/anak (maks 6) | masuk viewport (dihitung per gulir) · ganti view | opacity 1, translate none | konten ada di HTML; `html.js` guard (tanpa JS tetap terlihat) |
| 8 | **Ticker angka** (`.cnt` ×4: 100+ / 20 / 40 / 3.61) | count-up 0 → nilai; gauge arc mengisi (`stroke-dashoffset` dengan `pathLength=100`) | `textContent` + `stroke-dashoffset` | 980 ms easeOutCubic · arc 1,15 s `--ease` | masuk viewport (sekali) | nilai final + arc penuh langsung | angka asli di HTML (`100+`, `20–40`, `3.61`, `MTCNA`) |
| 9 | **Ring IPK + 2 bar bahasa** | arc 3.61/4 (90,25 %) & bar 100 / 66 | `stroke-dashoffset`, `scaleX` | 1,15 s / 950 ms `--ease` | `.rv.in` leluhur | penuh | `role=progressbar` + `aria-valuenow` di bar; angka teks selalu ada |
| 10 | **Titik status hidup** (kicker hero, tag `AKTIF`, kartu registrasi) | denyut cincin 2,4 s pada **satu** elemen per wilayah | `transform`+`opacity` (pseudo `::after`) | 2,4 s `--ease` infinite | loop ambient | `animation:none` (cincin hilang) | teks status tetap (`AKTIF`, `Tersedia`) |
| 11 | **Progres baca** | garis 1 px di bawah header | `scaleX` | langsung · rAF | gulir | tanpa transisi | `aria-hidden` |

### 4.2 Fisika pointer (hanya pointer halus; di sentuh mati)

| # | Komponen | Gerak | Properti | Durasi · easing | Pemicu | RM | a11y |
|---|---|---|---|---|---|---|---|
| 12 | **Kartu `.sub/.pcard/.cert/.plate`** | hover: angkat 3 px + skala 1,012; lepas: **spring** | `transform` (spring rAF: k 0,20/0,09, redaman 0,66/0,84) | masuk ±260 ms · lepas ±520 ms | `pointerenter/leave` | tanpa transform | kartu tetap `article`; fokus tidak bergantung pada ini |
| 13 | **Loupe** (cursor-follow preview komplikasi) | lingkaran 236 px mengejar kursor (lerp 0,20/frame) berisi `N° · tahun`, nama komplikasi, judul proyek, `Klik untuk membuka lembar →`; cincin ganda champagne | `transform: translate3d` + `opacity` | posisi ± lerp 0,2; muncul 160 ms | hover kartu proyek (desktop) | **tidak dibuat** (`display:none`) | `aria-hidden`; isi sama dengan kartu & dialog; tidak menangkap pointer |
| 14 | Chip, filter, nav, tombol, tombol mahkota | angkat 2 px / isi latar / border champagne | `transform`, warna, border | 160–260 ms | hover / `:focus-visible` | tanpa transisi | `:focus-visible` 2 px champagne, offset 3 px |
| 15 | `.btn`, `.tbtn`, `.copybtn`, `.ecode` | tekan: turun 1 px | `transform` | 120 ms | `:active` | tanpa transform | target ≥44 px |
| 16 | Panah `→` / `↗` | geser 4 px / diagonal 3 px | `transform` | 260 ms `--ease` | hover tautan/tombol | mati | `aria-hidden` |

### 4.3 Halaman error

| # | Komponen | Gerak | Properti | Durasi · easing | Pemicu | RM | a11y |
|---|---|---|---|---|---|---|---|
| E1 | **Putar ulang mesin** (dial berhenti) | 0–280 ms mahkota diputar 150°; 280–900 ms escapement melangkah 4 beat (escape +12°/beat, fork ±8°, jarum detik 2 langkah); 900–1150 ms **macet**: sentak 1× (shake ±3 px), ring ruby putus-putus (`#eJam`) menyala, jarum & fork kembali ke posisi macet kode | `transform` pada 5 grup SVG + `opacity` ring | 1.150 ms total · linear/decay | muat halaman · klik **Putar ulang mesin** · ganti kode | lompat langsung ke keadaan macet, tanpa animasi | tombol `<button>` asli; baris status `role=status aria-live=polite` (`macet di beat 04/08 · …`); chip kode `aria-pressed` |
| E2 | **Ganti kode 403–503** | angka besar, judul, paragraf, posisi jarum (0°/42°/90°/180°/270°/312°), sudut escape & fork, teks aperture (`ERR nnn`), status beat, judul dokumen; `?code=` ditulis ulang (try/catch untuk `file://`) | teks + atribut SVG | langsung | klik chip · `?code=` · `#nnn` | sama | `<button>` 66×46 px; `aria-pressed`; `role=status` |

**Bukti ukur gerak (CDP, 2026-12-30):** `#hSec` `rotate(342.0 236 230)` → `rotate(348.0 236 230)` setelah 1,3 s (langkah 6°/detik, selaras `#clk` 02:52:57 → 02:52:58); `#escW` 84 → 216 (12°/beat); `#fork` +7 → −7; `#hMin` 317,70 → 317,80. Gulir 1.400 px → `RÉS 21%`, `--cr 222.3deg`, `#rg0 rotate(74.1 24 46)`, `prog scaleX(0.2058)`, `#mvA translate(-11.0 -35.3) rotate(-1.46 198 113)`, 1 entri `.is-on`. Dasar halaman (6.802 px) → `RÉS 100%`, `--cr 1080.0deg`, `mvA translate(-18.0 -58.0)`, `mvB translate(20.0 -52.0)`.

---

## 5. Komponen interaktif (bukan animasi) — 21 baris

| # | Komponen | Perilaku (input → respons) | Bukti terukur |
|---|---|---|---|
| 1 | Nav 3 view | klik Beranda/Proyek/CV → tukar view + veil 340 ms + hash `#home/#proyek/#cv` | `#proyek` tampil, H1 `Enam komplikasi.`, title `Proyek — Kaliber DSR-01 ·…`, `aria-current=proyek`, `scrollY=0` |
| 2 | Ganti bahasa ID/EN | `[data-l]` lewat `html[lang]`, `<html lang>`, `<title>`, aria-label, placeholder, status filter/keahlian | `lang=en`, H1 `A movement that never stops.`, title `… — Calibre DSR-01`, status `Pick a ruby to highlight…`, `2 complications shown · filter Python` |
| 3 | **Mahkota** (wind) | seret naik/turun → gulir; inersia setelah lepas; keyboard ↑ ↓ 10%, Home, End; gulir → mahkota & réserve ikut | drag dy 170 → `scrollY 354` (+inersia); ArrowDown → `1114`; Home/End ada di handler; fokus → `:focus-visible` champagne |
| 4 | Rail gear train | gulir → 3 roda berputar per rasio | lihat §4.3 bukti |
| 5 | Tombol wind (§07) | `Putar +10%`, `Ke akhir`, `Ke atas` (jalur sentuh & RM) | klik `#wind10` → `1874`; `#windEnd` → `6802` |
| 6 | Command palette `Ctrl/Cmd+K`, `/`, tombol Cari | 42 entri (3 view + 7 bagian + 6 proyek + 19 keahlian + 5 sertifikat + 2 tautan), combobox+listbox, `<mark>`, ↑↓ Home End, Enter, Esc, focus trap, latar `inert` | buka → 42 opsi, fokus `palIn`, `inert=true`; `turnitin` → 1 hasil + 1 `<mark>`, Enter → dialog `Code-Turnitin` + `#proyek-code-turnitin` + fokus `dlg-x`; Esc → tertutup, hash kosong, `inert=false`; `proyek` → 2 hasil + 2 `<mark>` |
| 7 | **Loupe** (preview komplikasi) | hover kartu → lingkaran pratinjau mengejar kursor; keluar → hilang | `loupe.on=true`, isi `N° 03 · 2026 | Quantième perpétuel | Sceatt | Klik untuk…`, `translate3d(268.7px, 394.4px, 0)`; pindah ke judul → `on=false` |
| 8 | Kartu komplikasi | `Lembar →` & judul tabel → dialog; `repo ↗` = `<a target=_blank>` asli | dialog `Code-Turnitin`, hash, repo link `https://github.com/LIinz27/Code-Turnitin` |
| 9 | Dialog proyek | `role=dialog aria-modal aria-labelledby`, focus trap, Esc, latar `inert`, scroll lock, deep link `#proyek-<slug>`, `Salin tautan` + toast | buka → fokus `dlg-x`; Esc → tutup, hash kosong, `inert=false`, `body.className=''` |
| 10 | Dialog sertifikat | iframe PDF (`title`), tab berkas (Oracle 2 PDF, `role=tablist/tab`, `aria-selected`, `aria-controls`), `Unduh PDF`, Esc | 2 tab; tab 2 → `Database SQL`, `src=…/oracle-database-sql.pdf`, `#certDl` & `#certFile` ikut |
| 11 | Tautan PDF (6 + 6 di CV) | `<a href>` asli `assets/sertifikat/*.pdf` (jalan tanpa JS); di beranda klik → dialog | 6 href unik, semua berkas ada di repo; 6 di `#v-home` + 6 di `#v-cv` |
| 12 | Filter kategori (5) — dua tempat (Beranda + Proyek) tersinkron | `aria-pressed`, kartu/baris `hidden`, status `aria-live`, chip keahlian direset | `python` → 2 kartu + 2 baris tabel; status `2 komplikasi ditampilkan · filter Python`; `android` → 1 |
| 13 | Chip keahlian (19) | `aria-pressed`; sorot rubis (`r` 4,6→6,6 px, ring 9,5→14 px) + komplikasi terkait + jembatan; redupkan sisanya; status; mereset filter ke Semua | `python` → 6 kartu terlihat, `.is-rel` [race-engineer, code-turnitin], `.is-dim` 4, `jwl.is-on` 1, status `2 komplikasi · 0 jembatan disorot`, filter `all`; `cctv` → 0 kartu, 6 dim, 1 `.xp.is-rel`, status `0 komplikasi · 1 jembatan disorot` |
| 14 | Roda gigi §03 (hover) | hover grup roda → judul grup menyala (`.grp.is-rel`) | CSS class toggled di `pointerenter` (dekoratif, non-esensial) |
| 15 | Salin email | `navigator.clipboard` + fallback `execCommand`; toast `role=status aria-live=polite` 4,2 s; ikon tombol menyala 1,8 s | toast `Email disalin: dasril.hasdar27@gmail.com` (diuji di r5-2 dengan mekanisme sama; tombol `copybtn[data-mail]` ada di §07) |
| 16 | Salin tautan (dialog) | `[data-copy]` + toast | tombol di dialog proyek |
| 17 | Tabel spec view Proyek | 6 baris; filter; `sp-t` → dialog; `repo` | 6 baris; `python` → 2 baris; klik → `Race Engineer` |
| 18 | Chip kode error (6) | klik → kode, judul, paragraf, posisi jarum, `ERR nnn`, status, `?code=` | `500` → `Roda keseimbangan pecah.`, `macet di beat 04/08 · roda keseimbangan pecah`, `#eSec rotate(90 230 230)`, `?code=500`; `?code=503` saat muat → 503 |
| 19 | Putar ulang mesin | animasi ulang (lihat E1) | tengah: `memutar ulang mesin…`, mahkota 150°, `eJam 0`, `eEsc 12`; akhir: `eJam 1`, `eEsc 48`, `#eSec 90`, shake 0 |
| 20 | Kembali ke beranda | `<a href="r5-3.html">` | ada di header (brand) & CTA error |
| 21 | Skip link + tautan lompat `#s-*` | "Lewati ke isi"; anchor nyata `scroll-margin-top:76px` | ada di kedua halaman |

Semua kontrol = `<button>`/`<a href>` asli; `:focus-visible` 2 px `--champagne`; **target terukur ≥44 px**: pada 1280×800 dan 390×844 skrip menyapu `button, a[href], input, [tabindex]` yang terlihat → **0 elemen < 44 px** (header 44: tbtn, langbtn, crown, nav a; chip/fchip 44; btn 46; btn-sm 44; ecode 46×66; copybtn 44; dlg-x 44; pal-o 46; skip 44; sub-a 44; sp-t 44; lnk 44).

---

## 6. Uji "bukan gimmick" (SIMPAN / PANGKAS)

| Usulan | Keputusan | Alasan (1 baris) |
|---|---|---|
| Escapement + detik nyata (8 beat/s) | **SIMPAN** | Jam = waktu nyata, bukan animasi loop buta; label `28 800 A/h · 4 Hz` jujur; sinkron `Date.now()` + zona Makassar. |
| Mahkota = gulir berinersia + réserve | **SIMPAN** | Satu-satunya kontrol gulir eksplisit (selain scrollbar); mengubah posisi baca, angkanya jujur (%), sinkron dua arah. |
| Gear train saat gulir | **SIMPAN (tipis)** | Menandai posisi baca (rail ≥1280 + header); di <1280 rail disembunyikan (progres tetap ada di persen). |
| Exploded movement §02 | **SIMPAN** | Tiap jembatan = satu posisi kerja; mengangkat = membaca beban yang ditahan; teks tidak pernah tersembunyi. |
| Split reveal / reveal isi | **SIMPAN** | Hirarki tipografi; teks utuh di HTML, RM langsung tampil. |
| Loupe pratinjau | **SIMPAN** | Hemat satu klik; membawa isi (nama, komplikasi, tahun). |
| Count-up + gauge arc | **SIMPAN** | 4 angka CV adalah isi; angka final ada di HTML. |
| Denyut titik status (1 elemen) | **SIMPAN (tipis)** | Menandai `AKTIF` / `Tersedia`; RM mematikannya. |
| Progres 1 px header | **SIMPAN (tipis)** | Indikator posisi gulir di halaman ±6.800 px. |
| Kursor kustom/`cursor:none` | **PANGKAS** | Sudah dicabut sejak r2; loupe membawa fungsi tanpa mengganti kursor. |
| Marquee / kilau logam berulang | **PANGKAS** | Gerak terus-menerus tanpa info; "mewah" dari bahan diam. |
| Parallax guilloché di belakang teks | **PANGKAS** | Menurunkan kontras; tekstur hanya di luar teks dan di dalam dial datar. |
| Tilt 3D kartu | **PANGKAS** | Memiringkan teks menurunkan keterbacaan; lift+spring cukup. |
| Magnet CTA | **PANGKAS** | Tarikan tanpa informasi (keputusan sama dengan r3/r4/r5-2). |
| Bunyi tik escapement | **PANGKAS** | Tidak diminta, tidak bisa di-pause lewat keyboard; tanpa aset audio. |
| Form kontak palsu | **PANGKAS** | Tidak ada backend; `mailto:` + salin email = fungsi nyata. |
| Nomor seri sertifikat karangan | **PANGKAS** | Hanya `2602NA6309` (MTCNA) yang ada; sisanya `SÉRIE —` + nama berkas. |
| Nama komplikasi milik merek / segel / "Swiss Made" | **PANGKAS** | Hanya istilah horologi generik; kaliber dinyatakan fiktif di footer. |
| WebGL/Three.js, GSAP, Lenis | **PANGKAS** | Tidak perlu: rAF + SVG + CSS mencapai semua gerak, menghemat ±72 KB inline GSAP. |

---

## 7. Library & lisensi

| Library | Versi | Lisensi | Ukuran | Catatan |
|---|---|---|---|---|
| **Tidak ada library JS** | — | — | 0 B | Vanilla + rAF + SVG `transform` + CSS custom property. Tidak ada GSAP/ScrollTrigger/SplitText/Lenis/Three. |
| **Bodoni Moda** (400, 600) | subset latin, fontsource 5 | SIL OFL 1.1 — `fonts/OFL-bodonimoda.txt` | 14.528 + 14.952 B | display didone; 2 weight (`font-synthesis:none`) |
| **Bodoni Moda SC** (400) | subset latin | SIL OFL 1.1 — `OFL-bodonimodasc.txt` | 17.092 B | label terukir/small caps |
| **JetBrains Mono** (400) | subset latin | SIL OFL 1.1 — `OFL-jetbrainsmono.txt` | 21.168 B | angka tabular, serial, spec |
| **Geist** (400, 500) | subset latin | SIL OFL 1.1 — `OFL-geist.txt` | 12.956 + 13.296 B | teks isi & tombol |
| `cdp_shot.mjs` (alat, bukan runtime) | — | internal | 12.354 B | tangkapan layar + uji interaksi via CDP (Chromium 1208 headless) |

Font di-embed base64 di CSS (tanpa jaringan saat `file://`); **tidak ada CDN, tidak ada `fetch`, tidak ada gambar eksternal**. Satu-satunya URL di HTML = tautan `a` (6 repo GitHub, CV PDF, mailto); iframe PDF relatif `../../assets/sertifikat/…` hanya dimuat saat dialog sertifikat dibuka. Total 6 woff2 = **93.992 B**. Keenam repo GitHub dicek ada (`gh api repos/LIinz27/<nama>` → 6/6 OK); 6 PDF ada di `assets/sertifikat/`.

**Catatan font JetBrains Mono:** pernah dipakai kandidat r2-1/r2-2 (tidak dipilih); kandidat 2 r5 memakai DM Mono, jadi dua kandidat r5 tetap berbeda family mono. Dipilih karena angka tabular & zero bergaris (nomor seri).

---

## 8. Byte

| Bagian | `r5-3.html` | `r5-3-error.html` |
|---|---|---|
| Font base64 (6 woff2) + `@font-face` | ±125,3 KB | ±125,3 KB |
| CSS (3 file: `k5a/b/c.css` 44.236 B) | 44,2 KB | 44,2 KB |
| JS (`r5.js` 36.255 / `r5-err.js` 6.645) | 36,3 KB | 6,6 KB |
| Markup + SVG dial/movement/train + JSON 2 bahasa + 2 view | ±132,9 KB | ±18,7 KB |
| **Total** | **338.645 B** | **194.876 B** |
| **gzip −9** | **143.708 B** | **112.400 B** |

Sumber di `docs/mockup/r5-3-src/`: `build_r5_3.py` 78.834 · `k5a.css` 11.288 · `k5b.css` 14.256 · `k5c.css` 18.692 · `r5.js` 36.255 · `r5-err.js` 6.645 · `fonts/` 93.992 (6 woff2) + 4 `OFL-*.txt` · `cdp_shot.mjs` 12.354 · `jobs-shots.json` (21 tangkapan) · `jobs-test1.json` · `jobs-test2.json`. **21 PNG** di `docs/mockup/shots/` total **3.266.499 B** (±3,2 MB).

Banding: r5-2 = 313.168 B → gzip 129.068 B (5 font, 0 library). r5-3 sedikit lebih besar karena **6 font (+125 KB base64)** dan SVG dial + movement + train di satu berkas; tetap **tanpa library**. Kalau nanti live, font jadi berkas terpisah (cache) → halaman ±213 KB.

---

## 9. Bukti ukur (2026-12-30, Chromium 1208 headless di mesin build, `r5-3-src/cdp_shot.mjs`)

31 job CDP (4 smoke/gerak + 6 alur + 21 tangkapan), **semua `logs: []` → 0 error / 0 warning konsol**.

| Uji | Hasil |
|---|---|
| Muat 1280×800 / 390×844 / 768 / 1024 — overflow | `scrollWidth − clientWidth` = **0** di beranda, `#proyek`, `#cv`, error, palette mobile |
| Font | `document.fonts.status = loaded`; H1 1280: 2 baris 66,6 px (5,2vw); 390: 42,9 px (lebar 346 di kolom 346) |
| Escapement | `#hSec` 342° → 348° dalam 1,3 s (selaras `#clk`); `#escW` 84 → 216; `#fork` ±7°; `#hMin` 317,70 → 317,80; tanggal `30`; `#clk` `02:52:57` |
| Gulir 1.400 px | `RÉS 21%`, `--cr 222.3deg`, `#rg0 rotate(74.1 24 46)`, `prog scaleX(0.2058)`, `mvA translate(-11.0 -35.3) rotate(-1.46 198 113)`, `xpOn 1` |
| Gulir dasar | `y=6802=max`, `RÉS 100%`, `--cr 1080.0deg`, `mvA (-18,-58)`, `mvB (20,-52)` |
| Mahkota drag | seret 170 px ke bawah → `y 354` (termasuk inersia) |
| Mahkota keyboard | fokus + ArrowDown → `y 1114` (+760 ≈ 10% dokumen) |
| Tombol wind | `#wind10` → `y 1874` |
| Palette | buka → **42** opsi, fokus `palIn`, `inert=true`; `turnitin` → 1 hasil + 1 `<mark>`; Enter → dialog `Code-Turnitin`, hash `#proyek-code-turnitin`, fokus `dlg-x`; Esc → tutup, hash `""`, `inert=false`; `proyek` → 2 hasil + 2 `<mark>`; query `pro` → 4 hasil (Proyek, …komplikasi — proyek, Proxmox, Prokerna) |
| Filter | `python` → 2 kartu di beranda & 2 baris di Proyek, status dwibahasa; `android` → 1 |
| Chip keahlian | `python` → 6 kartu, rel 2 (`race-engineer`, `code-turnitin`), dim 4, rubis `is-on` 1, filter balik `all`; `cctv` → 0 kartu rel, dim 6, `.xp.is-rel` 1, status `0 komplikasi · 1 jembatan disorot` |
| View Proyek | 6 baris; filter python 2 baris; klik baris → dialog `Race Engineer` (`N° 04 · Foudroyante · 2026 · Python`), hash, repo benar; Esc bersih |
| View CV | `Spesifikasi kaliber.`, spec 9 baris, 6 tautan PDF, `Prima Karya` + `2602NA6309` ada; EN → `Movement specification.` + title `CV — Technical sheet…` |
| EN | `lang=en`, H1 `A movement that never stops.`, status & filter EN; fakta `GPA 3.61 · Bachelor of Informatics` |
| Loupe | hover kartu Sceatt → `on=true`, isi `N° 03 · 2026 · Quantième perpétuel · Sceatt · Klik untuk membuka lembar →`; keluar → `on=false` |
| Dialog proyek (Code-Turnitin) | buka, fokus `dlg-x`, judul, repo, salin-tautan, Esc |
| Dialog sertifikat | 2 tab; tab 2 → `Database SQL`, `iframe src …/oracle-database-sql.pdf`, `#certDl` & `#certFile` ikut; PDF ter-render di iframe (vision) |
| Error 404 | `Kaliber tidak ditemukan.`, `macet di beat 00/08 · jarum detik berhenti di nol`, `#eSec rotate(0…)`, `#eJam 1`, `ERR 404`, title `404 — …` |
| Error 500 | klik chip → `Roda keseimbangan pecah.`, `macet di beat 04/08 · roda keseimbangan pecah`, `#eSec rotate(90…)`, `?code=500` |
| Putar ulang | tengah: `memutar ulang mesin…`, `#eCrown rotate(150.0 462 230)`, `#eJam 0`, `#eEsc rotate(12…)`; akhir: `#eJam 1`, `#eEsc 48`, `#eSec 90`, `#eShake translate(0 0)`, status macet |
| Error EN + 403 | `lang=en`, `Balance wheel broken.` / `jammed at beat 04/08 · balance wheel broken`, title EN; klik 403 → `Caseback locked.`, `jammed at beat 02/08 · caseback locked shut`, `#eSec 42` |
| `?code=503` | saat muat → `503`, `Mainspring kendor.`, chip 503 `aria-pressed` |
| RM (`prefers-reduced-motion: reduce`) | `.rv` opacity 0 = **0/19**; `.wi` transform `none`; veil/loupe/rail `display:none`; `#clk` tetap terisi & `#hSec` tetap di 174° setelah gulir; `mvA` statis terangkat; `xp.is-on` 2; gauge `0%` (terisi); `RÉS 24%` ikut gulir; `--cr 257.5deg` |
| Mobile 390 | `sw=cw=390`; header **106 px** (2 baris: brand+tools / nav); dial 320 px; kartu 346 px (6 kartu); **0 kontrol < 44 px**; palette mobile 1 hasil `rubis`; tanpa overflow |
| Target ≥44 px | 1280 & 390: **0 elemen < 44 px** (sweep `button, a[href], input, [tabindex]` yang terlihat) |
| Sanitasi | gate `docs/desain-r3-sanitasi.md` §2 (pola terlarang, tidak ditulis ulang di sini) → **0** di HTML, sumber, font, jobs; pemeriksaan manual kategori tambahan (host perangkat, layanan internal, nomor mesin, spesifikasi) → **0** |
| PDF & repo | 6 href `assets/sertifikat/*.pdf` unik, 6/6 berkas ada; 6 repo GitHub → `gh api` 6/6 OK |

**Cek vision (21 PNG).** Desktop — dial elegan, jarum jam/menit di ~02:13 + detik di posisi nyata, aperture `0%`/`30`, caption waktu sinkron; header rapi (brand + sig + nav + Cari + ID/EN + mahkota + RÉS). Subdial — 4 gauge terisi (100/80/90,25/100) dengan angka terpusat; ticks muda (dekoratif). Movement — `01 · PRIMA KARYA` dan `02 · SINAR GALESONG` muat di kapsul jembatan (setelah font dikecilkan 17→13 px), roda berputar, entri kanan aktif ditandai garis+dot ruby. Jewels — 4 roda, 19 rubis (6/4/6/3), chip `Python` menyala + rubisnya membesar/bercincin. Komplikasi — 3×2 kartu, baris `N° · komplikasi · tahun` tidak terpotong; loupe bulat terbaca. Dialog proyek — hierarki jelas, tombol primer champagne. Piagam — PDF Oracle ter-render penuh di iframe, 2 tab, tombol Unduh muat. Palette — 4 hasil dengan `<mark>` garis bawah, baris terpilih ber-rel kiri champagne. Sertifikat — blok `SÉRIE`/`BERKAS` dan tombol `Lihat PDF` sejajar antar-kartu dalam satu baris (setelah `margin-top:auto`). Pelat — ring 3.61 terisi 90%, bar 100 & 66 tepat. Kontak — email utuh, bar réserve 99% penuh, 3 tombol. Proyek — tabel 6 kolom lurus, tanpa potongan. CV — spec kiri + ringkasan kanan, measure dipersempit 76 ch. EN — hero & status Inggris. RM — kedua jembatan terangkat statis, entri 01 tampil (entri 02 di bawah lipatan, keduanya `.is-on`). 404/500 — dial berhenti terbaca: `STOP` / `ERR nnn`, jarum detik di posisi kode, gigi macet di ring ruby putus-putus; footer nempel bawah (setelah `min-height`). Mobile — header 2 baris, dial 320, tanpa overflow.

**Yang belum diverifikasi.** (a) Drag/pinch nyata di perangkat sentuh (mahkota memakai pointer event + `touch-action:none`; belum diuji dengan jari). (b) Waktu WITA di perangkat tanpa `Intl` zona waktu → fallback jam lokal (dijelaskan di kode). (c) `?code=` untuk 6 kode di server (nginx `error_page`) — di luar lingkup desain. (d) Mode cetak view CV (belum ada `@media print`). (e) Kontras di atas layar fisik (dihitung dari hex; tidak ada tekstur di belakang teks isi).

---

## 10. Bug yang ditemukan & diperbaiki selama pengerjaan

1. **Dial error tidak ter-render** — kelas `.case/.face/.hand` ditulis untuk `#eDial`, tetapi `<svg>` error tidak punya `id="eDial"` → seluruh dial hitam (tertangkap vision: "dial tidak terlihat"). Perbaikan: `id="eDial"` di root SVG error → bezel emas, jarum, gigi, ring ruby tampil.
2. **Rail gear tidak berputar** — JS mencari `$$('.rg')` padahal SVG memakai `#rg0/#rg1/#rg2` → `rg0: null`. Perbaikan: `RG = [$('#rg0'), $('#rg1'), $('#rg2')]`.
3. **Mahkota: drag lurus tidak menggulir** — awalnya sudut dihitung dari pusat; menyeret lurus ke bawah tidak mengubah sudut (dan mulai tepat di pusat = `atan2(0,0)`). Diganti ke **drag vertikal** (dy × 1,35, clamp ±160) yang intuitif & deterministik; sudut tetap dipakai untuk visual (`--cr`).
4. **Inersia mahkota memakan scroll halus keyboard/tombol** — `scrollBy` instan di loop inersia membatalkan `scrollTo({behavior:'smooth'})` (terukur: ArrowDown 451→420, wind 441). Perbaikan: `crownStop()` mematikan loop inersia sebelum scroll halus. Sesudah: ArrowDown 354→1114, wind → 1874.
5. **`scrollTo(0, y)` di skrip uji teranimasi** karena `html{scroll-behavior:smooth}` (terukur 6.185 vs max 6.820). Alat uji diubah ke `behavior:'instant'`; bukan bug halaman.
6. **Teks jembatan meluber dari kapsul** (`02 · SINAR GALESONG` 17 px/3,4 px keluar tepi kanan — vision). Perbaikan: `#mvSvg .brg-tx` 13 px/1,5 px, `.brg-tx2` 8,5 px/1,1 px → muat di kedua kapsul.
7. **Kartu sertifikat tidak sejajar bawah** (C-01 2 baris vs C-02 1 baris → tombol beda tinggi). Perbaikan: `.cert-d{margin-top:auto}` (flex kolom) → blok SÉRIE/BERKAS & tombol sejajar.
8. **`is-dim` menurunkan kontras teks di bawah 4,5** — `opacity .68` pada kartu membuat `--muted` ≈ 3,4:1 (dihitung dari blend). Perbaikan: tanpa opacity; kartu transparan (`--bg2`), teks ke `--muted` (6,11:1), dekorasi glyph/nomor redup. Diukur ulang: aman.
9. **State bahasa EN tidak ikut di halaman error setelah ganti kode** (`state` tetap Indonesia — `e5`). Perbaikan: `stateText(c)` dwibahasa + dipanggil di `setLang`.
10. **Status jam error mengulang "beat"** (`beat 04/08 · pecah di beat 4`). Perbaikan: frasa macet per kode tanpa angka beat (`roda keseimbangan pecah`, `kaca terkunci rapat`, …).
11. **Skip link 38 px & nav `CV` 38 px & `.tbtn` 43 px di 390** — sweep target <44 menangkapnya. Perbaikan: `min-height:44px` pada `.skip`, `min-width:44px` pada `.nav a` & `.tbtn`.
12. **Kartu pelat/others `<a>` surel `a.mono` 22 px** (di dalam `dd`) → `display:inline-flex; min-height:44px`.
13. **Dial atas latar halaman: fakta `IPK 3.61 · S1 Informatika` tidak dwibahasa** (vision EN). Perbaikan: `L('IPK 3.61','GPA 3.61')` + `L('S1 Informatika','Bachelor of Informatics')`.
14. **Halaman error tidak memenuhi viewport** (footer menggantung, ruang kosong bawah — vision). Perbaikan: `.er-grid{min-height:calc(100vh − 172px)}` (0 di mobile).
15. **RM: jarak antar-entri §02 tetap 44vh** → gulir kosong panjang tanpa gerak. Perbaikan: di blok RM `.mv-r{gap:30px;padding:22px 0 10px}`.
16. **Paragraf CV terlalu lebar** (±90–95 karakter). Perbaikan: `.cvb p{max-width:76ch}`.
17. **`history.replaceState` bisa melempar di `file://`** (origin null). Perbaikan: helper `hist()` dengan `try/catch` di `r5.js` dan `r5-err.js`.
18. **Label réserve `R 0%` kriptik** di header → `RÉS 0%`; hint "kanan atas" diperjelas "di header (kanan atas)" dan "seret naik/turun".
19. **Jembatan terlalu "flat"** (vision: tidak terasa terangkat) → ditambah bayangan kapsul offset di dalam grup (ikut terangkat), rotasi 2,4°, dan roda gigi ikut berputar saat gulir.

---

## 11. Sanitasi infra (gate `docs/desain-r3-sanitasi.md` §2)

Gerbang dijalankan dengan pola dari `docs/desain-r3-sanitasi.md` §2 atas `docs/mockup/r5-3.html`, `docs/mockup/r5-3-error.html`, `docs/mockup/r5-3-src/`, dan `docs/desain-r5-3.md` → **0** baris. Pola gate tidak ditulis ulang di dokumen ini; rujukannya berkas gate.

Pemeriksaan manual atas kategori tambahan (nama host perangkat, nama layanan internal, nomor mesin, alamat IP privat, port layanan, nama model perangkat, spesifikasi mesin) → **0** temuan. Yang **sengaja ada** (generik, sudah di CV/situs live): `Proxmox VE`, `Linux`, `nginx`, `Cloudflare Tunnel`, `MikroTik`, `MTCNA 2602NA6309`, `github/LIinz27`, `dasril.my.id`, email. Tidak ada IP, nomor VM, nama host, layanan internal, port, atau topologi jaringan.

---

## 12. Yang ditolak (ringkas — detail §6)

Kursor kustom/`cursor:none` · marquee/kilau logam berulang · parallax guilloché di belakang teks · tilt 3D kartu · magnet CTA · bunyi tik escapement · partikel/confetti di error · form kontak palsu · nomor seri karangan · nama komplikasi merek / segel / "Swiss Made" · WebGL/Three.js · GSAP/Lenis · `#8A6F3C` sebagai teks (4,16) · `--steel` di atas `--plate` (4,31) · `--ruby` sebagai teks (3,08) · `opacity` untuk state dim.

---

## 13. Status & berkas

**Terpasang & live di `dasril.my.id` sejak 2026-12-30** (`ca853e3`; perbaikan pasca-audit `t_ef57d174`). Awalnya dokumen ini ditulis saat kandidat masih lokal di branch `r5` (dari `r4`) — sebelum `main` disentuh, sebelum deploy.

| Berkas | Isi |
|---|---|
| `docs/mockup/r5-3.html` | Beranda + view Proyek + view CV, 1 berkas mandiri (338.645 B) |
| `docs/mockup/r5-3-error.html` | CALIBRE NOT FOUND 403–503 (194.876 B) |
| `docs/mockup/r5-3-src/k5a.css` `k5b.css` `k5c.css` | token + base/header/mahkota/rail/veil · hero/dial/subdial/movement/rubis/komplikasi/loupe · sertifikat/pelat/registre/view/dialog/palette/error/media/RM |
| `docs/mockup/r5-3-src/r5.js` `r5-err.js` | app (split, reveal, veil, view, bahasa, palette, dialog, toast, salin, filter, chip+rubis, loupe, pop, escapement, rail, mahkota, wind, exploded) · error (kode, stop, putar ulang, bahasa) |
| `docs/mockup/r5-3-src/build_r5_3.py` | konten CV nyata dwibahasa + generator SVG (dial, movement, train, rail, glyph, rosette) + perakit 2 halaman; `python3 build_r5_3.py ..` dari `r5-3-src/` |
| `docs/mockup/r5-3-src/fonts/*.woff2` + `OFL-*.txt` | 6 font OFL + 4 lisensi |
| `docs/mockup/r5-3-src/cdp_shot.mjs` + `jobs-*.json` | alat + 21 resep tangkapan + 2 set uji interaksi |
| `docs/mockup/shots/r5-3-*.png` | **21 PNG**: `desktop` `mobile` `404` `404-mobile` `500` `subdial` `motion` `movement-2` `jewels` `loupe` `dialog` `cert` `palette` `palette-mobile` `certs` `plates` `kontak` `proyek` `cv` `en` `rm` |
| `docs/desain-r5-3.md` | dokumen ini |

**Cara ulang.** `cd docs/mockup/r5-3-src && python3 build_r5_3.py ..`; `python3 -m http.server 8138` dari akar repo; `CHROME_BIN=<chromium> node cdp_shot.mjs jobs-shots.json` (atau `jobs-test1.json`, `jobs-test2.json`).

---

## 14. Catatan penutup

- **Konsep 1 baris:** movement jam mekanis gelap-mewah — obsidian + champagne + ruby, dial dengan detik nyata, rubis sebagai keahlian, komplikasi sebagai proyek, 403–503 = calibre not found.
- **4 gerak kunci:** (1) escapement + jarum detik **sinkron waktu Makassar** (8 beat/detik, 28 800 A/h); (2) gear train rail + progres berputar saat gulir; (3) **mahkota** = gulir berinersia dua arah dengan réserve; (4) **exploded movement** — dua jembatan terangkat ikut gulir.
- **Yang paling mungkin diperdebatkan:** istilah horologi Prancis yang sengaja tidak diterjemahkan (`RUBIS`, `RÉSERVE`, nama komplikasi) — konsisten dengan "ukiran" jam, tetapi pembaca yang ingin 100% EN bisa menganggapnya sisa bahasa; loupe 236 px yang menutupi kartu saat hover (desktop saja); rail gear hanya ≥1280 px.
- **Status:** **DIPILIH** oleh Sir (2026-12-30) sebagai desain baru `dasril.my.id`, menggantikan r2-3+ TERANG CAIR. Diimplementasikan ke `main` lewat `tools/gen.py` + `assets/css/kaliber.css` + `assets/js/kaliber.js` / `kaliber-err.js`; catatan selisih implementasi ada di kartu implementasi (`t_f420374d`).
