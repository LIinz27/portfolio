# Design — Situs Portofolio Muhammad Dasril Asdar

| | |
|---|---|
| Versi | v1 — 2026-12-22 |
| Penulis | rupa (kartu `t_ca658ba8`) |
| Sumber kebenaran isi | `docs/spec.md`, `docs/adr.md`, CV `/home/liinz/vault/Projects/karier/cv/cv-dasril-2026-11.md` (status draf 2026-12-03) |
| Status | **3 arah visual siap dipilih Sir.** Belum ada arah yang dikunci. |
| Mockup | `docs/mockup/varian-1-topologi.html`, `varian-2-log-lapangan.html`, `varian-3-papan-sistem.html` |
| Screenshot | `docs/mockup/shots/` (3 varian × 2 viewport, 1440×900 dan 390×844) |

## 0. Brief, ditulis ulang 8 baris

1. Pembaca: perekrut HRD (10–30 detik: nama, posisi, lokasi, unduh CV) dan lead IT/infra (butuh bukti: sertifikasi, angka lapangan, proyek).
2. Nilai jual: teknisi jaringan & infrastruktur bersertifikat MTCNA yang juga menulis kode web.
3. Isi dari CV apa adanya: 100+ titik CCTV, 20–40 kasus PC, IPK 3.61, MTCNA 2602NA6309, 4 proyek — angka tidak dibulatkan.
4. Dua bahasa ID/EN (default ID); di mockup dipasang sebagai toggle JS; di situs final jadi dua halaman (ADR-03).
5. Tema gelap, satu warna aksen; tanpa foto (belum ada foto berizin); tanpa aset eksternal — nol request ke domain luar.
6. Yang diminta Sir: 2–3 varian yang **jelas berbeda**, gaya teknis-bersih, diagram jaringan sebagai hero, studi kasus lapangan, proyek kode.
7. Batasan teknis: HTML mandiri/CSS inline untuk review; final statis, terbaca tanpa JS, tanpa overflow 360–1920 px.
8. Keputusan rasa visual ada di Sir — dokumen ini menyediakan pilihan, bukan memilih.

## 1. Tiga arah visual

Ketiganya memakai **token dasar yang sama** (skala jarak, skala tipografi, peran warna, target sentuh 44 px) dan **isi yang sama** (satu sumber: `mockup/content.py`, pasangan string ID/EN). Yang berbeda adalah rasa: aksen, bentuk, dan cara navigasi.

| | V1 · Topologi | V2 · Log Lapangan | V3 · Papan Sistem |
|---|---|---|---|
| Rasa | modern-minimal, hijau sinyal | editorial, arang hangat + amber | teknis kaku, tinta biru + cyan |
| Warna aksen | `#5FE0A8` | `#FFB454` | `#6CC7FF` |
| Bentuk | radius 6/12/999, kapsul | radius 2/6/999, hampir siku | radius 0/2/999, siku |
| Navigasi | top bar sticky, 5 anchor | rail kiri 280 px sticky + dokumen | top bar statis, 5 anchor |
| Hero | split 7/5: nama + niche + CTA \| diagram topologi SVG (Internet → Router MikroTik MTCNA → Switch → CCTV 100+ / PC 20–40 / Server) | tipografi saja: nama, niche, CTA, 4 angka dalam satu baris bergaris | split 7/5: nama + niche + CTA \| panel spesifikasi 5 baris (Lokasi, Sertifikasi, Fokus, Juga, Pendidikan) |
| Signature | diagram topologi sebagai bukti, bukan hiasan | dokumen lapangan bergaris rambut, entri keahlian/pengalaman/proyek berbentuk kiri–kanan | panel data nyata di samping nama + grid sertifikasi 3 kolom |
| Paling cocok bila | Sir ingin langsung menunjukkan "ini orang jaringan" | Sir ingin terasa seperti dossier/dokumen kerja, tenang, tanpa kartu | Sir ingin kesan paling kaku/teknis dan ringkas (halaman 3.396 px vs 7.098 px di 1440) |
| Breakpoint | 980 / 640 | 1120 / 960 / 640 | 900 / 640 |
| Lebar konten | `--wrap: 1240px` | rail 280 + dokumen maks 1020 | `--wrap: 1240px` |

