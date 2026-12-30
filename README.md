# Portofolio

Situs portofolio pribadi **Muhammad Dasril Asdar** ([@LIinz27](https://github.com/LIinz27)) — teknisi jaringan & infrastruktur di Makassar yang juga menulis kode. Beranda, CV, dan halaman proyek; dua bahasa (Indonesia default, Inggris di `/en/`), desain gelap **KALIBER (r5-3)**: situs sebagai movement jam mekanis fiktif `CAL. DSR-01` — obsidian + champagne + ruby — di-host di homelab sendiri.

*Personal portfolio site of Muhammad Dasril Asdar ([@LIinz27](https://github.com/LIinz27)) — an IT support & network technician who also writes code. Bilingual Indonesian/English, Indonesian by default.*

## Stack

Situs statis: HTML pra-render penuh (konten terbaca tanpa JS) + satu file CSS + satu file JS, **0 library JS** (vanilla + rAF + SVG + CSS; tanpa CDN, tanpa WebGL). Font di-host lokal, tanpa teks base64 per halaman. Nol request ke domain luar, tanpa analytics, tanpa cookie. Rancangan ada di [`docs/desain-r5-3.md`](docs/desain-r5-3.md) (terpilih 2026-12-30), riset [`docs/riset-r5.md`](docs/riset-r5.md), kandidat lain [`docs/desain-r5-2.md`](docs/desain-r5-2.md) (tidak dipilih); dokumen desain lama (r2/r3/r4) tetap di `docs/` sebagai arsip.

## Prasyarat

- Untuk menjalankan situs: web server statis apa pun (contoh di bawah memakai **Python 3** stdlib).
- Untuk mengubah konten: **Python 3** (`tools/gen.py`). Tidak ada dependensi lain.

## Menjalankan lokal

Dari root repo:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

| Halaman | URL |
|---|---|
| Beranda ID | <http://localhost:8000/> |
| CV ID | <http://localhost:8000/cv/> |
| Proyek ID | <http://localhost:8000/proyek/> |
| Beranda EN | <http://localhost:8000/en/> |
| CV EN | <http://localhost:8000/en/cv/> |
| Proyek EN | <http://localhost:8000/en/projects/> |
| Halaman error | `/403.html` `/404.html` `/410.html` `/500.html` `/502.html` `/503.html` |

Pakai server, bukan `file://`: tautan dan aset memakai path akar (`/assets/...`, `/cv/`).

## Yang di web server

`index.html`, `cv/`, `proyek/`, `en/`, `403.html` `404.html` `410.html` `500.html` `502.html` `503.html`, `assets/`, `robots.txt`, `sitemap.xml`. Folder `docs/` dan `tools/` tidak dibutuhkan saat runtime.

Halaman error dilayani nginx lewat `error_page` (konfigurasi nginx diurus terpisah, lihat [`docs/DEPLOY.md`](docs/DEPLOY.md)):

```nginx
error_page 403 /403.html;
error_page 404 /404.html;
error_page 410 /410.html;
error_page 500 /500.html;
error_page 502 /502.html;
error_page 503 /503.html;
location ~ ^/(403|404|410|500|502|503)\.html$ { internal; }
```

## Desain — KALIBER (r5-3)

- Tema gelap saja (`color-scheme: dark`): token obsidian `#0A0A0C` + champagne `#D4BC8B` + ruby `#B4253B` di `assets/css/kaliber.css`.
- Font Bodoni Moda (400/600) + Bodoni Moda SC + JetBrains Mono + Geist, lokal di `assets/fonts/` (SIL OFL 1.1, lisensi `OFL-*.txt`).
- Interaksi (`assets/js/kaliber.js`): dial escapement sinkron waktu nyata WITA (28 800 A/h), gear train rail saat gulir, mahkota = gulir berinersia + réserve, exploded movement dua jembatan, 19 rubis keahlian (cross-highlight ke komplikasi & jembatan), filter komplikasi, dialog proyek + deep-link `#proyek-<slug>` + salin tautan, dialog sertifikat (iframe PDF + tab berkas + unduh), loupe hover (pointer fine), command palette `Ctrl/Cmd+K` / `/` (42 entri), view Beranda/Proyek/CV + ganti bahasa ID/EN dengan veil 340 ms, salin email + toast `aria-live`.
- Navigasi tetap jalan tanpa JS: nav memakai URL halaman asli (`/proyek/`, `/en/cv/`, …), pemilih bahasa tautan biasa; dengan JS, tukar view/bahasa terjadi di tempat (URL di-`pushState`, `canonical`/`hreflang` ikut diperbarui).
- **Reduced motion**: semua gerak mati (`html.js .rv` terlihat, veil/loupe/rail hilang, jam terisi sekali di waktu benar, jembatan statis terangkat), isi tetap utuh.
- Halaman error: satu templat CALIBRE NOT FOUND untuk 403–503 (`assets/js/kaliber-err.js`) — dial berhenti, gigi macet, chip 6 kode + `?code=`, tombol putar ulang mesin, `noindex`. Tanpa JS tetap terbaca.
- Tanpa JS: semua konten, tautan repo, dan 6 PDF `assets/sertifikat/` tetap ada di HTML.

## Build

Tidak wajib build untuk menjalankan situs — HTML hasil generate ikut repo. Satu skrip di [`tools/`](tools/README.md):

```bash
python3 tools/gen.py        # tulis ulang 6 halaman + 6 halaman error dari satu sumber konten
```

Cek cepat bahwa semua halaman hidup (jalankan dev server dulu di terminal lain):

```bash
for p in / /cv/ /proyek/ /en/ /en/cv/ /en/projects/; do
  printf '%s %s\n' "$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8000$p)" "$p"
done
```

## Struktur folder

```
portofolio/
├── index.html           # beranda ID
├── cv/, proyek/         # halaman CV & proyek ID (index.html masing-masing)
├── en/                  # beranda, cv/, projects/ — versi Inggris
├── 403.html 404.html 410.html 500.html 502.html 503.html  # halaman error (path akar, dua bahasa)
├── assets/
│   ├── css/kaliber.css  # token KALIBER + @font-face + seluruh gaya (halaman + error)
│   ├── js/kaliber.js    # interaksi halaman utama (vanilla, tanpa library)
│   ├── js/kaliber-err.js# halaman error: ganti kode, putar ulang mesin, bahasa
│   ├── fonts/           # Bodoni Moda, Bodoni Moda SC, JetBrains Mono, Geist + lisensi OFL
│   ├── cv/              # PDF CV
│   ├── sertifikat/      # PDF bukti sertifikat
│   └── favicon.svg
├── tools/               # gen.py, deploy.sh, README
├── robots.txt
├── sitemap.xml
└── docs/                # spec, ADR, desain, riset, mockup (bukan bagian runtime)
```

## Aset CV

PDF CV ada di `assets/cv/cv-dasril-2026-12.pdf` dan disajikan apa adanya. Untuk menggantinya, timpa file itu dengan nama yang sama. Kalau nama file berubah, ubah `CV_PDF` di `tools/gen.py` lalu jalankan `python3 tools/gen.py`. Isi halaman CV HTML harus diperbarui di commit yang sama supaya angka dan isinya tidak berbeda dari PDF (ADR-05).

## Bahasa ID / EN

Dua halaman statis terpisah (ID di `/`, EN di `/en/`) dengan `hreflang` id/en/x-default dan canonical absolut per halaman; pemilih bahasa tanpa JS = tautan biasa ke halaman pasangannya. Isi kedua bahasa disimpan berdampingan di `tools/gen.py` (span `data-l="id"` / `data-l="en"`); `html[lang]` menyembunyikan bahasa yang tidak aktif. Dengan JS, ganti bahasa/view terjadi di tempat tanpa reload (veil 340 ms) dan URL ikut di-`pushState` ke path yang benar, jadi tombol Back peramban tetap bekerja.
