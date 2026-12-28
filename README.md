# Portofolio

Situs portofolio pribadi **Muhammad Dasril Asdar** ([@LIinz27](https://github.com/LIinz27)) — teknisi jaringan & infrastruktur di Makassar yang juga menulis kode. Beranda, CV, dan halaman proyek terkurasi; dua bahasa (Indonesia default, Inggris di `/en/`), desain terang **TERANG CAIR+**, di-host di homelab sendiri.

*Personal portfolio site of Muhammad Dasril Asdar ([@LIinz27](https://github.com/LIinz27)) — an IT support & network technician who also writes code. Bilingual Indonesian/English, Indonesian by default.*

## Stack

Situs statis: HTML pra-render penuh (konten terbaca tanpa JS) + satu file CSS + satu file JS, tanpa framework. Interaksinya memakai library yang di-vendor ke `assets/vendor/` (tanpa CDN saat runtime): GSAP core + ScrollTrigger + SplitText; kanvas medan cair ditulis sendiri (~4 KB WebGL mentah). Nol request ke domain luar, tanpa analytics, tanpa cookie. Keputusan lama ada di [`docs/adr.md`](docs/adr.md), [`docs/spec.md`](docs/spec.md), [`docs/design.md`](docs/design.md); spesifikasi r2-3+ di [`docs/desain-r2-plus.md`](docs/desain-r2-plus.md).

## Prasyarat

- Untuk menjalankan situs: web server statis apa pun (contoh di bawah memakai **Python 3** stdlib).
- Untuk mengubah konten/aset: **Python 3** (`tools/gen.py`); Node + npm hanya kalau membangun ulang library (`tools/build-vendor.sh`).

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

## Desain — TERANG CAIR+ (r2-3+)

- Tema terang saja: token gading/teal/amber di `assets/css/site.css` (`color-scheme: light`), kanvas WebGL medan cair penuh di belakang (`assets/js/fl.js`: scroll → `uP`, pointer → `uPtr`, klik → ripple `uRip`).
- Font Space Grotesk (variable) + IBM Plex Mono 500, lokal di `assets/fonts/` (OFL).
- Interaksi (`assets/js/site.js`): reveal nama per huruf (SplitText), tombol magnet, progress baca + scrollspy, count-up statistik, filter chip + dialog detail proyek + deep-link `#proyek-<slug>`, dialog pratinjau PDF sertifikat, chip keahlian → sorot proyek, garis waktu pengalaman (ScrollTrigger), command palette (Ctrl/Cmd+K, `/`, Esc), salin email + toast `aria-live`, kursor cincin (`pointer:fine`), konsol infra, view transition lintas-halaman.
- **Fallback**: layar <768 px, `prefers-reduced-motion: reduce`, atau WebGL gagal → kanvas disembunyikan, latar gradien CSS statis, tanpa kursor/magnet/tilt, tanpa `.rv`; tanpa JS semua konten & tautan PDF tetap jalan.
- Halaman error: satu templat untuk 6 kode, dua bahasa (tombol ID/EN, ID default), traceroute 5 hop yang bisa diputar ulang (`assets/js/err.js`), hop berhenti sesuai kode; medan cair membeku di satu titik per kode. `noindex`, tanpa JS tetap terbaca.

## Build

Tidak wajib build untuk menjalankan situs — hasil build ikut repo. Dua skrip di [`tools/`](tools/README.md):

```bash
python3 tools/gen.py        # tulis ulang 6 halaman + 6 halaman error dari satu sumber konten
bash tools/build-vendor.sh  # bangun ulang assets/vendor/ (butuh Node + npm)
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
│   ├── css/site.css     # token r2-3+ + seluruh gaya (halaman + error)
│   ├── js/fl.js         # shader WebGL medan cair (raw, ~4 KB)
│   ├── js/site.js       # interaksi halaman (GSAP + ScrollTrigger + SplitText)
│   ├── js/err.js        # halaman error: ganti bahasa + traceroute replay
│   ├── vendor/          # GSAP + ScrollTrigger + SplitText + lisensi
│   ├── fonts/           # Space Grotesk (variable) + IBM Plex Mono 500 + lisensi OFL
│   ├── cv/              # PDF CV
│   ├── sertifikat/      # PDF bukti sertifikat
│   └── favicon.svg
├── tools/               # gen.py, build-vendor.sh, README
├── robots.txt
├── sitemap.xml
└── docs/                # spec, ADR, desain, mockup (bukan bagian runtime)
```

## Aset CV

PDF CV ada di `assets/cv/cv-dasril-2026-12.pdf` dan disajikan apa adanya. Untuk menggantinya, timpa file itu dengan nama yang sama. Kalau nama file berubah, ubah `CVPDF` di `tools/gen.py` lalu jalankan `python3 tools/gen.py`. Isi halaman CV HTML harus diperbarui di commit yang sama supaya angka dan isinya tidak berbeda dari PDF (ADR-05).

## Bahasa ID / EN

Bukan toggle: bahasa adalah dua halaman statis terpisah (ID di `/`, EN di `/en/`) dan pemilih bahasanya tautan biasa. Isi kedua bahasa disimpan berdampingan di `tools/gen.py`; struktur keduanya harus tetap sama (paritas section, tautan, dan kartu diukur sebagai gerbang G-01).