Tinggi halaman penuh (1440 px): V1 7.098 px · V2 7.092 px · V3 6.396 px. Di 390 px: 7.209 / 6.723 / 7.241 px.

**Rekomendasi rupa (bukan keputusan):** V1 paling cepat dibaca perekrut non-teknis karena diagram memuat angka CV sekaligus; V3 paling efisien. Pilihan tetap di Sir.

## 2. Token `:root`

Token **dasar** (sama di ketiga varian; sumber: `mockup/gen.py`, blok `V1_CSS` / `V2_CSS` / `V3_CSS`):

```css
:root{
  color-scheme: dark;

  /* tipografi */
  --font-sans:"Plus Jakarta Sans","Liberation Sans","DejaVu Sans",sans-serif;
  --font-mono:"DejaVu Sans Mono","Liberation Mono",monospace;
  --fs-1:0.8125rem;  /* 13px  label, meta */
  --fs-2:1rem;       /* 16px  body */
  --fs-3:1.25rem;    /* 20px  judul entri */
  --fs-4:1.625rem;   /* 26px  subjudul / thesis */
  --fs-5:2.5rem;     /* 40px  h2 seksi */
  --fs-6:3.5rem;     /* 56px  h1 (40px di ≤640) */
  --lh-tight:1.08;
  --lh-normal:1.6;
  --fw-regular:400;
  --fw-medium:500;
  --fw-bold:700;

  /* jarak (skala 4 → 8 → 12 → 16 → 24 → 32 → 48 → 64 → 96 → 128) */
  --space-1:4px;  --space-2:8px;  --space-3:12px; --space-4:16px; --space-5:24px;
  --space-6:32px; --space-7:48px; --space-8:64px; --space-9:96px; --space-10:128px;

  /* radius */
  --radius-1:6px;    /* V1: 6px · V2: 2px · V3: 0px */
  --radius-2:12px;   /* V1: 12px · V2: 6px · V3: 2px */
  --radius-full:999px;
  --shadow-1:0 18px 40px rgba(0,0,0,.35); /* hanya V1 */
  --wrap:1240px;
}
```

Palet per arah (peran sama, nilai beda):

| Token | Peran | V1 Topologi | V2 Log Lapangan | V3 Papan Sistem |
|---|---|---|---|---|
| `--bg` | latar halaman | `#0A100E` | `#15110C` | `#0A111A` |
| `--bg-alt` | pita seksi selang-seling | `#0D1512` | `#1A150F` | `#0D1722` |
| `--surface` | panel/kartu | `#101916` | `#1E1811` | `#101A26` |
| `--surface-2` | state ditekan, latar chip | `#15211C` | `#262017` | `#16222F` |
| `--text` | teks utama | `#EAF2EC` | `#F6EEE1` | `#E8F1F8` |
| `--text-muted` | teks sekunder, label | `#A9BBB0` | `#C4B6A2` | `#A3B6C6` |
| `--line` | garis rambut 1 px | `rgba(214,240,228,.13)` | `rgba(246,238,225,.14)` | `rgba(232,241,248,.13)` |
| `--line-2` | garis kontrol (tombol ghost, toggle) | `rgba(214,240,228,.30)` | `rgba(246,238,225,.30)` | `rgba(232,241,248,.28)` |
| `--accent` | aksi utama, penanda aktif, tautan repo | `#5FE0A8` | `#FFB454` | `#6CC7FF` |
| `--accent-hover` | hover aksi utama | `#82E8BD` | `#FFC77D` | `#93D7FF` |
| `--accent-ink` | teks di atas aksen | `#052016` | `#1E1200` | `#03131F` |

Aturan pakai:
- Satu aksen saja per halaman; tidak ada warna kedua untuk dekorasi. Aksen hanya untuk: tombol primer, tombol bahasa aktif, penanda daftar (`,points li::before`), tautan repo, dan cincin fokus.
- Kedua font terpasang lokal di mesin (`fc-match "Plus Jakarta Sans"` → PlusJakartaSans-Regular.ttf, `DejaVu Sans Mono` → DejaVuSansMono.ttf). Tidak ada `@font-face` CDN; nol `<link>`/`<script src>` di ketiga file.
- `overflow-x: clip` di `html` dan `body`; `[hidden]{display:none!important}`; `:focus-visible{outline:2px solid var(--accent);outline-offset:3px}`; `@media (prefers-reduced-motion:reduce){…transition:none!important; animation:none!important; scroll-behavior:auto}`.

