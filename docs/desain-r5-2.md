# r5-2 — PETA PELAYARAN

| | |
|---|---|
| Versi | v1 — 2026-12-30 (WITA) |
| Penulis | rupa (kartu `t_ec620613`) — **KANDIDAT 2 dari 3** |
| Status | **Kandidat tidak terpilih** — Sir memilih r5-3 KALIBER (2026-12-30); disimpan sebagai arsip kandidat. Awalnya lokal di branch `r5` (dari `r4`) |
| Konsep | Situs = **peta laut modern (chartplotter/ECDIS) milik penjaga jalur** — terang, hangat, mewah-tenang: vellum + tinta indigo + kuningan |
| Dasar | `docs/riset-r5.md` (§3 A), `docs/desain-r3-plus.md` (daftar komponen), `docs/desain-r3-sanitasi.md` (gate infra), `docs/desain-r4.md` (yang tidak diulang) |
| Hasil | `docs/mockup/r5-2.html` · `docs/mockup/r5-2-error.html` · sumber `docs/mockup/r5-2-src/` · **21 PNG** `docs/mockup/shots/r5-2-*.png` |
| Library | **0 library JS** (vanilla + rAF + CSS). Font: Marcellus, Barlow Semi Condensed, DM Mono (SIL OFL 1.1, di-embed base64 + `OFL-*.txt`) |
| Angka utama | 313.168 B → gzip 129.068 B (beranda) · 178.025 B → gzip 102.797 B (error) · **0 error konsol** · 41 entri palette · 26 interaksi |

**Brief, 8 baris.** (1) Kandidat 2 dari 3 — konsep terkunci **PETA PELAYARAN**, harus terasa baru dibanding 25 arah lama. (2) Terang, hangat, mewah-tenang: vellum/kertas peta + indigo + kuningan; serif display + label engraving + mono koordinat. (3) Bukan console gelap, bukan terminal/NOC, bukan 3D rack/blueprint, bukan riso. (4) Wajib mutu r4: masked split reveal, transisi view 300–400 ms, hover physics, cursor-follow preview, ticker tabular-nums, titik status hidup, satu gerak besar khas peta, scroll choreography, semua komponen interaktif + uji bukan-gimmick, RM penuh, mobile ringan, keyboard, target ≥44 px, kontras ≥4,5:1 dari hex, aria. (5) Konten CV nyata, dwibahasa ID/EN, 3 view, error 403–503 satu templat. (6) Tanpa bocoran infra. (7) Deliverable: 2 HTML mandiri, dokumen ini, PNG desktop/mobile/404/state interaktif/state gerak, commit+push `r5`. (8) `main` & deploy tidak disentuh.

---

## 1. Konsep — satu kalimat, dan kenapa ini yang dipilih

**Situs adalah peta laut (chart) milik penjaga jalur: hero = peta dengan rute enam pelabuhan yang menggambar diri, 4 angka CV = *sounding*, pengalaman = *log pelayaran* yang tergambar saat digulir, keahlian = *lapisan peta* ENC yang bisa dinyalakan, proyek = *pelabuhan* di peta + kartu rute, sertifikat = *piagam* berstempel, pendidikan/bahasa = *nota* peta, kontak = *manifes*, dan 403–503 = **TERRA INCOGNITA / rute putus**.**

Kenapa konsep ini yang berdiri (bukan varian lain):

| Kandidat internal | Kenapa tidak / kenapa ini |
|---|---|
| Peta sebagai hero saja (peta hias, seksi lain tetap kartu generik) | Itu tetangga terdekat `PETA LAPISAN` (riset §2.3) — peta cuma satu seksi. Di sini peta **mengikat semua permukaan**: satuan (nm/derajat), kosakata (sounding, log, pelabuhan, piagam, nota, manifes), dan **instrumen yang benar-benar bekerja** (pan/zoom, kompas ber-bearing, rute tergambar). |
| Peta harta karun / vintage (X, kompas raksasa, kertas terbakar) | Kitsch yang dilarang riset §3.7.1. Tidak ada satu pun ornamen tanpa fungsi: kompas menunjukkan bearing leg aktif; angka kedalaman adalah 4 angka CV. |
| Tema gelap "chartplotter malam" | Ditolak sebagai **default** (konsep terkunci: terang). Tabel warna malam **IHO S-52** tetap ada sebagai *toggle* 3 state (Terang/Senja/Malam) — autentik ECDIS, bukan dark-mode gaya-gayaan. |
| Ilustrasi peta bergaya 3D/isometrik | 2D datar (proyeksi skematis), 0 WebGL, 0 kanvas — beda dari seluruh r3/r4. |

Yang diambil dari riset (bahasa desain, bukan aset): palet vellum `#F3EAD6` + indigo `#17293D` + kuningan teks `#73541F` (riset §3.3), tiga family OFL (Marcellus/Barlow Semi Condensed/DM Mono, §3.4), gerak A-1/A-2/A-3/A-4 (§3.5), padanan permukaan §3.6.

**Kejujuran peta.** Peta itu **skematik** dan menyebut dirinya begitu dua kali (`PETA SKEMATIK · BUKAN UNTUK NAVIGASI` di catatan peta + footer). Satu-satunya koordinat nyata: Makassar `5°08′S 119°25′E` (asal rute, juga di header). Enam pelabuhan = enam proyek, posisinya simbolis; bearing dihitung dari koordinat peta skematik sendiri (0–359°, `atan2`) dan ditulis sebagai `BRG nnn° · leg/T-nn`. Tidak ada klaim geografi jaringan, tidak ada topologi infra.

---

## 2. Peta permukaan (objek → isi nyata)

