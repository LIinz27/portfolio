# tools/ — generator halaman + deploy

Runtime situs tetap statis: yang disajikan adalah HTML, CSS, JS, dan aset di repo apa adanya.
Dua skrip di sini hanya untuk mengubah isi atau mengirim ke web server.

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

Tiap halaman utama memuat ketiga view (Beranda/Proyek/CV) dan dua bahasa dalam satu dokumen —
view/bahasa aktif ditentukan server lewat `<html lang data-view>` + atribut `hidden` — sehingga
tukar view/bahasa dengan JS tidak perlu reload, sementara tanpa JS tetap terbaca halaman yang benar.
Isi halaman (`STATS`, `SKILLS`, `PROJECTS`, `CERTS`, `JOBS`, `CV_PROJ`, `ERR_CODES`) dan templat
(`header_html`, `sections_html`, `proyek_view`, `cv_view`, `error_doc`, …) ada di dalam `gen.py`.
Ubah teks di sana lalu jalankan ulang — jangan sunting HTML hasil generate.

Aset statis yang dirujuk (bukan hasil generate): `assets/css/kaliber.css`, `assets/js/kaliber.js`,
`assets/js/kaliber-err.js`, `assets/fonts/*` — semua URL aset diberi `?h=<sha1-8>` isi berkas.

## deploy.sh — kirim ke web server

```bash
export DEPLOY_HOST=<alias Host di ~/.ssh/config>   # nilai: catatan operasional di vault (privat)
bash tools/deploy.sh
```

rsync ke `/srv/portofolio` dengan exclude `/.git /docs /tools` + pagar yang gagal kalau ada yang
terlewat ter-deploy. `tools/` dan `docs/` tidak pernah ikut ter-deploy.
