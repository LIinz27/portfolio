# Audit independen r5-3 KALIBER — live + repo

| | |
|---|---|
| Tanggal | 2026-12-30 (WITA) |
| Auditor | sela (kartu `t_24a3a41a`) — read-only |
| Objek | `main` = `ca853e3e61f8fad271c256e45c47562421321ae5` (3 commit dari `7169d9f`: `a1e5997`, `5a8eec0`, `ca853e3`) + live `https://dasril.my.id` lewat edge Cloudflare |
| Acuan | `docs/desain-r5-3.md` (§4 animasi, §5 21 komponen, §7 library, §8 byte, §9 bukti), `docs/desain-r3-sanitasi.md` §2, `docs/spec.md`, `docs/DEPLOY.md` |
| Alat | `curl --resolve dasril.my.id:443:104.21.31.84`; Chromium 1259 headless via Playwright (`CDP`) dijalankan **di mesin dev** (bukan mesin web), target edge; `gh api`; `grep` gate §2 |
| Sifat | read-only: tidak ada file situs/kode yang diubah, tidak ada nginx/deploy disentuh, tidak ada cache di-purge |

## PUTUSAN: **LULUS DENGAN CATATAN**

- **BLOKER (P0): tidak ada.** Semua gate yang bisa diukur lolos: edge 6 halaman + 7 PDF + error 403/404, teks terbaca tanpa JS, canonical/hreflang absolut, noindex, crawl tautan eksternal 0 gagal, 0 error konsol, 0 overflow, 0 target < 44 px di 1280 & 390, kontras terendah 4,81:1, reduced-motion 0 gerak, 20+ state interaktif terbukti lewat CDP, byte di bawah §8, 0 library JS, 0 CDN/fetch, font OFL lengkap, gate sanitasi §2 = 0 di semua file r5-3.
- **CATATAN: 1 temuan P1 + 4 temuan P2** (di bawah). Tidak satu pun merusak fungsi, data, atau keamanan.

## Temuan