| Permukaan | Objek peta | Isi nyata yang dipegang |
|---|---|---|
| Header | **title block + neatline**: nama, peran, koordinat, nav | `Muhammad Dasril Asdar` · `Teknisi jaringan & infrastruktur · Makassar` · `5°08′S · 119°25′E` |
| Hero | **judul peta + rute utama** (6 leg) + kompas + 6 pelabuhan | H1 `Menjaga jalur tetap terbuka`; ringkasan; CTA `Buka peta proyek` / `Lembar CV` |
| § 01 Sounding | 4 kartu angka ukur, tiap kartu = sounding + satuan + tautan sumber | `100+` titik CCTV · `20–40` kasus PC · `MTCNA` (No. 2602NA6309) · `3.61` IPK |
| § 02 Log pelayaran | jalur vertikal 6 waypoint (01–06) yang menggambar mengikuti gulir | 2020 SMK Muh. 2 Bontoala · 2022 EF SET C1 (66) · 2024 PT Sinar Galesong Pratama (2 poin) · 2025 Prima Karya · aktif (3 poin) · 2026 UM Makassar S1, IPK 3.61 · kini |
| § 03 Lapisan peta | 4 lapisan ENC (kepala lapisan = toggle) + 19 chip keahlian + angka proyek pemakai | 19 keahlian CV, 4 grup; chip → sorot proyek & pekerjaan |
| § 04 Pelabuhan | filter kategori + 6 kartu rute (T-01…T-06) + 6 tautan repo | Kedaiin POS · PC Monitor · Sceatt · Race Engineer · Code-Turnitin · Situs Portofolio |
| § 05 Piagam | 5 piagam berstempel, 6 tombol PDF | MTCNA · EF SET C1 · Oracle Academy (2 PDF) · Digitalent VSGA · Prokerna |
| § 06 Nota | catatan peta: ring IPK + 2 bar bahasa | UM Makassar (S1 Informatika, lulus Jan 2026, IPK 3.61) · SMK Muh. 2 Bontoala 2020 · Indonesia 100 · Inggris 66 (EF SET C1) |
| § 07 Sinyal & manifes | tabel manifes + kotak sinyal | `dasril.hasdar27@gmail.com`, CV PDF, `github.com/LIinz27`, Makassar |
| View `#proyek` | peta besar (garis rute 6 pelabuhan) + 6 uraian panjang + filter sama | 6 proyek + repo; klik pelabuhan/di garis → dialog |
| View `#cv` | **lembar rute (sailing directions)**: ringkasan, pengalaman, 5 proyek CV, 5 sertifikat, pendidikan/bahasa, kontak | setara satu lembar CV PDF |
| `r5-2-error.html` | **TERRA INCOGNITA / RUTE PUTUS** — satu templat, 6 kode (`?code=` / klik chip) | 403 area terlarang · 404 belum dipetakan · 410 dicoret (Notice to Mariners) · 500 suara kedalaman gagal · 502 stasiun pasang diam · 503 pelabuhan tutup |
| Palette `Ctrl+K` | indeks peta (41 entri) | 3 view + 8 bagian + 6 proyek + 19 keahlian + 5 sertifikat |

---

## 3. Token

Ditulis sebagai custom property di `r5a.css`. Tiga tabel warna (ECDIS day/dusk/night) = satu set token, di-override lewat `html[data-pal]`; 0 warna ad-hoc di luar token.

| Token | Terang (default) | Senja | Malam | Pakai |
|---|---|---|---|---|
| `--paper` | `#F3EAD6` | `#E7DABE` | `#0F1D2C` | latar |
| `--paper-2` | `#EADFC7` | `#DECFA9` | `#16283A` | kartu/panel |
| `--paper-3` | `#E0D2B4` | `#D2C199` | `#1D3348` | hover / baris terpilih |
| `--sea` | `#CCDAD4` | `#BFCFC8` | `#1B374B` | bidang air di peta |
| `--ink` | `#17293D` | `#17293D` | `#EFE4CC` | teks utama, garis utama |
| `--ink-2` | `#2E4257` | `#2E4257` | `#CFC4AC` | teks sekunder |
| `--muted` | `#515C69` | `#414C57` | `#A0AEBB` | label kecil, satuan |
| `--brass` | `#73541F` | `#6B4D1B` | `#D9AE5C` | aksen **teks** (tautan, nomor, koordinat) |
| `--brass-deco` | `#B08A3E` | `#A6853C` | `#B08A3E` | garis/ornamen **saja** (2,68:1 — dilarang untuk teks) |
| `--magenta` | `#8E2C49` | `#82263F` | `#E896A8` | tanda "rute putus", peringatan |
| `--ok` | `#2A5F47` | `#27573F` | `#6FC79B` | status hidup / aktif |
| `--edge` | `#857350` | `#6B5A38` | `#63819A` | border kontrol (≥3:1 di semua permukaan) |
| `--cta-bg` / `--cta-fg` | ink / paper | `#17293D` / `#E7DABE` | `#D9AE5C` / `#0F1D2C` | tombol primer |
| `--line` | `rgba(23,41,61,.22)` | `rgba(23,41,61,.24)` | `rgba(239,228,204,.24)` | hairline (dekoratif) |

Catatan: `--ok` terang di vellum = `#2A5F47` (bukan `#2E6A4F` dari riset) supaya lolos 4,5 juga di `--paper-3` (4,97). Font: Marcellus 400 (display) · Barlow Semi Condensed 400/500 (label+isi) · DM Mono 400/500 (koordinat, angka). Semua angka `font-variant-numeric: tabular-nums`. Marcellus tanpa bold (tak ada bold palsu; `font-synthesis` tidak dipakai), minimum 18 px, judul ≥ 26 px.

### 3.1 Tabel kontras (WCAG 2.x, dihitung dari hex — bukan dari piksel)

**Terang (default).** Latar terburuk untuk teks `muted`/`brass` = `--paper-3` (hover/pressed); teks di atas `--sea` hanya label peta muda.

| Teks | Latar | Rasio | ≥4,5 |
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
| ok `#2A5F47` | paper | **6,21** | ya |
| ok | paper-2 | **5,62** | ya |
| ok | paper-3 | **4,97** | ya |
| paper `#F3EAD6` | ink (tombol primer) | **12,35** | ya |
| edge `#857350` (border) | paper / paper-2 / paper-3 / sea | **3,84 / 3,48 / 3,08 / 3,19** | ≥3 ya |
| brass-deco `#B08A3E` | paper | 2,68 | **tidak — garis saja** |

**Senja.** `muted` → `#414C57`, `ok` → `#27573F`, `edge` → `#6B5A38`, `brass` → `#6B4D1B`.

| Teks | paper `#E7DABE` | paper-2 `#DECFA9` | paper-3 `#D2C199` | sea `#BFCFC8` |
|---|---|---|---|---|
| ink `#17293D` | 10,68 | 9,57 | 8,32 | 9,13 |
| ink-2 `#2E4257` | 7,46 | 6,69 | 5,82 | 6,38 |
| muted `#414C57` | 6,33 | 5,68 | 4,94 | 5,41 |
| brass `#6B4D1B` | 5,61 | 5,03 | **4,38 ✗** | 4,80 |
| magenta `#82263F` | 6,60 | 5,92 | 5,15 | 5,65 |
| ok `#27573F` | 6,02 | 5,40 | 4,69 | 4,93 |
| edge `#6B5A38` (border) | 4,82 | 4,33 | 3,76 | 4,13 |