## 3. Enam komponen inti + semua state

Semua state sudah ada di CSS ketiga varian. Bukti terukur ada di §6.

### C1 — Tombol aksi `.btn` (`.btn-primary`, `.btn-ghost`)

Tinggi 48 px, padding-inline 24 px, `--fs-2` 700, radius: kapsul (V1, V2) / siku 2 px (V3).

| State | Primary | Ghost |
|---|---|---|
| default | `--accent` + `--accent-ink` | transparan, border `--line-2`, teks `--text` |
| hover | `--accent-hover` | border `--text` |
| active | `filter: brightness(.92)` | latar `--surface-2` |
| focus-visible | outline 2 px `--accent`, offset 3 px | sama |
| disabled | `--surface-2`, teks `--text-muted`, border `--line`, opacity .6, `cursor: not-allowed` | sama |

### C2 — Pemilih bahasa `.lang` > `.lang-btn` (ID / EN)

Dua tombol 44×44 px di dalam kapsul border `--line`; `role="group"`, `aria-label` diganti ID/EN oleh JS.

| State | Tampilan |
|---|---|
| default (tidak aktif) | transparan, teks `--text-muted` |
| hover | teks `--text` |
| aktif `[aria-pressed="true"]` | latar `--accent`, teks `--accent-ink` |
| active (ditekan) | `filter: brightness(.9)` |
| focus-visible | outline 2 px `--accent`, offset 3 px |
| disabled | opacity .45, `cursor: not-allowed` (aturan disiapkan; tidak dipakai di halaman) |

Perilaku: klik EN → `html[lang="en"]`, `aria-pressed` berpindah, `aria-label` elemen ber-`data-en-aria` ikut berganti (`Navigasi utama` → `Main navigation`, `Pilih bahasa` → `Choose language`). Klik ID → kembali. Diuji: `lang` `id → en → id`; `.l-en` berubah dari `display:none` menjadi terlihat.

### C3 — Item navigasi `.nav a` + tombol menu `.menu-btn` (mobile)

`min-height: 44px; min-width: 44px`; desktop horizontal (V1, V3) atau vertikal di rail (V2).

| State | Tampilan |
|---|---|
| default | teks `--text-muted` |
| hover | teks `--text` |
| active | teks `--accent` |
| focus-visible | outline 2 px `--accent`, offset 3 px |
| menu `[aria-expanded="true"]` | `#site-nav[data-open="true"]` tampil (`display:flex`), tombol memakai `--surface-2` saat ditekan |
| disabled | opacity .45, `cursor: not-allowed` |

Di ≤980 (V1) / ≤960 (V2) / ≤900 (V3): `.nav` tersembunyi, `.menu-btn` tampil 44 px, klik membuka daftar anchor; klik salah satu anchor menutup lagi. Terukur di 390 px: nav tertutup `display:none` → terbuka `display:flex`, tinggi 270 / 229 / 221 px.

### C4 — Tautan teks `.repo`, `.contact-mail`, `.contact-links a`, `.foot-links a`, `.rail-brand` / `.brand`

Target sentuh: semua `min-height: 44px`; `.brand` dan `.contact-mail` `display:flex; align-items:center` supaya tinggi 44 px meski teks satu baris.

| State | Tampilan |
|---|---|
| default | `--text` (email) atau `--accent` + underline (repo); footer `--text-muted` |
| hover | `--accent-hover` (repo) / `--accent` (email) / `--text` (footer) |
| active | `--text` (repo) / `--text` (email) |
| focus-visible | outline 2 px `--accent`, offset 3 px |
| wrap | `overflow-wrap: anywhere` untuk email/URL; di ≤640 `.contact-mail` turun ke `--fs-2` agar satu baris di 320–390 px |

### C5 — Tag stack `.stack li` (daftar teknologi)

`--fs-1`, border `--line`, radius `--radius-1`, padding 4×8 px. State: hanya tampil (non-interaktif) — tanpa hover/aktif supaya tidak terbaca seperti tombol. V3 memakai daftar in-line dengan pemisah `/`.

### C6 — Blok metrik `.stat` (V1, V2) / `.metric` (V3)

