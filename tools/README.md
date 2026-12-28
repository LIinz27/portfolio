# tools/ — generator halaman + build library vendor

Runtime situs tetap statis: yang disajikan adalah HTML, CSS, JS, dan aset di repo apa adanya.
Dua skrip di sini hanya untuk mengubah isi/aset.

## gen.py — generator halaman

```bash
python3 tools/gen.py     # dari root repo; tanpa dependensi (Python 3 stdlib)
```

Menulis ulang 12 file dari satu sumber:

| Berkas | Isi |
|---|---|
| `index.html`, `en/index.html` | beranda ID / EN |
| `proyek/index.html`, `en/projects/index.html` | halaman proyek ID / EN |
| `cv/index.html`, `en/cv/index.html` | halaman CV ID / EN |
| `403.html` `404.html` `410.html` `500.html` `502.html` `503.html` | halaman error (dua bahasa dalam satu file, `noindex`) |

Isi halaman (`BODY`, konten dari r2-3+) dan templat ada di dalam `gen.py` (`UI`, `header`,
`overlay`, `ERR`, `ERR_UI`). Ubah teks di sana lalu jalankan ulang — jangan sunting HTML hasil generate.

## build-vendor.sh — library di `assets/vendor/`

```bash
bash tools/build-vendor.sh   # butuh Node + npm; hanya saat membangun ulang
```

| Berkas | Sumber | Lisensi |
|---|---|---|
| `gsap.min.js`, `ScrollTrigger.min.js`, `SplitText.min.js` | gsap@3.15.1 (dist resmi) | Standard "no charge" — `assets/vendor/LICENSE-gsap.txt` |

Shader medan cair (`assets/js/fl.js`) ditulis sendiri di repo (bukan library), ~4 KB.
Font lokal di `assets/fonts/` (OFL): Space Grotesk (variable 300–700) + IBM Plex Mono 500.