Satu sel gagal (brass di paper-3, 4,38) → **ditutup aturan**: chip aktif & opsi palette terpilih memakai `--ink-2` untuk penghitung/ikon (`.chip[aria-pressed="true"] .chip-c` → 5,82; `.pal-o[aria-selected="true"] .pal-ic` → 5,82).

**Malam.** `ink` terang di latar indigo; `edge` → `#63819A`.

| Teks | paper `#0F1D2C` | paper-2 `#16283A` | paper-3 `#1D3348` | sea `#1B374B` |
|---|---|---|---|---|
| ink `#EFE4CC` | 13,50 | 11,90 | 10,28 | 9,82 |
| ink-2 `#CFC4AC` | 9,85 | 8,68 | 7,50 | 7,17 |
| muted `#A0AEBB` | 7,52 | 6,63 | 5,72 | 5,47 |
| brass `#D9AE5C` | 8,24 | 7,26 | 6,27 | 5,99 |
| magenta `#E896A8` | 7,59 | 6,69 | 5,76 | 5,50 |
| ok `#6FC79B` | 8,37 | 7,38 | 6,37 | 6,09 |
| paper (tombol) di brass | 8,24 | — | — | — |
| edge `#63819A` (border) | 4,17 | 3,67 | 3,17 | 3,03 |

Rasio terendah yang dipakai sebagai **teks** = **4,55** (muted di paper-3 terang). Border kontrol terendah 3,03. Semua pasangan dihitung ulang dari hex oleh skrip (toleransi 0,05); `--brass-deco` tidak pernah dipakai untuk teks.

---

## 4. Inventaris animasi

Kolom **RM** = perilaku saat `prefers-reduced-motion: reduce` (blok CSS global `*{animation:none!important;transition:none!important}` + `calm()` di JS; diukur: `.rv` opacity 0 = **0/42**, `.wi` bergeser = **0/46**, veil & peek `display:none`, angka final, rute penuh).

### 4.1 Sistem & gerak besar (khas peta)

| # | Komponen | Gerak | Properti | Durasi · easing | Pemicu | RM | a11y |
|---|---|---|---|---|---|---|---|
| 1 | **Rute utama** (hero) | **GERAK BESAR** — polyline 7 titik (Makassar → 6 pelabuhan) menggambar diri; tiap pelabuhan menyala saat rute tiba; kompas ikut ke bearing leg | `stroke-dashoffset` (`path.getTotalLength`) + kelas `.is-on` | 1.750 ms · easeInOutQuad; tiap waypoint menyala tepat di fraksi panjangnya | muat halaman | rute langsung penuh, semua `.is-on` | SVG `role=img` + aria-label yang menyebut urutan 6 pelabuhan |
| 2 | **Log pelayaran** (§ 02) | **GERAK BESAR scroll** — jalur vertikal menggambar mengikuti gulir; waypoint 01–06 menyala saat dilalui, satu `.is-cur` (sedang dibaca) | `stroke-dashoffset` diperbarui per frame gulir (path dibangun JS dari offset tiap entri → node selalu sejajar judul) | langsung · rAF | gulir (posisi seksi di viewport) | path penuh + semua node menyala, tanpa transisi | dekoratif (`aria-hidden`); teks entri lengkap |
| 3 | **Kompas ber-bearing** (peta) | jarum berputar ke bearing leg aktif / pelabuhan yang di-hover; angka `BRG nnn°` | `transform: rotate()` pada grup jarum; teks | lerp 0,16/frame (~350 ms ke target), tanpa easing kurva | muat (leg 01→06), hover/fokus pelabuhan | jarum tetap di utara; angka `000°`/leg tetap ditulis (dihitung sekali, statis) | angka bearing = teks biasa; kompas `aria-hidden` |
| 4 | **Pan/zoom peta + inersia** | seret = geser (`translate`), lepas = meluncur (`×0,93/frame`), zoom 100→240 % via `+ − reset` atau `+ − 0`, panah saat zoom; LOD: label isobath & angka 10/20/30 muncul saat zoom ≥135 % | `transform` pada `<g id="world">` (1 atribut/frame, bukan per-node) | inersia ×0,93/frame; zoom 1 langkah = 25 % | pointer (seret/klik), keyboard (`+ − 0` + panah), tombol | zoom/tombol tetap berfungsi, **tanpa** inersia; drag langsung ikut pointer | `.chart` = `tabindex=0` `role=group` + `aria-label` dwibahasa; tombol zoom 44 px berlabel |
| 5 | **Transisi view / bahasa (veil)** | lembar kertas peta turun menutup → isi ditukar → lanjut keluar | `translateY` (−101 % → 0 → 101 %) | 170 ms ease-in + 175 ms `cubic-bezier(.22,1,.36,1)` = **345 ms** | nav Beranda/Proyek/CV · tombol ID/EN | tanpa veil (instan) | `aria-current` pindah; fokus tak dicabut; label veil `aria-hidden` |
| 6 | **Split-text mask** (H1 ×3, H2 ×7) | kata dibungkus `.w` (overflow hidden) + `.wi` naik dari bawah | `transform: translateY(112% → 0)` | 800 ms `cubic-bezier(.22,1,.36,1)`, stagger 45 ms/kata | masuk viewport / ganti view | `transform:none` (langsung tampil) | kata tetap teks biasa (span), tanpa aria-hidden — urutan dibaca normal |
| 7 | **Reveal isi** (`.rv` ×42) + **garis seksi** (`.rule` ×7) | opacity + naik 14 px (`translate`, bukan `transform`); garis `scaleX 0→1` | `opacity`, `translate`, `transform` | 500 ms `var(--ease)`; garis 820 ms; delay 55 ms/anak (maks 6) | masuk viewport (dihitung per gulir, deterministik) · ganti view | opacity 1, garis penuh | — |
| 8 | **Ticker angka** (`.cnt` ×4: 100+ / 20 / 40 / 3.61) | count-up 0 → nilai | `textContent` + `tabular-nums` | 950 ms · easeOutCubic | masuk viewport (sekali) | nilai final langsung | angka asli sudah ada di HTML |
| 9 | **Ring IPK + bar bahasa** | `stroke-dashoffset` ring 3.61/4.00 (berisi teks `3.61`), bar 100 % & 66 % | `stroke-dashoffset`, `scaleX` | 1.100 ms / 900 ms `var(--ease)` | `.rv.in` leluhur | penuh | `role=progressbar` + `aria-valuenow` di bar; angka teks selalu ada |
| 10 | **Titik status hidup** (header §07, kicker hero, tag `aktif`) | denyut cincin 2,8 s (satu elemen) + status tautan nyata dari `navigator.onLine`/`online`/`offline` | `transform`+`opacity` (pseudo) / teks | 2,8 s `var(--ease)` infinite | loop ambient satu titik | `animation:none` (cincin hilang) | teks `TAUTAN UP` / `TAUTAN PUTUS` tetap; status `aria-live` saat berubah tidak dipaksakan (teks biasa) |
| 11 | **Progres baca** | garis 2 px di bawah header | `scaleX` | langsung · rAF | gulir | tanpa transisi | `aria-hidden` |