Angka `--font-mono`, `font-variant-numeric: tabular-nums`, `--fs-4`/`--fs-5`, label `--fs-1` `--text-muted`. 4 kolom di desktop, 2×2 di ≤640, dipisah garis rambut `--line`. Non-interaktif; tidak ada state hover.

### Pola daftar isi `.points li`

Bullet diganti garis 10×2 px `--accent` di kiri (`::before`), `padding-inline-start: 24px`, `line-height: 1.7`, lebar maks 62–64 ch (`text-wrap: pretty`).

## 4. Matriks state per layar

Mockup saat ini hanya **beranda** (satu layar). Halaman `/cv/` dan `/proyek/` menyusul setelah arah dipilih; komponennya sama (C1–C6), jadi matriks ini berlaku untuk ketiganya.

### Beranda — desktop (≥961 px)

| Elemen | default | hover | focus-visible | active | disabled | expanded | catatan |
|---|---|---|---|---|---|---|---|
| Brand / rail-brand | tampil | — (tidak ada style hover) | outline 2 px | — | — | — | 44 px tinggi |
| Nav anchor (5) | muted | teks terang | outline 2 px | aksen | — | — | V1 sticky, V3 statis, V2 rail |
| Tombol bahasa ID/EN | ID aktif | teks terang | outline 2 px | brightness .9 | disiapkan | — | `aria-pressed` |
| CTA primary "Unduh CV (PDF)" | aksen | aksen-hover | outline | brightness .92 | disiapkan | — | href `assets/cv/cv-dasril-2026-11.pdf` |
| CTA ghost "Lihat proyek" | border `--line-2` | border `--text` | outline | latar `--surface-2` | disiapkan | — | anchor `#proyek` |
| Tautan repo | aksen + underline | aksen-hover | outline | teks | — | — | Code-Turnitin tanpa tautan (spec §2) |
| Email | `--text` + underline aksen | aksen | outline aksen | teks | — | — | `mailto:` |

### Beranda — mobile (≤640 px)

| Elemen | default | hover | focus | active | expanded | catatan |
|---|---|---|---|---|---|---|
| Menu button | tampil 44 px | — | outline | `--surface-2` | `aria-expanded="true"` → nav `display:flex` | ≤980/960/900 px |
| Nav anchor | muted | — | outline | aksen | nav tertutup lagi setelah klik | vertikal, 44 px |
| Tombol bahasa | 44×44 | — | outline | brightness .9 | — | tetap di baris atas |
| CTA | full text, 48 px | — | outline | — | — | dua tombol boleh wrap |
| Email | `--fs-2`, satu baris 358 px | — | outline | — | — | turun dari 40 px → 16 px |

Bahasa: seluruh teks ID/EN ada di DOM sebagai pasangan `.l-id` / `.l-en`; `html[lang="en"]` menukar keduanya. Tanpa JS, teks ID tetap tampil (default) dan seluruh konten terbaca — hanya tombol toggle tidak berfungsi di mockup (di situs final toggle jadi tautan halaman, ADR-03).

## 5. Viewport target

| | Nilai |
|---|---|
| Rentang wajib (spec G-04) | 360 – 1920 px, tanpa overflow horizontal |
| Lebar uji | 360, 390, 768, 1024, 1280, 1440, 1920 |
| Screenshot serah | desktop 1440×900, mobile 390×844 (6 PNG) |
| Breakpoint V1 | ≤980 nav jadi menu, ≤640 skala turun (`--fs-5` 32, `--fs-6` 40) & grid 2 kolom |
| Breakpoint V2 | ≤1120 padding dokumen, ≤960 rail jadi bar atas, ≤640 satu kolom |
| Breakpoint V3 | ≤900 nav jadi menu + hero satu kolom, ≤640 grid metrik 2×2 |
| Tinggi konten | 1440: 6.396–7.098 px · 390: 6.723–7.241 px |

## 6. Checklist audit angka

Diukur di Chromium headless pada file lokal (bukan diklaim). Alat: `browser_exec` + CDP, `~/.hermes/profiles/rupa/bin/sloplint … --scope page --render`.

### 6.1 Kontras (WCAG 2.x, ambang AA: teks normal ≥ 4.5:1, besar ≥ 3:1)

