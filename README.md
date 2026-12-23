# Portofolio

Situs portofolio pribadi **Muhammad Dasril Asdar** ([@LIinz27](https://github.com/LIinz27)) — teknisi jaringan & infrastruktur di Makassar yang juga menulis kode. Isinya beranda, CV, dan halaman proyek terkurasi; dua bahasa (Indonesia default, Inggris di `/en/`), dua mode tampilan (terang/gelap), dan di-host di homelab sendiri.

*Personal portfolio site of Muhammad Dasril Asdar ([@LIinz27](https://github.com/LIinz27)) — an IT support & network technician who also writes code. Bilingual Indonesian/English, Indonesian by default.*

## Stack

Situs statis murni: HTML + satu file CSS + satu file JS vanilla, tanpa framework, tanpa dependensi, tanpa build step (ADR-01, ADR-07, ADR-08). Dua mode terang/gelap memakai satu set variabel warna semantik dengan dua palet dan satu tombol toggle (ADR-09); bilingual memakai dua halaman statis per bahasa (ADR-03). Nol request ke domain luar saat halaman dimuat, tanpa analytics, tanpa cookie. Keputusan lengkap ada di [`docs/adr.md`](docs/adr.md), spesifikasi di [`docs/spec.md`](docs/spec.md), keputusan visual di [`docs/design.md`](docs/design.md).

## Prasyarat

- **Nol dependensi**: tanpa Node, npm, `node_modules`, atau toolchain build.
- Untuk membuka lokal: **Python 3** (memakai `http.server` dari pustaka standar) atau web server statis lain.
- Untuk mengubah: editor teks biasa. Font WOFF2 beserta lisensi OFL-nya sudah ada di repo.

## Menjalankan lokal

Dari root repo:

```bash
python3 -m http.server 8000 --bind 127.0.0.1
```

Lalu buka <http://localhost:8000/>:

| Halaman | URL |
|---|---|
| Beranda ID | <http://localhost:8000/> |
| CV ID | <http://localhost:8000/cv/> |
| Proyek ID | <http://localhost:8000/proyek/> |
| Beranda EN | <http://localhost:8000/en/> |
| CV EN | <http://localhost:8000/en/cv/> |
| Proyek EN | <http://localhost:8000/en/projects/> |
| Halaman 404 (uji manual) | <http://localhost:8000/404.html> |

Hentikan dengan Ctrl+C.

Pakai server, bukan `file://`: tautan antar-halaman memakai path folder (`cv/`, `en/`) dan `404.html` memakai path akar (`/assets/...`), jadi `index.html` yang dibuka langsung dari disk tidak lengkap.

## Build

Tidak ada langkah build dan tidak ada output build terpisah: file sumber = file yang disajikan. Yang perlu ada di web server: `index.html`, `cv/`, `proyek/`, `en/`, `404.html`, `assets/`, `robots.txt`, `sitemap.xml`. Folder `docs/` hanya catatan dan tidak dibaca saat runtime.

Cek cepat bahwa semua halaman hidup (jalankan dev server dulu di terminal lain):

```bash
for p in / /cv/ /proyek/ /en/ /en/cv/ /en/projects/; do
  printf '%s %s\n' "$(curl -s -o /dev/null -w '%{http_code}' http://127.0.0.1:8000$p)" "$p"
done
```

Semua baris harus `200`.

## Struktur folder

```
portofolio/
├── index.html           # beranda ID
├── cv/, proyek/         # halaman CV & proyek ID (index.html masing-masing)
├── en/                  # beranda, cv/, projects/ — versi Inggris
├── 404.html             # halaman 404 kustom (path akar, hanya ID)
├── assets/
│   ├── css/site.css     # variabel warna dua mode + seluruh gaya
│   ├── js/site.js       # mesin animasi vanilla + toggle mode
│   ├── fonts/           # 3 WOFF2 + lisensi OFL
│   ├── cv/              # PDF CV
│   └── favicon.svg
├── robots.txt
├── sitemap.xml
└── docs/                # spec, ADR, desain, mockup (bukan bagian runtime)
```

## Aset CV

PDF CV ada di `assets/cv/cv-dasril-2026-12.pdf` dan disajikan apa adanya — repo ini tidak membuat ulang PDF-nya. Untuk menggantinya, timpa file itu dengan nama yang sama. Kalau nama file berubah, ubah tautannya di empat file: `index.html`, `cv/index.html`, `en/index.html`, `en/cv/index.html`. Isi halaman CV HTML (`cv/index.html`, `en/cv/index.html`) harus diperbarui di commit yang sama supaya angka dan isinya tidak berbeda dari PDF (ADR-05).

## Bahasa ID / EN

Bukan toggle: bahasa adalah dua halaman statis terpisah (ID di `/`, EN di `/en/`) dan pemilih bahasanya tautan biasa. Mengubah isi berarti menyunting versi ID dan EN-nya; struktur keduanya harus tetap sama (paritas section, tautan, dan kartu diukur sebagai gerbang G-01).

## Mode terang / gelap

Satu tombol toggle di navbar. Default ikut `prefers-color-scheme` OS; pilihan pengguna disimpan di `localStorage` (kunci `premium-theme`) dan dipasang skrip inline di `<head>` sebelum halaman dicat. Nilai variabel warna ada di `assets/css/site.css` (`:root` untuk terang, `[data-theme="dark"]` untuk gelap); komponen tidak boleh memakai hex khusus mode.

## Catatan

`robots.txt` dan `sitemap.xml` masih memakai origin LAN `192.168.11.101` sampai domain tetap diputuskan (ADR-06).