| Label | Temuan | Bukti | Path |
|---|---|---|---|
| **P1** | Deskripsi proyek "Situs Portofolio" di halaman live menyatakan situs ini memakai **GSAP/Lenis/Three.js (topologi 3D WebGL), di-vendor lokal, build esbuild, SVG topologi statis di bawah 980 px**. Situs r5-3 yang terkirim **0 library** (vanilla + rAF + SVG + CSS), tanpa WebGL, tanpa esbuild, tanpa SVG topologi. Klaim salah tentang artefak yang sedang dibaca pengunjung; bertentangan dengan README dan §7 desain ("Tidak ada library JS"). Teks ini ikut terbawa dari ronde sebelumnya lalu ditulis ulang di `tools/gen.py` pada `5a8eec0` (versi live sebelumnya menyebut GSAP + ScrollTrigger + SplitText — juga sudah tidak benar). | `grep -oiE 'gsap\|lenis\|three\.js\|webgl' index.html` → 4× masing-masing (2 di kartu proyek + 2 di JSON `#jdata`); idem di 5 halaman lain. Sumber: `tools/gen.py:205-206` (deskripsi) dan `:291-292` (paragraf kartu). Mockup `docs/mockup/r5-3.html` juga memuat teks yang sama. | `tools/gen.py`, `index.html`, `en/index.html`, `proyek/index.html`, `en/projects/index.html`, `cv/index.html`, `en/cv/index.html` |
| **P2** | Semua 6 halaman error memuat `<script src="/assets/js/kaliber-err.js">` **dua kali** (di `<head>` dan sebelum `</body>`) → skrip jalan 2× (dua IIFE, dua set listener, dua loop rAF saat *putar ulang*). Perilaku terlihat tetap benar, tapi boros & rapuh. | CDP `DOMDebugger.getEventListeners`: `#replay` → `{click:2}`, `.ecode` → `{click:2}` (seharusnya 1). Sumber: `tools/gen.py:1243` dan `:1297`. | `403.html`–`503.html`, `tools/gen.py` |
| **P2** | README & §7 mengklaim "Nol request ke domain luar, tanpa analytics". Di edge, Cloudflare **menyuntikkan beacon RUM** (`static.cloudflareinsights.com/beacon.min.js`) ke HTML untuk request browser → 1 request pihak ketiga per pageview. Bukan dari repo (file origin tetap 134.953 B, sha identik), murni setelan zona Cloudflare. | `curl -A "Mozilla/5.0 … Chrome/120" --compressed` → HTML memuat `cloudflareinsights.com/beacon.min.js`; Playwright `request` log: host = `dasril.my.id`, `static.cloudflareinsights.com` (12 request total di beranda). | `README.md` §Stack, `docs/desain-r5-3.md` §7 |
| **P2** | Aset desain lama masih tersaji 200 dari cache edge walau sudah dihapus dari repo: `/assets/js/site.js` (6.586 B, `cf-cache-status: HIT`, age 571.188 s) dan `/assets/css/site.css` (19.951 B, `HIT`, age 173.290 s); `cache-control: max-age=604800`. Bersih dari token gate §2. Hilang sendiri setelah TTL atau di-purge. | `curl -D -` keduanya → 200 + `HIT`; `git diff --name-status 7169d9f..HEAD` menunjukkan keduanya `D`. | edge cache |
| **P2** | Gate `docs/desain-r3-sanitasi.md` §2 dijalankan atas **seluruh** file publik repo (bukan hanya docs r5): **4 baris di `docs/adr.md`** cocok pola ke-8 gate (nama produk VPN mesh, generik, tanpa host/akun). File itu tidak disentuh r5-3 (terakhir diubah `7169d9f`); semua file r5-3 (6 halaman, 6 error, `assets/css`, `assets/js`, `assets/fonts`, `tools/`, mockup & sumber r5, `desain-r5-3.md`, `riset-r5.md`) = **0**. | `grep -rEn '<pola §2>' . --exclude-dir=.git` → 4 baris, semuanya `docs/adr.md:51,57,70,173`; grep yang sama atas file r5-3 → 0. | `docs/adr.md` |

## 1. Edge (`curl --resolve dasril.my.id:443:104.21.31.84`, 2026-12-30)

| Path | HTTP | byte | Catatan |
|---|---|---|---|
| `/` | 200 | 134.953 | sha256 ≡ `index.html` repo |
| `/en/` | 200 | 134.992 | ≡ `en/index.html` |
| `/proyek/` | 200 | 134.958 | ≡ `proyek/index.html` |
| `/en/projects/` | 200 | 134.997 | ≡ `en/projects/index.html` |
| `/cv/` | 200 | 134.746 | ≡ `cv/index.html` |
| `/en/cv/` | 200 | 134.771 | ≡ `en/cv/index.html` |
| `/en`, `/proyek`, `/cv` (tanpa `/`) | 301 | 162 | `location: /en/` `/proyek/` `/cv/` (relatif) |
| `/assets/cv/cv-dasril-2026-12.pdf` | 200 | 71.039 | sha256 `a4b6c137e834cf89…` ≡ repo |
| `/assets/sertifikat/mtcna.pdf` | 200 | 210.088 | `635b5f87da5710c9…` ≡ |
| `…/ef-set-c1-advanced.pdf` | 200 | 463.228 | `c971bb80f8f49f24…` ≡ |
| `…/oracle-database-sql.pdf` | 200 | 89.480 | `5f3541a9f7253cf6…` ≡ |
| `…/oracle-java-foundations.pdf` | 200 | 88.159 | `ba764fa18bdb732a…` ≡ |
| `…/prokerna-python-dasar.pdf` | 200 | 461.775 | `5ffb36dd006071f0…` ≡ |
| `…/vsga-junior-web-administrator.pdf` | 200 | 283.809 | `fe96a0fa7f651b13…` ≡ |
| `/tidak-ada-xyz-123`, `/dalam/ngawur/` | 404 | 18.552 | ≡ `404.html` (sha `414f59b390a1a89b…`), `<title>404 — Kaliber tidak ditemukan. · …</title>`, `meta robots noindex` |
| `/assets/cv/` (direktori) | 403 | 18.521 | ≡ `403.html` (sha `5a994300bb919db8…`), `x-robots-tag: noindex` |
| `/403.html` … `/503.html` langsung | 404 | 18.552 | benar — halaman error `internal` di nginx (hanya lewat `error_page`) |
| `/tools/`, `/tools/deploy.sh`, `/docs/`, `/docs/spec.md`, `/docs/desain-r5-3.md` | 404 | 18.552 | tidak ada kebocoran runtime |
| `/robots.txt` | 200 | 158 | `Allow: /`, `Sitemap: https://dasril.my.id/sitemap.xml` |
| `/sitemap.xml` | 200 | 2.142 | 6 `<loc>` (3 pasang ID/EN), tiap entry punya 3 `xhtml:link`; halaman error tidak masuk |