### 4.2 Fisika pointer (hanya pointer halus; di sentuh mati)

| # | Komponen | Gerak | Properti | Durasi · easing | Pemicu | RM | a11y |
|---|---|---|---|---|---|---|---|
| 12 | **Kartu sounding / proyek / piagam** | hover: angkat 3 px + skala 1,015; lepas: **spring** (overshoot) | `transform` (spring rAF: k 0,20/0,09, redaman 0,66/0,84) | masuk ±260 ms · lepas ±520 ms (terukur dari redaman) | `pointerenter/leave` (pointer halus) | tanpa transform | kartu tetap `article`/`a`; fokus keyboard tidak bergantung pada ini |
| 13 | **Peek peta** (cursor-follow) | jendela 286 px mengejar kursor (lerp 0,22/frame) menampilkan pratinjau rute: `T-nn · tahun · kategori`, judul, ringkasan, "klik untuk membuka rute" | `transform: translate3d` + `opacity` | posisi ± lerp 0,22/frame; muncul 160 ms | hover pelabuhan di peta / tombol pelabuhan di strip | tidak dibuat (`display:none`) | `aria-hidden`; isi sama dengan dialog; tidak menangkap pointer |
| 14 | Chip, filter, nav, tombol kecil | angkat 2 px / isi latar | `transform`, warna, border | 160–260 ms `var(--ease)` | hover / focus-visible | tanpa transisi | `:focus-visible` 2 px `--ink` |
| 15 | Tombol `.btn`, `.tbtn`, `.zctl` | tekan: turun 1 px | `transform` | 120 ms | `:active` | tanpa transform | target ≥44 px |
| 16 | Panah `→`/`↗` | geser 4 px | `transform` | 260 ms `var(--ease)` | hover tautan/tombol | mati | `aria-hidden` |

### 4.3 Halaman error

| # | Komponen | Gerak | Properti | Durasi · easing | Pemicu | RM | a11y |
|---|---|---|---|---|---|---|---|
| E1 | Rute 4 hop (ANDA → GERBANG → SITUS → HALAMAN) | garis menggambar sampai **hop gagal** lalu berhenti (sisa rute garis putus-putus); simpul terlewati menyala, simpul gagal dicincin magenta + tanda ×; area tak dikenal di-hatch `TERRA INCOGNITA` | `stroke-dasharray` (fraksi dari `CUM[stop]`), kelas `.is-on/.is-stop` | 900 ms · easeOutQuad | muat · ganti kode · **Putar ulang rute** | garis langsung pada fraksi akhir, tanpa animasi | engsel: teks `hop nn/04 · <akibat>` di `role=status aria-live=polite`; chip kode `aria-pressed` |
| E2 | Peta error | `#erStop` (tanda ×) dipindah ke simpul berhenti | `transform: translate` | langsung | ganti kode | sama | — |
| E3 | Chip kode 403–503 (6) | ganti angka besar, judul, paragraf, status, posisi berhenti | teks + kelas | 900 ms gambar ulang | klik chip · `?code=` / `#kode` | tanpa animasi | tombol asli 44 px, `aria-pressed`, `role=status` |
| E4 | Tabel warna | token sama (Terang/Senja/Malam) | `data-pal` | 0 ms | klik | sama | `aria-pressed` |

---

## 5. Komponen interaktif (bukan animasi) — 26 baris