| Pasangan | V1 | V2 | V3 |
|---|---|---|---|
| `--text` di `--bg` | 16.84 : 1 | 16.32 : 1 | 16.58 : 1 |
| `--text-muted` di `--bg` | 9.53 : 1 | 9.45 : 1 | 9.08 : 1 |
| `--text-muted` di `--surface` | 8.89 : 1 | 8.84 : 1 | 8.40 : 1 |
| `--text-muted` di `--surface-2` | 8.06 : 1 | 8.11 : 1 | 7.72 : 1 |
| `--accent` di `--bg` (tautan repo) | 11.63 : 1 | 10.66 : 1 | 10.15 : 1 |
| `--accent` di `--surface` | 10.84 : 1 | 9.97 : 1 | 9.39 : 1 |
| `--accent-ink` di `--accent` (tombol, toggle aktif) | 10.38 : 1 | 10.43 : 1 | 10.07 : 1 |
| `--text` di `--surface-2` | 14.24 : 1 | 14.01 : 1 | 14.09 : 1 |

Semua pasangan yang benar-benar dipakai ≥ 4.5:1; nilai terendah di seluruh matriks 7.72:1.

### 6.2 Target sentuh (ambang spec G-06: ≥ 44×44 px di 390 px)

| | V1 | V2 | V3 |
|---|---|---|---|
| Elemen `< 44 px` di 360, 390, 768, 1024, 1280, 1440, 1920 | 0 | 0 | 0 |
| Tombol bahasa | 44×44 | 44×44 | 44×44 |
| Tombol menu (390) | 69×44 | 69×44 | 69×44 |
| CTA primary | 174×48 | 174×48 | 174×48 |
| CTA ghost | 146×48 | 146×48 | 146×48 |
| Nav link terkecil (1440) | 52×44 | 231×44 | 52×44 |
| Email (390) | 358×19* | 358×18* | 358×19* |

\* Tinggi tinta; kotak kliknya 44 px (`display:flex; min-height:44px`).

### 6.3 Overflow horizontal (ambang spec G-04: `scrollWidth == clientWidth`)

| Lebar | 360 | 390 | 768 | 1024 | 1280 | 1440 | 1920 |
|---|---|---|---|---|---|---|---|
| V1 | 360/360 | 390/390 | 768/768 | 1009/1009 | 1265/1265 | 1425/1425 | 1905/1905 |
| V2 | 360/360 | 390/390 | 768/768 | 1009/1009 | 1265/1265 | 1425/1425 | 1905/1905 |
| V3 | 360/360 | 390/390 | 768/768 | 1009/1009 | 1265/1265 | 1425/1425 | 1905/1905 |

(angka = `scrollWidth / clientWidth`; di desktop 1024+ selisih 15 px dari `innerWidth` adalah lebar scrollbar, bukan overflow). Elemen dengan tepi kanan melewati viewport: **0** di ketiga varian.

### 6.4 Tipografi & kontrol (terukur dari `getComputedStyle`, 1440 / 390)

| | 1440 | 390 |
|---|---|---|
| h1 | 56 px / 700 / lh 60.48 | 40 px / 700 / lh 43.2 |
| h2 | 40 px / 700 / lh 43.2 | 32 px / 700 / lh 34.56 |
| Ukuran teks yang benar-benar dirender | 13, 16, 20, 26, 40, 56 px | 13, 16, 20, 26, 32, 40 px |
| Font family terpakai | Plus Jakarta Sans, DejaVu Sans Mono | sama |
| Radius terpakai | V1 6/12/999 · V2 2/999 · V3 2/999 px | sama |
| Warna teks unik | 4 per varian (text, muted, accent, accent-ink) | sama |

### 6.5 Fokus keyboard

`Tab` pertama di 1440 mendarat di tautan brand, `:focus-visible` cocok, outline `2px solid` warna `rgb(95,224,168)` (V1) / `rgb(255,180,84)` (V2) / `rgb(108,199,255)` (V3), `outline-offset: 3px`.

### 6.6 Gerbang hallmark `sloplint`

Perintah: `~/.hermes/profiles/rupa/bin/sloplint <file> --scope page --render` (tier teks + tier render, 1280×800 / 1440×900 / 1920×1080 + full 1440 + 375).

| File | FAIL | REFLEX | WARN | Catatan |
|---|---|---|---|---|
| `varian-1-topologi.html` | 0 | 0 | 3 | semua WARN gate 58 (floor) |
| `varian-2-log-lapangan.html` | 0 | 0 | 3 | semua WARN gate 58 (floor) |
| `varian-3-papan-sistem.html` | 0 | 0 | 3 | semua WARN gate 58 (floor) |