Header keamanan hadir di 200 maupun 403/404: `x-content-type-options: nosniff`, `referrer-policy: strict-origin-when-cross-origin`, `x-frame-options: SAMEORIGIN`, `permissions-policy: geolocation=(), microphone=(), camera=()`, `strict-transport-security: max-age=86400`; di error + `x-robots-tag: noindex`.

**Batas yang jujur:** dari luar hanya 403 (direktori) dan 404 yang bisa dipicu read-only. `410/500/502/503` diverifikasi sebagai file repo (ada, noindex, `?code=` menguji semuanya di peramban) — pemetaan `error_page`-nya tidak bisa saya picu tanpa menambah `location` uji di nginx (itu mengubah keadaan → tidak dilakukan). `docs/DEPLOY.md` sudah mencatat batas paket Cloudflare Free: 502 dari origin diganti halaman Cloudflare sendiri.

## 2. Konten tanpa JS, meta, tautan

- **Tanpa JS (strip `<script>/<style>/tag`)**: beranda 20.552 karakter teks; memuat "Muhammad Dasril Asdar", 6 proyek (Kedaiin POS, PC Monitor, Sceatt, Race Engineer, Code-Turnitin, Situs Portofolio), `2602NA6309` (MTCNA), `dasril.hasdar27@gmail.com`; `/cv/` 20.558 karakter (Prima Karya, Sinar Galesong, 2602NA6309, surel); 404 840 karakter. Uji render `javaScriptEnabled:false`: `innerText` 6.651 karakter, 6 kartu proyek, 7 tautan PDF unik — 200 dengan cangkang kosong = tidak terjadi.
- **Meta per halaman** (6/6): `title` + `meta description` unik (90–214 karakter), `link rel=canonical` absolut, 3 `hreflang` absolut (`id`, `en`, `x-default`) pasangan yang benar. Contoh: `/proyek/` → canonical `https://dasril.my.id/proyek/`, en `https://dasril.my.id/en/projects/`, x-default `/proyek/`.
- **Error**: `meta robots noindex` di 6 file + header `x-robots-tag: noindex` di 403/404 live; title per kode (mis. `500 — Roda keseimbangan pecah. · Muhammad Dasril Asdar`).
- **Crawl tautan eksternal**: 14 href unik (6 repo, 1 profil GitHub, 1 mailto, 6 halaman internal). `curl -sL` ke 7 URL eksternal → **7/7 200**; `gh api repos/LIinz27/<6 repo>` → 6/6 publik, tidak diarsipkan. Tautan internal relatif (`/assets/sertifikat/*.pdf` ×6 + CV) semuanya ada di repo dan 200 di edge.

## 3. Chromium headless (CDP, Chromium 1259, di mesin dev, target edge)