| # | Komponen | Perilaku (input → respons) | Bukti terukur |
|---|---|---|---|
| 1 | Nav 3 view | klik `Beranda/Proyek/CV` → tukar view + veil 345 ms + hash `#home/#proyek/#cv` | `view` berubah, `aria-current` pindah, `scrollY=0` |
| 2 | Ganti bahasa ID/EN | `data-l` swap lewat `html[lang]`, `<html lang>`, `<title>`, aria-label, status filter/keahlian, placeholder | `lang="en"`, H1 `Keeping the routes open`, status `6 projects shown · filter All` |
| 3 | Tabel warna ECDIS | 3 tombol Terang/Senja/Malam → `data-pal` di `<html>`; semua token ikut | `data-pal=night`, `bg rgb(15,29,44)` |
| 4 | Command palette `Ctrl/Cmd+K`, `/`, tombol Cari | 41 entri (3 view + 8 bagian + 6 proyek + 19 keahlian + 5 sertifikat), combobox+listbox, `<mark>`, ↑↓ Home End, Enter, Esc, focus trap, latar `inert` | buka → 41 opsi, fokus `palIn`, `inert=true`; `turnitin` → 1 hasil; Enter → dialog + `#proyek-code-turnitin`; Esc |
| 5 | Pelabuhan di peta | hover → peek + sorot + bearing; klik → dialog proyek; drag tidak memicu klik (`moved>5`) | `peek=true`, `brg 042°`, `leg T-03` |
| 6 | Strip 6 pelabuhan (di bawah peta) | hover/fokus → sorot node + peek; klik → dialog | 6 tombol 56 px, `aria` grup + label dwibahasa |
| 7 | Pan/zoom peta | seret/zoom/tombol/keyboard; LOD isobath | `z=150%`, `lod=true`, `world transform` berubah, drag → `translate(700 285)` |
| 8 | Kompas | jarum ke bearing leg aktif / pelabuhan hover | lihat #5 |
| 9 | Kartu sounding (4) | tautan ke seksi sumber; count-up sekali | `["100+","20–40","MTCNA","3.61"]` |
| 10 | Log pelayaran | scroll → path tergambar + node menyala; hover entri = band | `off=280` (52 %), 4 node on |
| 11 | Kepala lapisan ENC (4) | toggle tampil/sembunyi isi lapisan (`aria-pressed`) | 4 tombol 44 px |
| 12 | Chip keahlian (19) | `aria-pressed`; sorot proyek + pekerjaan pemakai, redupkan sisanya; status `aria-live`; memilih chip mereset filter ke Semua | `js` → 3 rel / 3 dim, `3 proyek · 0 pekerjaan disorot`; `cctv` → `0 proyek · 1 pekerjaan disorot`, 1 leg `.is-rel` |
| 13 | Filter kategori (5) — dua tempat (Beranda + Proyek) tersinkron | `aria-pressed`, kartu `hidden`, status `aria-live`, strip pelabuhan ikut redup | `python` → 2 kartu / 2 baris, `2 proyek ditampilkan · filter Python` |
| 14 | Kartu proyek | judul → dialog; repo = tautan nyata `target=_blank` | `Kedaiin POS`, hash `#proyek-kedaiin` |
| 15 | Dialog proyek | `role=dialog aria-modal aria-labelledby`, focus trap, Esc, latar `inert`, scroll lock, deep link `#proyek-<slug>`, **Salin tautan** + toast | Esc → modal tutup, hash kosong, `inert=false`; muat `#proyek-sceatt` → dialog + `Sceatt` |
| 16 | Dialog piagam | iframe PDF (`title`), tab berkas (Oracle 2 PDF, `aria-selected`), Unduh, Esc | 2 tab, `src` ganti `oracle-java-foundations.pdf` → `oracle-database-sql.pdf` |
| 17 | Tautan PDF (6) | `<a href>` asli (jalan tanpa JS) → dialog pratinjau | 6 tautan `assets/sertifikat/*.pdf` |
| 18 | Salin email | `navigator.clipboard` + fallback `execCommand`; label "Tersalin ✓" 1,8 s + toast `role=status aria-live=polite` | toast `Email disalin: dasril.hasdar27@gmail.com` |
| 19 | Unduh CV | `<a>` ke CV PDF (target `_blank`) | ada di manifes & CTA |
| 20 | Ring IPK / bar bahasa | SVG & bar dengan angka teks | `aria-valuenow=100 / 66` |
| 21 | Chip kode error (6) | klik → kode, judul, isi, hop, peta | `500` → `Suara kedalaman gagal.`, `hop 03/04 · gagal di hop 3`, 3 simpul on |
| 22 | Putar ulang rute | gambar ulang rute error | `stroke-dasharray=208.8, 393.6` saat mulai ulang |
| 23 | Kembali ke peta | `<a href="r5-2.html">` | ada |
| 24 | Tautan lompat `#s-*` | anchor nyata + `scroll-margin-top` | `#s-log` dst |
| 25 | Skip link | "Lewati ke isi" | ada, 1 fokus pertama |
| 26 | Status tautan | `navigator.onLine` + event `online/offline` | teks `TAUTAN UP/PUTUS` |

Semua kontrol = `<button>`/`<a href>` asli; `:focus-visible` 2 px `--ink`; target terukur (1280): tbtn 44 · lang 44 · nav 44 · chip 44 · fchip 44 · plink 44 · pcard-t 44 · pcard-repo 44 · copy 46 · btn 46 · ecode 44 · port 56 · layer-h 44 · zoom 44 · seg warna 44 · dlg-x 44 · pal-o 46 · **0 elemen < 44 px**.

---

## 6. Uji "bukan gimmick" (SIMPAN / PANGKAS)

| Usulan | Keputusan | Alasan (1 baris) |
|---|---|---|
| Rute menggambar saat muat | **SIMPAN** | Menunjukkan urutan 6 pelabuhan; setelah selesai berhenti (bukan loop). |
| Log pelayaran tergambar saat gulir | **SIMPAN** | Posisi baca di dalam riwayat 2020→kini; node sejajar entri (bukan hiasan). |
| Kompas ber-bearing | **SIMPAN** | Memberi bearing leg/pelabuhan yang sedang diperiksa — satu-satunya arah utara. |
| Pan/zoom + inersia + LOD | **SIMPAN** | Pengunjung bisa melihat peta lebih dekat (label kedalaman muncul) atau menjauh. |
| Tabel warna Terang/Senja/Malam | **SIMPAN** | Fitur ECDIS S-52 yang nyata (baca malam) + aksesibilitas; 0 KB JS tambahan. |
| Peek pratinjau rute | **SIMPAN** | Hemat satu klik/dialog; membawa isi (judul, ringkasan, kategori). |
| Count-up sounding | **SIMPAN** | Angka CV adalah isi; angka final sudah ada di HTML. |
| Denyut titik status (1 elemen, 2,8 s) | **SIMPAN (tipis)** | Menandai status hidup (`TAUTAN UP`, `aktif`); RM mematikannya. Bisa dicabut tanpa rusak baris lain. |
| Progres baca 2 px | **SIMPAN (tipis)** | Satu-satunya indikator posisi gulir di halaman sepanjang 5.000 px. |
| Kursor kustom ring / `cursor:none` | **PANGKAS** | Sudah dicabut sejak r2; peek membawa fungsi tanpa mengganti kursor. |
| Marquee koordinat / gelombang CSS loop | **PANGKAS** | Gerak terus-menerus tanpa info. |
| Parallax isobath saat gulir | **PANGKAS** | Menggeser garis di belakang teks = kontras turun; peta sudah punya gerak yang menjawab. |
| Tilt 3D kartu / ubin peta | **PANGKAS** | Memiringkan teks & garis peta menurunkan keterbacaan; lift+spring sudah cukup. |
| Magnet tombol CTA | **PANGKAS** | Tarikan tanpa informasi (sama dengan keputusan r3/r4). |
| Confetti / ledakan partikel di 404 | **PANGKAS** | 404 harus tenang: satu efek (rute putus), bukan perayaan. |
| Efek dunia-dongeng (X harta karun, jangkar berayun, kertas terbakar) | **PANGKAS** | Kitsch yang dilarang riset §3.7.1. |
| Form kontak palsu | **PANGKAS** | Tidak ada backend; `mailto:` + salin email = fungsi nyata. |
| Nomor sertifikat karangan | **PANGKAS** | Hanya `2602NA6309` (MTCNA) yang ada; sisanya nama berkas PDF. |
| Angka acak di peta (nm, POP, topologi infra) | **PANGKAS** | Hanya fakta CV; peta menyebut dirinya skematik. |