WARN 58 = gate **floor** (tidak bisa di-waive, tidak bisa ditutup tanpa memotong isi CV):
- 937 / 923 / 883 kata terlihat di halaman (batas 450) — akibat isi CV lengkap dua bahasa dalam satu DOM;
- satu layar 1440 memuat 91 / 92 / 93 kata (batas 80);
- paragraf hero 14 kata (batas 12) — teks ID + EN dihitung bersamaan.

Keputusan: isi CV tidak dipotong demi gate; WARN ini dicatat, bukan disembunyikan. Di situs final (satu bahasa per halaman, ADR-03) angka ini turun sendiri dan perlu diukur ulang.

### 6.7 Bukti lain

| Uji | Hasil |
|---|---|
| Request ke domain luar | 0 `<link>`, 0 `<script src>`, 0 `<img>`; tautan keluar hanya `github.com/LIinz27` (href, tidak dimuat) |
| Toggle bahasa | `lang` `id → en → id`; `aria-pressed` berpindah; `.l-en` tampil saat `en` |
| Menu mobile (390) | `data-open="false" → "true"`, `aria-expanded` `false → true`, nav 270 / 229 / 221 px |
| `prefers-reduced-motion` | `transition:none!important`, `scroll-behavior:auto` ada di tiap file |
| Ukuran HTML | 35.373 / 32.696 / 33.166 byte (self-contained, CSS inline) |
| Screenshot | 48–94 KB per PNG (6 file, 1440×900 & 390×844) |
| Angka CV | 100+, 20–40, 3.61, 2602NA6309, 66/100, 97 repo, <10 ms — disalin verbatim dari CV, tidak dibulatkan |

## 7. Serah terima ke implementer (kartu `t_b846d28c`)

1. **Arah visual dikunci oleh Sir dulu.** Jangan mulai dari varian yang belum dipilih; perbedaan antar varian ada di token warna/radius dan struktur navigasi (lihat §1), bukan di isi.
2. Ambil `:root` arah terpilih dari `docs/mockup/varian-N-*.html` apa adanya ke `assets/css/site.css`; jangan menulis ulang nilai hex/px.
3. Kelas komponen C1–C6 sudah bernama stabil (`.btn`, `.btn-primary`, `.btn-ghost`, `.lang`, `.lang-btn`, `.nav a`, `.menu-btn`, `.repo`, `.contact-mail`, `.stack li`, `.stat`/`.metric`, `.points li`) — bisa dipakai langsung.
4. Bilingual di situs final = dua HTML per halaman (ADR-03), bukan toggle JS. Tombol bahasa menjadi `<a>` biasa; hapus `SCRIPT` dan blok `.l-id/.l-en`; pastikan `html lang="en"` di halaman EN dan `hreflang` terpasang.
5. Path PDF yang dipakai di CTA: `assets/cv/cv-dasril-2026-11.pdf` (sesuai `docs/spec.md` §2 peta halaman).
6. Pertahankan: `overflow-x: clip`, `[hidden]{display:none!important}`, `:focus-visible`, target sentuh 44 px, satu sticky top saja (gate 56 sloplint menolak dua `position:sticky; top:0`).
7. `--font-sans` jatuh ke Liberation Sans/DejaVu Sans di mesin tanpa Plus Jakarta Sans — uji render ulang di VM103 sebelum menilai lebar teks.
8. Foto belum ada: jangan tambah gambar stok atau avatar. Bila nanti ada foto berizin, tempatnya di hero intro (bukan di diagram).

## 8. Yang belum diputuskan / terbuka

- **Arah visual:** pilihan Sir (lihat §1).
- **Halaman `/cv/` dan `/proyek/`:** belum dimockup; tunggu arah terpilih lalu turunkan dari komponen yang sama.
- **`Code-Turnitin` tanpa tautan repo** (spec §2) — kartu proyek tampil dengan keterangan "repo: Code-Turnitin", tanpa URL.
- **Meta title/description** belum ikut berganti saat toggle EN di mockup (satu `<head>`); di situs final tiap halaman punya `<title>` sendiri.
- **WARN 58 sloplint** — lihat §6.6; diukur ulang setelah bilingual dipisah per halaman.