- **Konsol**: 0 error / 0 warning di 1280×800 dan 390×844 (beranda, `proyek`, `cv`, sesi palet/dialog). Di halaman error: 0 error JS — yang muncul hanya pesan peramban atas status HTTP (404/403) + `cdn-cgi/rum` Cloudflare dibatalkan (lihat P2 RUM).
- **Overflow horizontal**: `scrollWidth − clientWidth` = **0** di 1280 dan **0** di 390 untuk beranda, `#proyek`, `#cv`, palette mobile, halaman error.
- **Target ≥ 44×44 px** (sweep `button, a[href], input, [tabindex]` terlihat): **0 elemen < 44 px** di 1280 (beranda sebelum & sesudah gulir, error) dan **0** di 390 (beranda, proyek, cv, error). Skip link 112×44.
- **Kontras teks** (`getComputedStyle`, blend warna turun ke latar solid terdekat): terendah **4,81:1** di beranda (304 simpul teks di 1280 / 302 di 390; 0 simpul < 4,5) dan **5,14:1** di halaman error (26 simpul; 0 < 4,5).
- **`prefers-reduced-motion: reduce`**: `.rv` opacity < 1 = **0/19**, `.wi` `transform` ≠ none = **0/70**, `document.getAnimations()` berjalan = **0**, `#veil`/`.loupe`/`.rail` `display:none`, `#hSec` tetap `rotate(306.0 …)` setelah 2,6 s (tidak berdetak), `#clk` terisi, `.xp.is-on` = 2, tinggi dokumen 7092 px (vs 7602 px normal — gap §02 dipangkas). Error page RM: 0 animasi, status macet + `#eJam` 1.
- **State interaktif (terukur, bukan klaim):**

| Interaksi | Hasil terukur |
|---|---|
| Palette `Ctrl+K` | 42 opsi, fokus `palIn`, `#page.inert=true`, `42 entri`; `turnitin` → 1 hasil + 1 `<mark>`; Enter → dialog `Code-Turnitin`, hash `#proyek-code-turnitin`, fokus `dlg-x`, repo benar; Esc → tutup, `inert=false`, hash kosong |
| Palette keyboard | ArrowDown ×2 → `aria-activedescendant=pal-o-2` |
| Filter komplikasi | `python` → 2 kartu + 2 baris `.prow`, status `2 komplikasi ditampilkan · filter Python`, `aria-pressed=true` |
| Chip keahlian | `python` → `.pcard.is-rel` 2, `.is-dim` 4, rubis `is-on` menyala, `aria-pressed=true`, status `2 komplikasi · 0 jembatan disorot` |
| Dialog proyek | `[data-open]` → dialog, hash `#proyek-kedaiin`; `[data-copy]` → toast `Tautan lembar disalin` (opacity 1); Esc → bersih |
| Deep link | `/#proyek-sceatt` saat muat → dialog `Sceatt` terbuka, hash tetap |
| Dialog sertifikat | MTCNA: iframe `mtcna.pdf` ter-render (vision), `Unduh PDF`, `certFile`; Oracle: 2 tab (`Java Foundations` → `Database SQL`), tab 2 → `src`/`#certDl`/`#certFile` ikut, `aria-selected` pindah, `aria-labelledby` panel ikut |
| Mahkota (wind) | drag 170 px → `scrollY 489`, `RÉS 7%`; fokus + ArrowDown → 760; `#windEnd` → 6786→6802 (`max`), `RÉS 100%`; `#wind10` → 6802 |
| ID/EN | klik `[data-lang="en"]` → `html[lang=en]`, path `/en/`, title `… — Calibre DSR-01`, desc/canonical ikut, status & `skillStat` Inggris |
| Nav 3 view | `/proyek/` (H1 `Enam komplikasi. Six complications.`, 6 baris, `aria-current`), `/cv/` (H1 `Spesifikasi kaliber. Movement specification.`, 7 tautan PDF), Back → kembali ke `/proyek/` |
| Loupe | hover kartu ke-3 → `.loupe.on`, teks `N° 03 · 2026 Quantième perpétuel Sceatt Klik untuk membuka lembar →`; keluar → `opacity 0` |
| Escapement | `#hSec` 276° → 288° dalam 2,4 s, `#clk` 08:38:46 → 08:38:48 (2 detik = 12°, tersinkron) |
| Gulir | y=1400 → `RÉS 21%`, `#rg0 rotate(74.1 24 46)`, `#prog scaleX(0.2058)`, `#mvA translate(-11.0 -35.3) rotate(-1.46 …)`, 1 `.xp.is-on`; dasar → `RÉS 100%`, `#mvA (-18,-58)`, `#mvB (20,-52)`, `.rv.in` 19/19 |
| Error 6 kode | 403 `Kaca terkunci.` beat 02 `rotate(42)`, 404 `Kaliber tidak ditemukan.` beat 00 `rotate(0)`, 410 `Kaliber ditarik…` beat 03 `rotate(180)`, 500 `Roda keseimbangan pecah.` beat 04 `rotate(90)`, 502 `Jembatan tidak menjawab.` beat 05 `rotate(270)`, 503 `Mainspring kendor.` beat 06 `rotate(312)`; `?code=` ditulis ulang; title ikut; `?code=503` saat muat → 503 |
| Putar ulang | tengah: `memutar ulang mesin…`, `#eJam 0`, `#eCrown rotate(150.0 462 230)`; akhir: `#eJam 1`, `#eEsc rotate(72 …)`, `#eSec rotate(312 …)`, status macet |
| Fokus terlihat | `:focus-visible` = `2px solid rgb(212,188,139)`, offset 3 px |