---

## 7. Library & lisensi

| Library | Versi | Lisensi | Ukuran | Catatan |
|---|---|---|---|---|
| **Tidak ada library JS** | — | — | 0 B | Semua gerak: CSS transition/animation + `requestAnimationFrame` + SVG `getTotalLength`/`getPointAtLength`. Tidak ada GSAP/ScrollTrigger/SplitText/Lenis/Three.js. |
| **Marcellus** (400) | latin subset, fontsource | SIL OFL 1.1 — `r5-2-src/fonts/OFL-marcellus.txt` | 14.220 B woff2 | display; 1 weight, tanpa bold |
| **Barlow Semi Condensed** (400, 500) | latin subset | SIL OFL 1.1 — `OFL-barlowsemicondensed.txt` | 22.256 + 21.508 B | label peta + isi; 2 weight |
| **DM Mono** (400, 500) | latin subset | SIL OFL 1.1 — `OFL-dmmono.txt` | 14.304 + 14.436 B | koordinat, angka tabular |
| `cdp_shot.mjs` (alat, bukan runtime) | — | internal | 9.643 B | tangkapan layar + bukti via CDP (Chromium headless) |

Font di-embed base64 di dalam CSS (tanpa jaringan saat `file://`); **tidak ada CDN, tidak ada `fetch`, tidak ada gambar eksternal**. Satu-satunya URL di HTML = tautan `a` (GitHub, CV PDF); iframe PDF relatif `../../assets/sertifikat/…` hanya dimuat saat dialog dibuka. Total 5 woff2 = 86.724 B.

---

## 8. Byte

| Bagian | `r5-2.html` | `r5-2-error.html` |
|---|---|---|
| Font base64 (5 woff2) + `@font-face` | ±116,4 KB | ±116,4 KB |
| CSS (3 file: `r5a/b/c.css` 47,3 KB) | 47,3 KB | 47,3 KB |
| JS (`r5.js` 40.733 / `r5-err.js` 4.973) | 40,7 KB | 5,0 KB |
| Markup + SVG peta + JSON 2 bahasa + 2 view | ±108,8 KB | ±9,3 KB |
| **Total** | **313.168 B** | **178.025 B** |
| **gzip −9** | **129.068 B** | **102.797 B** |

Sumber di `docs/mockup/r5-2-src/`: `build_r5_2.py` 68.032 · `r5a.css` 14.836 · `r5b.css` 14.848 · `r5c.css` 17.589 · `r5.js` 40.733 · `r5-err.js` 4.973 · `fonts/` 86.724 + 3 `OFL-*.txt` · `cdp_shot.mjs` 9.643 · `jobs-final.json` (21 tangkapan). 21 PNG di `docs/mockup/shots/` total ±2,2 MB.

Banding: r4 = 298.682 B (GSAP core inline 72 KB). r5-2 sedikit lebih besar karena **5 font base64 (+116 KB)** dan 2 view + peta SVG di satu berkas, tapi **tanpa library** (−72 KB GSAP). Kalau nanti live, font bisa jadi berkas terpisah (cache) → halaman ±190 KB.

---

## 9. Bukti ukur (2026-12-30, Chromium 1208 headless, `r5-2-src/cdp_shot.mjs`)

| Uji | Hasil |
|---|---|
| Muat 1280×800 / 390×844 / 768 / 1024 — konsol | **0 error, 0 warning** (21 job, `logs: []` semua) |
| `scrollWidth − clientWidth` | 1280: **0** · 1024: **0** · 768: **0** · 390: **0** (beranda, `#proyek`, `#cv`, error) |
| Reveal setelah gulir penuh | `.rv` opacity 0 = **0/42** · `.wi` masih bergeser = **0/46** |
| Font | `document.fonts.status = loaded`; `H1` 2 baris, 54 px |
| Rute hero | setelah 4,5 s `stroke-dashoffset = 0`, 6 `.is-on`, `BRG 119° leg 06` |
| Log pelayaran | gulir 52 % → `dashoffset 280` (dari ±1.036), 4 node `.is-on`, 1 `.is-cur` |
| Palette | buka → **41** opsi, fokus `palIn`, `inert=true`; `turnitin` → 1 hasil; Enter → dialog `Code-Turnitin`, hash `#proyek-code-turnitin`, fokus `dlg-x`, palette tertutup; `proyek` → 2 hasil + 2 `<mark>`; ↑↓ `aria-activedescendant` pindah; Esc menutup |
| Dialog proyek | `Kedaiin POS` → hash `#proyek-kedaiin`, `inert=true`; Esc → hash kosong, `inert=false`, `body.className=''` |
| Deep link | muat `#proyek-sceatt` → dialog `Sceatt` langsung terbuka |
| Dialog piagam | 2 tab, `Oracle Academy`, iframe `oracle-java-foundations.pdf` → tab 2 → `oracle-database-sql.pdf`, `#certFile` ikut |
| Filter Python | Beranda 2 / Proyek 2, `aria-pressed` satu, status `2 proyek ditampilkan · filter Python` |
| Chip `JavaScript` | 3 kartu `.is-rel`, 3 `.is-dim`, 1 chip pressed, filter kembali Semua, status `3 proyek · 0 pekerjaan disorot` |
| Chip `CCTV/NVR` | 0 proyek, **1 pekerjaan** `.is-rel` (3 leg lain dim) → `0 proyek · 1 pekerjaan disorot` |
| Salin email | toast `Email disalin: dasril.hasdar27@gmail.com`, `aria-live=polite`, label `Tersalin ✓` |
| Zoom | 2× `+` → `150%`, `lod=true`, `world transform translate(600 260) scale(1.5) translate(-60260)`, `.iso-t` opacity 1; drag → `translate(700 285)` |
| Kompas/peek | hover pelabuhan 03 → peek `T-03 · 2026 · ANDROID / Sceatt / …`, `BRG 042°`, `leg T-03`, 1 `.wp.is-hov` |
| Tabel warna | `data-pal=night` → `rgb(15,29,44)`; `dusk` → `rgb(231,218,190)` |
| EN | `lang=en`, H1 `Keeping the routes open`, title `— Nautical chart`, status EN, veil kembali `display:none` |
| RM (`prefers-reduced-motion: reduce`) | `.rv` opacity 0 = **0** · `.wi` bergeser = **0** · veil/peek `display:none` · angka `100+` · rute `dashoffset 0` · log penuh |
| Error 403 | `Area terlarang.`, `hop 02/04 · ditahan di gerbang`, 2 simpul on, `#erStop translate(196 232)` |
| Error 500 | `Suara kedalaman gagal.`, `hop 03/04 · gagal di hop 3`, 3 simpul on |
| Error 404 | `Belum dipetakan.`, `hop 04/04 · berhenti sebelum halaman` |
| Putar ulang | `stroke-dasharray` mulai dari 208.8/393.6 → tergambar ulang |
| Target ≥44 px | semua kontrol terukur ≥44 (lihat §5) |

