# Portofolio

Situs portofolio pribadi **Muhammad Dasril Asdar** ([@LIinz27](https://github.com/LIinz27)) — teknisi jaringan & infrastruktur di Makassar yang juga menulis kode. Beranda, CV, dan halaman proyek terkurasi; dua bahasa (Indonesia default, Inggris di `/en/`), tema gelap **KONSTELASI HOP**, di-host di homelab sendiri.

*Personal portfolio site of Muhammad Dasril Asdar ([@LIinz27](https://github.com/LIinz27)) — an IT support & network technician who also writes code. Bilingual Indonesian/English, Indonesian by default.*

## Stack

Situs statis: HTML pra-render penuh (konten terbaca tanpa JS) + satu file CSS + satu file JS, tanpa framework. Interaksinya memakai library yang di-vendor ke `assets/vendor/` (tanpa CDN saat runtime): GSAP core + ScrollTrigger + SplitText, Lenis, dan Three.js yang di-bundle tree-shake khusus kanvas topologi hero. Nol request ke domain luar, tanpa analytics, tanpa cookie. Keputusan lama ada di [`docs/adr.md`](docs/adr.md), [`docs/spec.md`](docs/spec.md), [`docs/design.md`](docs/design.md); desain K1 di [`docs/desain-interaktif.md`](docs/desain-interaktif.md) §2.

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

## Desain — KONSTELASI HOP (K1)

- Tema gelap saja (token P4 Charcoal Ivory di `assets/css/site.css`, `color-scheme: dark`). Tidak ada toggle terang/gelap.
- Hero beranda: kanvas Three.js topologi 3D (6 node, 300 titik debu). Kursor mengarahkan kamera; gulir = pin 140% + dolly kamera + hop 1/6 → 6/6 dengan panel fakta. Judul seksi dipecah per kata (SplitText), seksi muncul saat digulir, kartu proyek tilt, marquee stack, kursor cincin, veil transisi antar halaman.
- **Fallback**: layar <980 px, `prefers-reduced-motion: reduce`, WebGL gagal, atau JS mati → topologi SVG statis (vertikal di ponsel), semua konten tampil normal, tanpa kursor kustom. Three.js hanya diunduh kalau kanvas benar-benar dipakai.
- Halaman error: satu templat untuk 6 kode, dua bahasa (tombol ID/EN), traceroute 6 hop yang berhenti di hop sesuai kode, satu efek dash + tombol "Matikan efek". `noindex`, tanpa JS tetap terbaca.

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
│   ├── css/site.css     # token K1 + seluruh gaya (halaman + error)
│   ├── js/site.js       # WebGL, pin/scroll, veil, kursor, tilt
│   ├── vendor/          # GSAP + ScrollTrigger + SplitText, Lenis, Three (bundle) + lisensi
│   ├── fonts/           # 3 WOFF2 + lisensi OFL
│   ├── cv/              # PDF CV
│   ├── sertifikat/      # PDF bukti sertifikat
│   └── favicon.svg
├── tools/               # gen.py, build-vendor.sh, three-entry.js, README
├── robots.txt
├── sitemap.xml
└── docs/                # spec, ADR, desain, mockup (bukan bagian runtime)
```

## Aset CV

PDF CV ada di `assets/cv/cv-dasril-2026-12.pdf` dan disajikan apa adanya. Untuk menggantinya, timpa file itu dengan nama yang sama. Kalau nama file berubah, ubah `CVPDF` di `tools/gen.py` lalu jalankan `python3 tools/gen.py`. Isi halaman CV HTML harus diperbarui di commit yang sama supaya angka dan isinya tidak berbeda dari PDF (ADR-05).

## Bahasa ID / EN

Bukan toggle: bahasa adalah dua halaman statis terpisah (ID di `/`, EN di `/en/`) dan pemilih bahasanya tautan biasa. Isi kedua bahasa disimpan berdampingan di `tools/gen.py`; struktur keduanya harus tetap sama (paritas section, tautan, dan kartu diukur sebagai gerbang G-01).