## 4. Byte, library, font

| Berkas | mentah | `gzip -9` |
|---|---|---|
| `index.html` | 134.953 | 28.187 |
| `assets/css/kaliber.css` | 45.343 | 9.680 |
| `assets/js/kaliber.js` | 38.031 | 10.778 |
| 6 woff2 (`assets/fonts/`) | 93.992 | (woff2 sudah terkompresi) |
| `404.html` | 18.552 | 4.365 |
| `assets/js/kaliber-err.js` | 6.681 | 2.226 |

- **Beranda**: 312.319 B mentah / **142.637 B** setara-gzip (html+css+js gzip + font) vs §8 338.645 / **143.708** → **di bawah anggaran** (−26.326 B mentah, −1.071 B gzip).
- **Error**: 164.568 B / **110.263 B** vs §8 194.876 / **112.400** → di bawah anggaran.
- **0 library JS**: tidak ada `assets/vendor/`, tidak ada `node_modules`; `grep` gsap/scrolltrigger/lenis/three/webgl di `assets/js`+`assets/css` = 0; tidak ada `fetch`/`XMLHttpRequest`/`WebSocket`/`sendBeacon`; tidak ada URL `http(s)://` di CSS/JS; tidak ada CDN. (Kata GSAP/Lenis/Three/WebGL muncul **hanya sebagai teks konten** — lihat P1.)
- **Font**: 6 woff2 (Bodoni Moda 400/600, Bodoni Moda SC, JetBrains Mono, Geist 400/500) + 4 lisensi `OFL-*.txt` (SIL OFL 1.1, © masing-masing proyek); `@font-face` 6 buah, preload 3 font utama di `<head>`; `font-display: swap`.
- Hash-bust: `kaliber.css?h=28699a04` / `kaliber.js?h=9d893a05` / `kaliber-err.js?h=13488636` = 8 hex pertama sha1 file masing-masing (cocok).

## 5. Sanitasi infra

- Gate `docs/desain-r3-sanitasi.md` §2 (pola terlarang, tidak ditulis ulang di sini) atas file r5-3: **0 baris** (6 halaman, 6 error, CSS, JS, font, `tools/`, mockup `r5-3*`, `desain-r5-3.md`, `riset-r5.md`).
- Gate yang sama atas **seluruh** repo publik: 4 baris, semuanya `docs/adr.md` (pola nama produk VPN mesh; pra-r5, commit `7169d9f`) — lihat P2.
- HTML live yang tersimpan: 0 baris cocok pola §2.