**Cek vision (21 PNG).** Desktop — 6 label pelabuhan terbaca, tidak menabrak garis (halo `--sea` pada label); kontrol baris peta bersih (tidak ada teks bocor dari atribut); hero dua kolom seimbang (meta di kiri). Mobile — header 2 baris (brand + ikon Cari + ID/EN; nav di bawah), peta ±116 px dengan nomor 01–06, tombol warna tidak terpotong, tidak ada overflow. Palette — hasil + `<mark>` garis bawah, baris terpilih `--paper-3` + rel kiri kuningan. Dialog proyek — judul/role/paragraf/tombol, latar `inert`. Piagam — PDF Oracle ter-render di iframe dengan 2 tab. 404/500 — `404` besar, 6 chip kode, 4 simpul hop, simpul gagal dicincin magenta, hatch `TERRA INCOGNITA`. Malam — hierarki tetap terbaca, latar & kartu ikut berganti (tidak ada panel tertinggal terang). CV — lembar dimulai dari header (nama, peran, kontak), tabel 150 px | isi. Log — jalur sejajar judul entri. CSS `r5a/b/c`: `transition:transform .01s linear` di kartu hanya penanda spring.

**Yang belum diverifikasi.** (a) Drag/pinch nyata di perangkat sentuh (mockup memakai `pointer:fine` → di sentuh inersia mati; belum diuji dengan jari). (b) Tabel warna di layar fisik (kontras dihitung dari hex; tidak ada tekstur di belakang teks — permukaan datar). (c) `?code=` untuk 6 kode di server (nginx `error_page`) — di luar lingkup desain. (d) Mode cetak (view CV belum punya `@media print`).

---

## 10. Bug yang ditemukan & diperbaiki selama pengerjaan

1. **Atribut `aria-label` berisi `<span data-l>`** (dari helper dwibahasa `L()` di dalam atribut) → teks bocor di toolbar peta ("Perkecil peta", `peta">`, `label warna peta (ECDIS)">`). Perbaikan: label dwibahasa ditulis statis di atribut (`"Perkecil peta / Zoom out"`), input pakai `data-pi/data-pe`; pemindai `HTMLParser` → 0 atribut yang memuat `<`.
2. **Seksi Beranda tanpa pembungkus `.wrap`** → seksi melebar penuh 1280 (tepi kiri/kanan mepet). Perbaikan: hero dan seksi dalam satu `<section class="view">`, tiap blok dalam `.wrap`.
3. **View Proyek/CV tidak pernah masuk DOM** (fungsi builder ada tapi lupa dipanggil) → 3 view baru lengkap setelah `page_main` menyusun `proyek_view()` + `cv_view()`.
4. **`<g id="world">` tidak ada** → pan/zoom bisu (`applyMap` null). Perbaikan: seluruh isi peta dibungkus `<g id="world">`, kompas di luar grup (tidak ikut zoom).
5. **H1 dwibahasa tercampur** (`terbukaKeeping the routes open`) — split membaca `textContent` induk. Perbaikan: `split()` memecah tiap `[data-l]` anak.
6. **Peek tidak muncul di headless** — `(pointer: fine)` = false (`pointer:none`). Perbaikan: `fine()` = `pointer:fine || pointer:none` (desktop tanpa info pointer tetap boleh; sentuh `coarse` tetap mati).
7. **Filter menghitung salah** (status `6 proyek ditampilkan` untuk Python) — `[data-cats]` ikut menghitung node strip. Perbaikan: hitung `.pcard` saja → 2.
8. **Chip keahlian setelah filter** membiarkan kartu `.is-rel` tetap `hidden` → status "3 proyek" tapi terlihat 0. Perbaikan: `setSkill()` mereset filter ke `all` dulu (seperti r4), status dipisah ke `skillStatus()`.
9. **Status filter/keahlian tidak ikut bahasa** setelah interaksi (textContent mengganti span dwibahasa). Perbaikan: `setLang` memanggil `applyFilter(S.filter, true)` + `skillStatus(S.skill)`.
10. **Nama node rail log tidak sejajar entri** — rail sticky 640 px dengan node tetap. Perbaikan: path & node dibangun JS dari `offsetTop` tiap `.leg` (S-kurva antar judul), lalu `stroke-dashoffset` mengikuti gulir; fallback statis tetap ada.
11. **RM: jalur log kosong** (progress 0 di atas) → di RM path penuh + semua node menyala (`-dashoffset = 0`).
12. **Navigasi hash `#cv` tidak menggulir ke atas** (tetap di posisi skroll job sebelumnya) → `hashRoute()` memanggil `scrollTo(0,0)` saat ganti view.
13. **Mobile: palet "SENJA" terpotong** — `chart-tools` menyusut (flex-shrink). Perbaikan: `flex:0 0 auto` pada anak, label WARNA + % zoom disembunyikan ≤560, tombol 40–44 px → `barOver=0`.
14. **Mobile: header 3 baris (142 px)** — brand + Cari + seg tidak muat satu baris. Perbaikan: ikon Cari saja (teks "Cari" disembunyikan ≤560), seg 40 px → header 106 px, peta terlihat di layar pertama.
15. **Mobile: hero tetap 2 kolom** (grid `.hero-top` tak pernah ditumpuk) → H1 4 baris, tombol 3 baris. Perbaikan: `grid-template-columns:1fr` ≤980.
16. **`&mdash;`/`&amp;` literal di palette** (entri JSON di-escape `mark()`). Perbaikan: entri memakai karakter Unicode asli (`—`, `·`, `&`).
17. **Kontras dusk satu sel gagal** — brass di paper-3 4,38 (chip aktif, opsi palette terpilih). Perbaikan: `.chip[aria-pressed=true] .chip-c` & `.pal-o[aria-selected] .pal-ic` memakai `--ink-2` (5,82).
18. **Target <44 px**: seg bahasa & warna 42, zctl 42, judul kartu proyek ±26, node strip 22 → semua dinaikkan ke 44 (node strip dapat lingkaran hit `r=24`).
19. **Label peta tertabrak garis** (isobath/grid di belakang `04`/`05`) → `paint-order:stroke; stroke:var(--sea)` 5 px (halo) pada `.wp-t`, `.wp-n`, `.orig-t`.
20. **Ring IPK tanpa track & tanpa angka** → track `var(--line)`, teks `3.61` di tengah cincin; bar bahasa track `var(--line)`.
21. **Tombol CTA di manifes menempel border** → `.manifest-cta` padding 12/14.
22. **Metrik kartu proyek terpotong** ("T-05" pecah baris) — stack panjang di baris atas → `white-space:nowrap`, stack dipindah ke footer kartu, glyph hias dibuang.
23. **Zoom % basi** setelah reset (`setZoom` early-return) → `zoomLabel()` dipanggil sebelum/ setelah.
24. **Kompas terlalu jauh (x=1000) di viewBox mobile** → viewBox mobile `40 56 880 300` + kompas `translate(790 282) scale(.66)`; label `MAKASSAR` disembunyikan di mobile (8 px tak terbaca).