## 6. Yang "dibuang" tidak ikut terpasang

Diperiksa: `cursor:none`/kursor kustom → 0; `@keyframes` hanya `pulse` (satu-satunya `infinite`, titik status, §4.1 #10 yang di-SIMPAN); grep `marquee|parallax|perspective|tilt|magnet` → 0; tidak ada `<audio>/<video>`/mp3; tidak ada `<form>` (hanya `<input id="palIn">` milik palette); `SÉRIE —` untuk semua sertifikat kecuali MTCNA (`SÉRIE 2602NA6309`); tidak ada globe/3D (`<canvas>` 0, WebGL 0); tidak ada merek jam/segel/"Swiss Made"; state `is-dim` tanpa `opacity` pada teks (`.pcard.is-dim …{color:var(--muted)}`).

## 7. Deviasi vs desain (wajar, dicatat)

1. Tukar view memakai **URL asli** (`pushState` ke `/proyek/`, `/cv/`, `/en/`) — bukan `#hash` seperti mockup satu-berkas. Lebih baik: jalan tanpa JS, Back berfungsi, tiap halaman punya canonical sendiri. Sudah dicatat di README.
2. Di RM, roda gigi rail tetap dihitung atributnya saat gulir, tetapi rail `display:none` → 0 gerak terlihat (sesuai maksud RM).
3. Angka byte di §8 adalah untuk mockup satu-berkas (font base64); implementasi live memisahkan font (cache) → total 312.319 B dan tetap di bawah anggaran.
4. Header mobile 106 px sticky 2 baris — sesuai mockup.

## 8. Yang tidak bisa saya buktikan di sini

- Trigger `410/500/502/503` dari origin tanpa mengubah nginx (lihat §1) — file repo & `?code=` diverifikasi; pemetaan `error_page` mengikuti `docs/DEPLOY.md`.
- Teks di dalam PDF CV (`assets/cv/cv-dasril-2026-12.pdf`) tidak bisa diekstrak dengan alat yang tersedia (tidak ada `pdftotext`/pypdf di mesin) — sha256 live ≡ repo sudah diverifikasi; sinkronisasi isi PDF ↔ halaman CV HTML merujuk ADR-05 dan tidak diaudit di kartu ini.

## 9. Perintah ulang (ringkas)

```bash
# edge
for p in / /en/ /proyek/ /en/projects/ /cv/ /en/cv/ /robots.txt /sitemap.xml; do
  curl -s --resolve dasril.my.id:443:104.21.31.84 -o /dev/null -w "%{http_code} %{size_download} $p\n" https://dasril.my.id$p
done
# error 403 & 404
curl -s -o /dev/null -w '%{http_code} %{size_download}\n' --resolve dasril.my.id:443:104.21.31.84 https://dasril.my.id/tidak-ada-xyz
curl -s -o /dev/null -w '%{http_code} %{size_download}\n' --resolve dasril.my.id:443:104.21.31.84 https://dasril.my.id/assets/cv/
# gerbang deploy
for p in /tools/ /tools/deploy.sh /docs/spec.md; do curl -s -o /dev/null -w "%{http_code} $p\n" --resolve dasril.my.id:443:104.21.31.84 https://dasril.my.id$p; done
# gate sanitasi §2 atas file r5-3 (pola dari docs/desain-r3-sanitasi.md §2)
grep -rEn '<pola §2>' index.html en proyek cv 403.html 404.html 410.html 500.html 502.html 503.html assets/css assets/js tools docs/desain-r5-3.md | wc -l
```

Harness Chromium (Playwright, dijalankan di mesin dev dengan `--host-resolver-rules=MAP dasril.my.id 104.21.31.84`): sweep target/overflow, kontras `getComputedStyle`, RM, dan seluruh alur interaksi di §3 dijalankan ulang per sesi; hasil mentah ada di kartu `t_24a3a41a` (bukan di repo — hanya file laporan ini yang di-commit).