---

## 11. Sanitasi infra (gate `docs/desain-r3-sanitasi.md` §2)

```bash
grep -rE 'VM10[0-9]|192\.168|Graf[a]na|Lok[i]|Besze[l]|9Rout[e]r|Jellyf[i]n|Tailscal[e]' \
  docs/mockup/r5-2.html docs/mockup/r5-2-error.html docs/mockup/r5-2-src/ docs/desain-r5-2.md | wc -l
# → 0
```

Pola tambahan dicek manual: `app-serve[r]`, `mon-serve[r]`, `ai-serve[r]`, `Verito[n]`, `i3-1010[5]`, `16 G[B]`, `Prometheu[s]`, `:20[0-9]{3}` → 0.

Yang **sengaja ada** (generik, sudah di CV/situs live): `Proxmox VE`, `nginx`, `Cloudflare Tunnel`, `MikroTik`, `MTCNA 2602NA6309`, `github/LIinz27`, `dasril.my.id`, email. Tidak ada IP, nomor VM, nama host, nama layanan internal, port, atau topologi jaringan di peta — peta hanya memuat 6 pelabuhan proyek + Makassar.

---

## 12. Yang ditolak (ringkas — detail §6)

Kursor kustom/`cursor:none` · marquee · parallax isobath · tilt 3D kartu/peta · magnet CTA · partikel/confetti 404 · ornamen dunia-dongeng (X, jangkar berayun, kertas terbakar) · form kontak palsu · nomor sertifikat karangan · angka nm/POP/topologi infra · WebGL/Three.js · Lenis/smooth-scroll · GSAP (tak perlu: semua gerak sudah tercapai dengan rAF sendiri, menghemat ±72 KB inline) · teks kuningan `#8A6A2E`/`#B08A3E` (4,20 / 2,68 — gagal, riset §3.7.4).

---

## 13. Status & berkas

**LOKAL saja.** Branch `r5` (dari `r4`), commit di-push ke `origin/r5`; **`main` tidak disentuh** (`origin/main` tetap `7169d9f`), **tidak ada deploy**, tidak ada perubahan nginx/tunnel. Semua berkas ada di repo proyek (salinan kerja di mesin build) dan sudah ada di origin.

| Berkas | Isi |
|---|---|
| `docs/mockup/r5-2.html` | Beranda + view Proyek + view CV, 1 berkas mandiri (313.168 B) |
| `docs/mockup/r5-2-error.html` | TERRA INCOGNITA / rute putus 403–503 (178.025 B) |
| `docs/mockup/r5-2-src/r5a.css` `r5b.css` `r5c.css` | token 3 palet + header/hero/peta · seksi · overlay/view/error/media/RM |
| `docs/mockup/r5-2-src/r5.js` `r5-err.js` | app (split, reveal, view, bahasa, palet, peta, kompas, rute, peek, filter, chip, dialog, palette, toast, log) · error |
| `docs/mockup/r5-2-src/build_r5_2.py` | konten CV nyata dwibahasa + peta SVG + perakit 2 halaman; `python3 build_r5_2.py ..` dari `r5-2-src/` |
| `docs/mockup/r5-2-src/fonts/*.woff2` + `OFL-*.txt` | 5 font OFL + lisensi |
| `docs/mockup/r5-2-src/cdp_shot.mjs` + `jobs-final.json` | alat + resep 21 tangkapan |
| `docs/mockup/shots/r5-2-*.png` | 21 PNG: `desktop` `mobile` `404` `404-mobile` `500` `palette` `palette-mobile` `dialog` `cert` `chip` `filter` `zoom` `peek` `night` `dusk` `log` `sounding` `proyek` `cv` `en` `rm` |
| `docs/desain-r5-2.md` | dokumen ini |

**Cara ulang.** `cd docs/mockup/r5-2-src && python3 build_r5_2.py ..`; `python3 -m http.server 8137` dari akar repo; `CHROME_BIN=<chromium> node cdp_shot.mjs jobs-final.json`.

---

## 14. Catatan penutup

- **Konsep 1 baris:** peta laut terang milik penjaga jalur — vellum + indigo + kuningan, rute enam pelabuhan yang menggambar diri, kompas ber-bearing, pan/zoom berinersia, 403–503 = terra incognita.
- **4 gerak kunci:** (1) rute hero menggambar 1,75 s + tiap pelabuhan menyala; (2) log pelayaran menggambar mengikuti gulir (node sejajar entri); (3) pan/zoom peta + inersia + LOD kedalaman, kompas ikut bearing leg/pelabuhan; (4) veil 345 ms untuk view/bahasa + tabel warna ECDIS Terang/Senja/Malam.
- **Yang paling mungkin diperdebatkan:** tabel warna 3 state (nambah tabel kontras) dan peek 286 px (menutupi sebagian peta saat hover). Keduanya independen — bisa dicabut tanpa merusak baris lain.
- **Status:** kandidat — menunggu penilaian Sir bersama kandidat 3 (`t_4a90c876`, KALIBER). Tidak di-merge, tidak di-deploy.
