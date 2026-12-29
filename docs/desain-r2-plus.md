# r2-3+ TERANG CAIR+ — perluasan interaksi r2-3 (20 interaksi)

| | |
|---|---|
| Versi | v1 — 2026-12-28 (WITA) |
| Penulis | rupa (kartu `t_19551498`, turunan `t_9d3ec482`) |
| Input | `docs/desain-r2.md` §4 (r2-3) · `docs/riset-r2.md` · `docs/mockup/r2-3.html` · `docs/mockup/r2-3-error.html` · situs K1 (konten nyata) |
| Status | **mockup + spesifikasi; situs live tidak disentuh.** Keputusan "terlalu banyak / pas" tetap di Sir. |
| Revisi pasca-audit | **28 Des 2026 (WITA)** — setelah audit ulang `docs/audit-r2-k1-ulang.md` (**LULUS DENGAN CATATAN**, 0 bloker): **#17 kursor cincin dicabut** atas perintah Sir (commit `4d857d7`, kartu `t_ebcbbfa1`); **U-1** `.skl` baris 44 px + gap 4 px dan **U-2** `.prj.dim` .72 + token naik (commit `1191826`, kartu `t_37894c78`). Rincian: §12. |
| Mockup | `docs/mockup/r2-3-plus.html` (satu berkas mandiri, 262.457 B) · `docs/mockup/r2-3-plus-error.html` (41.620 B) |
| Sumber | `docs/mockup/r23plus-src/` (plus.css, plus.js, plus-error.css, plus-error.js, build_plus.py, build_plus_error.py, probe.py, probe2.py, nojs.py) |
| Screenshot | `docs/mockup/shots/r2-3-plus-{desktop,mobile,404}.png` (1280×800 / 390×844 / 1280×800) + `-palette.png`, `-dialog.png`, `-cert.png`, `-mobile-palette.png`, `-404-mobile.png` |
| Alat | Chromium 145.0.7632.6 headless (`--no-sandbox --use-angle=swiftshader --enable-unsafe-swiftshader`), CDP via `websockets` (tanpa playwright), sloplint (`--scope page`), PIL |
| Library | **GSAP 3.15.1** core + ScrollTrigger + SplitText, di-inline dari `assets/vendor/` (126,0 KB mentah, 50,1 KB gzip-9 saat dipisah) |

## 0. Brief, ditulis ulang 8 baris

1. Sir memilih **r2-3 TERANG CAIR** dan minta "tambahkan Interactive sebanyak mungkin"; kartu ini memperluasnya jadi **r2-3+** — spesifikasi + mockup, bukan implementasi.
2. Target 15–20 interaksi nyata di seluruh situs (Home/Proyek/CV ID+EN + error 6 kode), tetap satu sistem desain r2-3 (gading, teal `#1F6F6B`, amber `#D79A3C`, Space Grotesk + IBM Plex Mono).
3. Semua interaksi harus **benar-benar jalan di mockup satu berkas** (`r2-3-plus.html`), data boleh inline, GSAP boleh di-vendor/inline.
4. "Banyak" tidak boleh jadi mainan: tiap efek harus punya alasan fungsional (cari cepat, baca, bandingkan proyek) dan tetap terasa mahal.
5. Hormati `prefers-reduced-motion`, `pointer:fine` untuk kursor/magnet/tilt, ponsel tanpa shader berat, fokus keyboard terlihat, `aria` untuk dialog/palette/toast, kontras ≥4,5:1.
6. Konten = konten NYATA situs (6 proyek + repo, 5 sertifikat / 6 PDF di `assets/sertifikat/`, 2 pekerjaan, 4 statistik) — tidak ada angka atau proyek karangan.
7. Bukti diukur dari berkas/mockup yang sama: byte, gzip-9, overflow, jumlah elemen, RM, no-JS, sloplint, kontras, hasil uji CDP.
8. Situs live, `index.html`, `assets/`, VM app, dan berkas K1 **tidak disentuh**; implementasi ke produksi ada di kartu laras `t_5629c306`.

## 1. Yang berubah dari r2-3

| | r2-3 | r2-3+ |
|---|---|---|
| Library | 0 (WebGL mentah + View Transitions) | GSAP 3.15.1 core + ScrollTrigger + SplitText (inline; produksi `<script src="assets/vendor/...">`), WebGL tetap mentah |
| Shader | pointer geser + scroll `uP` | + **klik → ripple** (`uRip` vec3) + **breathing** idle (`0.05·sin(uTime·0.33)`) |
| Header | nav + ID/EN | + tombol **Cari (Ctrl K)** di kedua bahasa |
| Proyek | daftar 6 baris + 6 artikel | + **chip filter** (Semua/Infra/Web/Tool/Aplikasi), **dialog detail** + deep-link `#proyek-<slug>`, tombol Detail, tilt/lift, highlight dari keahlian |
| Sertifikat | tautan PDF biasa | tautan tetap jalan tanpa JS; dengan JS → **dialog pratinjau PDF** + buka tab baru + unduh |
| Bagian baru | — | **Konsol** (terminal infra, 3 perintah + help/clear) di Home ID+EN |
| Error | medan beku per kode + picker + VT | + **traceroute 5 hop** yang bisa diputar ulang, label per hop (hover/fokus), hopping per kode |
| Keyboard | — | `Ctrl/Cmd+K`, `/`, panah, Enter, Esc, Tab terkurung di dialog/palette, fokus kembali ke pemicu |
| CSS/JS tambahan | 16,6 KB CSS · 6,6 KB JS | 27,3 KB CSS (+10,7) · JS sendiri 37,9 KB (+ router 3,3) + vendor 126 KB |

## 2. Daftar 20 interaksi

Kolom **Byte** = perkiraan tambahan kode (JS+CSS+markup) yang bisa diatribusikan; total terukur ada di §5. Semua durasi memakai token `--t-hover 160ms` / `--t-2 260ms` / `--ease cubic-bezier(.25,.8,.25,1)` / `--ease-out cubic-bezier(.22,1,.36,1)`.

| # | Interaksi & pemicu | Properti · durasi · easing | Fallback RM / ponsel | A11y | Byte ≈ | Lib |
|---|---|---|---|---|---|---|
| 1 | **Medan cair + ripple klik**: `pointerdown` di mana pun mengirim pusat + waktu ke uniform `uRip` (vec3 x,y,age); `uP` ikut scroll (lama); breathing saat idle | fragmen: `w=exp(−((d−age·0.55)²)·60)·exp(−age·1.4)` menggeser domain `p` 0.55 + teal 0.16 + ivory 0.34; breathing `0.05·sin(uTime·0.33)`; age clamp 9 s; rAF | RM/`<768px`/tanpa WebGL: `no-gl`, kanvas `display:none`, gradien CSS statis; klik tidak bereaksi | kanvas `aria-hidden`, teks tetap DOM | 0,9 KB | WebGL mentah |
| 2 | **Nama hero per huruf**: load (SplitText `chars,words`) + hover/fokus per huruf | `opacity`+`y`+`rotate` stagger 22 ms, 620 ms `power3.out`; hover `y −7 px` 320 ms `power2.out`, warna → `#0E3B38` 220 ms | RM: teks utuh tanpa split-gerak (split tetap ada, tanpa `from`); `pointer:fine` saja untuk hover | SplitText `aria:auto` → `h1` tetap `aria-label` asli, `.ch`/`.wd` `aria-hidden` | 0,85 KB | SplitText, GSAP |
| 3 | **Tombol CTA magnet**: `pointermove` di `.acts` / `.cbox-acts` | `x,y` = δ·0.26 (clamp ±9/±7 px) via `gsap.quickTo`, 320 ms `power3`; `:active` scale .985 + translate 1 px | RM/`pointer:coarse`: tidak diinisialisasi; pressed state tetap | tombol asli `<a class="btn">`, tidak ada perubahan nama | 1,0 KB | GSAP quickTo |
| 4 | **Progress baca**: `scroll` (passive, rAF-throttle) | `#rp` `transform: scaleX(scrollY/max)`, 3 px, gradien teal→amber, transition 80 ms linear | RM: transition `none` (nilai tetap di-update) | dekoratif `aria-hidden` | 0,7 KB | — |
| 5 | **Scrollspy nav**: scroll di view Home | `aria-current="location"` pada tautan seksi aktif (ambang 38% tinggi viewport); CSS garis bawah teal | sama (tanpa animasi) | `aria-current` diumumkan pembaca layar; tidak menambah tab stop | 0,95 KB | — |
| 6 | **View Transitions** ganti halaman/bahasa + tombol Cari di header | crossfade native root, 320 ms `--ease` (dipertahankan dari r2-3); router baru: `paint()` menjaga hash, `go(view,lang,anchor,opts)` | RM: ganti instan (tanpa `startViewTransition`) | tombol nyata, menu mockbar `aria-pressed`, nav `aria-current="page"` | 1,3 KB (+router) | View Transitions API |
| 7 | **Count-up statistik**: masuk layar (IntersectionObserver 45%) | 4 angka (`100+`, `20-40`, `3.61`; `MTCNA` tidak dihitung) `textContent` 820 ms easeOutCubic; `font-variant-numeric: tabular-nums` | RM: teks final langsung | teks final tetap di HTML (tanpa JS sama) | 1,1 KB | GSAP tidak dipakai (rAF sendiri) |
| 8 | **Filter chip proyek**: klik chip di Home & halaman Proyek | `hidden` pada baris tak cocok + `aria-pressed`, hitungan live `2 dari 6`; opacity transisi 260 ms | tanpa animasi | `role=group`, `aria-pressed`, pengumuman `aria-live` | 2,2 KB (JS+CSS+markup 4×) | — |
| 9 | **Dialog detail proyek**: klik kartu/Enter pada tombol Detail → `role=dialog aria-modal`, fokus terjebak, Esc/backdrop tutup, `#proyek-<slug>` deep-link (push/replaceState + `hashchange`), salin tautan | `.ov` + panel `poup` 220 ms `--ease-out`; `opacity/translateY`; fokus→tombol tutup; `lock()` scroll html+body | RM: tanpa animasi panel; dialog tetap jalan | `role=dialog`, `aria-modal`, `aria-labelledby`, focus trap 6/6, fokus kembali ke pemicu, Esc | 10,0 KB (data 5,9 + logika 3,1 + CSS 1,3) | GSAP tidak dipakai di sini |
| 10 | **Tilt + lift kartu proyek**: `pointermove` di `.prj` | `rotationX −py·2.6°`, `rotationY px·1.6°`, `y −2` via `quickTo` 400 ms `power2`; `transformPerspective 900` | RM/ `pointer:coarse`: mati | baris tetap fokusable lewat tombol Detail; tidak mengubah urutan | 0,9 KB | GSAP quickTo |
| 11 | **Chip keahlian → sorot proyek**: hover/fokus kata kunci (Rust, Python, JavaScript, SQLite, Alpine.js, HTML5, Proxmox, Linux server, Homelab) | proyek terkait `.hit` (garis kiri teal + latar), lain `.dim` opacity .32 (260 ms) — **direvisi `1191826`: opacity .72 + token teks naik, lihat §12**; catatan `Rust → terkait: Sceatt` di header seksi + `aria-live` | RM: transisi `none`, state tetap | `<button>` asli, `aria-describedby` ke live region, fokus keyboard memicu hal yang sama | 2,7 KB | — |
| 12 | **Garis waktu pengalaman**: scroll melewati `.jobs` | rail 2 px di tepi kiri, isi `scaleY` 0→1 di-scrub ScrollTrigger (`start top 78%`, `end bottom 72%`, `scrub 0.35`) | RM: rail penuh statis; tanpa ST → `scaleY(1)` | dekoratif `aria-hidden` | 1,2 KB | ScrollTrigger |
| 13 | **Konsol infra**: ketik/Enter atau klik tombol perintah (`whoami`, `ls proyek`, `cat sertifikat`, `help`, `clear`), riwayat ↑/↓ | output `textContent` per baris (teks CV nyata), `role=log aria-live=polite`, scroll ke bawah | sama (tanpa animasi) | `<form>` + label + `aria-label`, `role=log`, fokus jelas 2 px teal-muda | 7,2 KB (JS 3,2 + CSS 2,1 + markup 1,9) | — |
| 14 | **Dialog pratinjau PDF sertifikat**: klik tautan sertifikat (tanpa JS = tautan biasa) | iframe `dlg-frame` 60vh `src=../../assets/sertifikat/*.pdf`, tombol Buka di tab baru + Unduh PDF, meta `sertifikat · PDF · mtcna.pdf`; Esc/backdrop tutup | RM: tanpa animasi; tanpa JS → PDF tetap terbuka biasa | `role=dialog`, iframe ber-`title`, tautan unduh nyata, Esc + fokus kembali | 1,0 KB | — |
| 15 | **Command palette**: `Ctrl/Cmd+K`, `/` (di luar input), tombol Cari di header | 25 item (8 seksi, 3 halaman, 6 proyek, 6 sertifikat, salin email, ganti bahasa); filter substring + urutkan awalan; ↑↓, Enter, Esc, klik; `aria-activedescendant`; `poup` 220 ms | tanpa animasi; tetap jalan di ponsel lewat tombol Cari | `role=dialog aria-modal`, input `role=combobox aria-controls`, list `role=listbox`/`option`, `aria-selected`, fokus terkurung | 4,8 KB | — |
| 16 | **Salin email + toast**: tombol Salin email (Home & CV, ID+EN) dan Salin tautan di dialog proyek | `navigator.clipboard.writeText` → fallback `execCommand`; `#toast` `role=status aria-live=polite`, 2,2 s, `opacity+translateY` 200 ms | RAM: tanpa transisi | `aria-live`, pesan jelas (`Email disalin: …`) | 1,0 KB | — |
| 17 | ~~**Kursor cincin**~~ — **DICABUT atas perintah Sir 28 Des 2026** (`4d857d7`; kembali ke kursor bawaan browser; lihat §12). Spesifikasi asli: `pointermove` di `pointer:fine` (≥768 px) | `#cur` 32 px, `translate3d` lerp 0.2/frame; `.hot` `scale 1.625` + cincin teal-ink lembut, 180 ms `--ease-out`; tidak menyembunyikan kursor native | `pointer:coarse`/RM: tidak diinisialisasi, `display:none` di RM | `aria-hidden`, pointer-events none; kursor asli tetap ada | ~~1,3 KB~~ — | — |
| 18 | **Underline sweep** pada tautan `.lnk` (nav bawah, kartu, footer) | `background-size: 0 → 100% 2px` dari kiri, 260 ms `--ease-out` | RM: `transition:none` | garis bawah tetap info tautan | 0,35 KB | — |
| 19 | **Reveal saat masuk layar**: 106 elemen (judul seksi, lead, fakta, skill, job, cert, edu, cbox, chips, term) | `.rv` `opacity 0→1`, `translateY 14px→0`, 550 ms `--ease-out`, stagger keterlambatan ≤180 ms; IO `rootMargin −8%` | RM: kelas `.rv` tidak pernah ditambahkan → konten langsung tampil | tidak menyembunyikan konten dari AT; tanpa JS `.rv` tidak ada | 1,0 KB | IntersectionObserver |
| 20 | **Error pages — traceroute**: 6 kode, 5 hop (peramban → edge Cloudflare → tunnel cloudflared → nginx (VM app) → berkas statis), tombol **Putar ulang**, hover/fokus hop = label + ms + status | hop menyala berurutan 170 ms/hop (total ≈800 ms), garis penghubung ikut teal/amber; `.fail` scale 1.14; medan beku `uP=(urutan+1)/7` + ripple klik (sama #1) | RM: state akhir langsung tanpa urutan; `no-gl` di ponsel | tiap hop `<button>` fokusable, tip `role=status aria-live`, `ol` berlabel | 7,1 KB (JS 4,1 + CSS 2,9) | — (vanilla) |

Total 20 entri; beberapa entri menggabung micro-state yang sekeluarga (pressed, focus ring, toast) supaya daftar tetap 20 dan bukan 40. **Revisi 28 Des 2026: #17 kursor cincin dicabut → situs live memakai 19 interaksi (§12).**

### 2.1 Peta hop per kode (error)

| Kode | Berhenti di hop | Status hop terakhir | Teks akhir (ID / EN) |
|---|---|---|---|
| 403 | 2 · edge Cloudflare | ditahan firewall | ditahan di gerbang / held at the gate |
| 404 | 4 · nginx (VM app) | rute tidak ada | berhenti di hop 4 / stops at hop 4 |
| 410 | 4 · nginx (VM app) | node dimatikan | node dimatikan / node decommissioned |
| 500 | 5 · berkas statis | proses gagal | paket berbalik / packet returned |
| 502 | 3 · tunnel cloudflared | hulu diam | hulu diam / upstream silent |
| 503 | 5 · berkas statis | maintenance | menunggu maintenance / waiting for maintenance |

Hop & ms hanyalah gambaran infrastruktur nyata homelab (Cloudflare → cloudflared → nginx di VM app); angka ms adalah perkiraan ilustratif, bukan hasil pengukuran jaringan.

## 3. Data yang dipakai

- **Kategori proyek** (chip): `app` Kedaiin POS, Sceatt · `infra` PC Monitor, Situs Portofolio · `web` Code-Turnitin, Situs Portofolio · `tool` PC Monitor, Race Engineer. Hitungan chip: Semua 6 · Infra 2 · Web 2 · Tool 2 · Aplikasi 2 (proyek boleh punya 2 tag, jumlah chip > 6).
- **Relasi keahlian → proyek** (`data-rel`): Rust→sceatt · Python→race-engineer, code-turnitin · JavaScript→kedaiin, portfolio · SQLite→sceatt, kedaiin · Alpine.js→code-turnitin · HTML5 & CSS3→code-turnitin, portfolio · Proxmox VE / Linux server / Homelab→portfolio. Keahlian lain (CCTV, MikroTik, MySQL, Git) tetap teks biasa — tidak ada proyek publik yang bisa jujur ditandai.
- **Sertifikat** (6 PDF, sama dengan situs): mtcna.pdf, ef-set-c1-advanced.pdf, oracle-java-foundations.pdf, oracle-database-sql.pdf, vsga-junior-web-administrator.pdf, prokerna-python-dasar.pdf.
- **Deep-link**: `?view=home&lang=id#proyek-<slug>`; slug: kedaiin, pc-monitor, sceatt, race-engineer, code-turnitin, portfolio.

## 4. Detail teknis yang menentukan (jebakan yang sudah kena)

1. **`.page` punya `data-v`** — di router r2-3, `ev.target.closest('[data-v]')` jadi cocok untuk SEMUA klik di dalam halaman (`.page` adalah leluhur), sehingga `swap(paint)` jalan pada setiap klik dan `viewchange` menutup dialog yang baru dibuka (±50 ms kemudian). Perbaikan di r2-3+: selektor dipersempit ke `a[data-v],button[data-v]`. Gejala awalnya: screenshot dialog kosong walau state `open:true` di evaluasi sinkron.
2. **Dua pembungkus `.l-id`/`.l-en`** di halaman error (header + section) — `paint()` lama hanya memperbarui yang pertama (`document.querySelector`), jadi teks kode tidak pernah berubah. r2-3+ memakai `querySelectorAll` + loop. Tanpa ini, traceroute dan teks kode tidak sinkron.
3. **`x-frame-options: SAMEORIGIN`** pada PDF live → iframe pratinjau hanya jalan same-origin. Mockup memakai path relatif `../../assets/sertifikat/*.pdf` (disajikan dari akar repo); di produksi ganti ke `/assets/sertifikat/…` (same-origin dasril.my.id).
4. **Hash hilang di router lama** (`replaceState` menulis `?view&lang` tanpa hash). Router baru menjaga `location.hash` saat paint, dan `clearHash()` hanya saat navigasi yang dipicu pengguna.
5. **Count-up bingkai pertama** bisa negatif karena `requestAnimationFrame` memberi timestamp lebih awal dari `performance.now()` → `k` di-clamp `[0,1]`.
6. **SplitText + font web**: huruf dipecah saat font fallback masih dimuat; karena tiap `.ch` hanya `inline-block` tanpa ukuran tetap, reflow font tidak merusak. `aria:auto` (default 3.13+) menjaga `h1` tetap terbaca sebagai satu teks.
7. **Reveal vs hover** memakai properti berbeda: reveal `transform: translateY`, hover/tilt GSAP juga `transform` — kartu proyek **tidak** masuk daftar reveal (hanya judul, lead, dsb.), supaya tilt tidak bertabrakan dengan delay stagger.
8. **Tilt + `[hidden]`**: `[hidden]{display:none!important}` wajib karena `display:grid` di stylesheet mengalahkan atribut `hidden` bawaan.
9. **Scroll lock** dipasang di `html` dan `body` (`overflow:hidden`) — di Chromium `body` saja tidak cukup.
10. **Fokus di dalam overlay fixed** tidak bisa dideteksi lewat `offsetParent !== null`; focus trap memakai `getClientRects().length`.
11. **`#cur` memakai properti `scale`** (bukan `width/height`) supaya animasi hanya transform; posisi lewat `translate3d`, ukuran tetap 32 px.
12. **Palet per-hati**: semua warna baru masuk token di `:root` block r2-3+ (`--scrim`, `--lt-*`, `--teal-veil`, `--amber-hi`, `--frame`), bukan literal — supaya lolos gerbang token sloplint.

## 5. Byte & ongkos

| Berkas | Mentah | gzip-9 |
|---|---|---|
| `r2-3-plus.html` (semua inline: CSS 27.301 + vendor 125.995 + JS sendiri 37.923) | 262.457 | 81.413 |
| `r2-3-plus-error.html` | 41.620 | 11.081 |
| `r23plus-src/plus.css` | 10.680 | 3.084 |
| `r23plus-src/plus.js` | 37.923 | 12.518 |
| `r23plus-src/plus-error.css` | 2.914 | 1.022 |
| `r23plus-src/plus-error.js` | 4.106 | 1.411 |
| `assets/vendor/gsap.min.js` (3.15.1) | 73.357 | 28.448 |
| `assets/vendor/ScrollTrigger.min.js` | 44.683 | 17.991 |
| `assets/vendor/SplitText.min.js` | 7.955 | 3.640 |
| **Pembanding:** `r2-3.html` lama | 77.828 | 15.027 |

- Mockup menginline vendor supaya satu berkas benar-benar mandiri. **Produksi tidak perlu inline**: HTML statis per halaman + `plus.css` (3,0 KB gz) + `plus.js` (12,5 KB gz) + 3 berkas vendor (50,1 KB gz, sudah ada di `assets/vendor/`) → total tambahan ± **65,6 KB gzip** di atas halaman r2-3 saat ini.
- Berat vendor didominasi ScrollTrigger (18,0 KB gz) yang hanya dipakai 1 rail; kalau Sir mau lebih ramping, rail bisa diganti rAF 0,4 KB dan ScrollTrigger/SplitText bisa dilepas (hemat ± 21,6 KB gz) dengan konsekuensi reveal nama harus manual. Rekomendasi: **pertahankan** — vendor sudah ada di repo dan dipakai bersama K1.

## 6. Kontras (dihitung WCAG 2.x dari token, bukan dari selera)

| Pasangan | Hex | Rasio | Pakai di |
|---|---|---|---|
| `--muted` di `--bg` | #5B564A / #F6F4EE | 6,64 | label hop pending, catatan, footer dialog |
| `--muted` di `--surface` | #5B564A / #FBFAF6 | 6,99 | label jenis di palette, count chip, `.dlg-note` |
| `--fg-2` di `--surface` | #3B382F / #FBFAF6 | 11,22 | isi dialog, item palette |
| `--accent-ink` di `--teal` | #F7F5EF / #1F6F6B | 5,43 | tombol primer, hop aktif |
| `--lt` di `--fg` | #F1EFE7 / #14130E | 16,15 | teks terminal |
| `--teal-on-dark` di `--fg` | #8ADBD3 / #14130E | 11,65 | prompt/`ok` terminal |
| `--lt-dim` (fg 66%) di `--fg` | #A9A8A2 / #14130E | 7,80 | baris `dim` terminal, `.term-top` (64%: 7,37) |
| `--amber-hi` di `--fg` | #F3C77E / #14130E | 11,76 | perintah `hi` |
| `--fg` di `--amber` | #14130E / #D79A3C | 7,60 | angka di titik hop yang gagal |
| `--teal-ink` di `--surface` | #0E3B38 / #FBFAF6 | 11,82 | `tr-tip`, `.skl-note` |
| `--bg` 72% di `--fg` | #B7B5AF / #14130E | 9,07 | angka chip aktif |
| `--lt-soft` (88%) di `--fg` | #DBD9D3 / #14130E | 13,18 | tombol perintah terminal |

Catatan: `--amber` (#D79A3C) di atas kertas hanya 2,23:1 — itu sebabnya amber **tidak pernah** jadi warna teks di atas kertas; ia hanya isian (titik hop gagal dengan teks `--fg` 7,60) dan garis dekoratif (underline hover, border chip hover) yang statusnya juga dinyatakan teks/atribut.

## 7. Bukti angka (diukur dari berkas ini, 2026-12-28)

Alat: `docs/mockup/r23plus-src/probe.py` (state + screenshot), `probe2.py` (animasi + klik nyata), `nojs.py`, sloplint. Repo disajikan `python3 -m http.server 8123` dari akar repo; Chromium headless 1280×800.

**Gerbang dasar**
- Console error/warning selama seluruh uji (muat awal, 6 view, dialog, palette, error 404/503, mobile, RM): **0**.
- Overflow horizontal: 1280/1280 di desktop (6 view: scrollWidth = clientWidth = 1280; tinggi 5452 / 5123 / 1895 / 1921 / 3719 / 3679) · 390/390 di mobile (Home ID & error).
- `sloplint --scope page r2-3-plus.html`: **0 FAIL, 6 WARN** (jumlah WARN sama dengan r2-3; 6 itu warisan: jumlah kata, text-wrap, tabular-nums, variasi column-gap). `r2-3-plus-error.html`: **0 FAIL, 0 REFLEX, 7 WARN**.
- Tanpa JS (`Emulation.setScriptExecutionDisabled`): `.page home-id` innerText **4.672 karakter**, statistik final (`100+`, `20-40`, `MTCNA`, `3.61`), 6 `.prj`, 6 tautan sertifikat, teks awal terminal tampil, overlay `hidden`, 0 `.prj-open`, overflow 1265/1280.

**Animasi (probe2)**
- Count-up: sampel teks berurutan `100+ → 21+ → 74+ → 99+ → 100+` (820 ms).
- Ripple: `__cair.rip.t0` −1e9 → 3770 pada `pointerdown` (x 0.5, y 0.391); shader tetap `no-gl=false`, kanvas 1280×800.
- Hover huruf: `.ch` `translate(0px, -7px)` → `translate(0px, 0px)`; 19 `.ch` (MuhammadDasril Asdar + spasi).
- Magnet: tombol CTA `matrix(1, 0, 0, 1, 4.68, 1.8)` saat pointer dekat; tilt kartu `matrix3d(...)`.
- Kursor: `#cur.on` + `.hot` true, `translate3d(679.6px, 350.1px, 0px)`.
- Rail: ScrollTrigger 4 instance; `progress 0` (scaleY 0) → `0.035` di scrollY 1228 → `scale(1, 0.0337)` → `1` di ujung.
- Salin email dengan **klik nyata** (`Input.dispatchMouseEvent`, izin clipboard): toast `Email disalin: dasril.hasdar27@gmail.com` + isi clipboard terbaca `dasril.hasdar27@gmail.com`.
- Dialog dibuka klik nyata: fokus pindah ke `.dlg-x`; Esc → tertutup, fokus kembali ke `.prj-open`, hash bersih.

**State & keyboard (probe)**
- Dialog proyek: `role=dialog`, `aria-modal=true`, title Sceatt, hash `?view=home&lang=id#proyek-sceatt`, 2 aksi (Buka repo · LIinz27/sceatt, Salin tautan), focus trap **6/6 true**, `html.lock` aktif.
- Deep-link saat muat: `#proyek-race-engineer` → dialog terbuka "Race Engineer".
- Sertifikat: title MTCNA, `iframe src=../../assets/sertifikat/mtcna.pdf`, aksi "Buka di tab baru" + "Unduh PDF", panel `wide`.
- Palette: 25 item; `sceatt` → 1 hasil; `zzz` → empty state; `sertif` → 1 seksi + 6 sertifikat; `Ctrl+K` nyata membuka dengan fokus `pal-q`; `mtcna` + Enter → dialog sertifikat dengan iframe (palette tertutup).
- Filter: Infra → `pc-monitor`, `portfolio`, teks `2 dari 6`; kembali ke Semua → 6. Di halaman Proyek (EN) Aplikasi → `kedaiin`, `sceatt`.
- Keahlian: hover Rust → `.hit` = `sceatt`, 5 `.dim`, catatan `Rust → terkait: Sceatt`, lepas → 0 `.hit`.
- Terminal: `whoami` → 3 baris identitas; `ls proyek` → 6 baris proyek.
- Tab nyata (`Input.dispatchKeyEvent`): elemen fokus pertama–ketiga `:focus-visible` true, `outline: 3px solid rgb(31, 111, 107)`.
- Error: 404 → li `on,on,on,fail,pend`; tombol Putar ulang → semua `pend` lalu kembali `on,on,on,fail,pend`; 503 → `on,on,on,on,fail`, teks akhir `menunggu maintenance`.

**Mobile 390×844** (`isMobile`, touch emulation, DPR 2)
- `no-gl=true`, kanvas `display:none`, `fine=false` (kursor/magnet/tilt tidak aktif), overflow 390/390.
- Header satu baris: brand 18→155, tombol Cari 220→274 (h 40), ID/EN 282→372 (h 44) — semua di dalam 390.
- Kontrol < 40 px di Home ID: **0**; `.term` lebar 354, font 12,8 px.
- Traceroute mobile: `trace` 354×228, 5 hop bertumpuk vertikal (x 18, w 354; y 734…918), tanpa overflow.

**Reduced motion** (`prefers-reduced-motion: reduce`)
- `no-gl=true`, kanvas `display:none`, `#cur` `display:none`, `.rv` 0 elemen, `.lead` opacity 1, `transitionDuration` tombol `0s`, statistik langsung final, GSAP tetap termuat tetapi tidak ada tween gerak.

**Screenshot** (semua 8 dari probe yang sama)
`r2-3-plus-desktop.png` (1280×800) · `-mobile.png` (390×844) · `-404.png` (1280×800) · `-palette.png` · `-dialog.png` · `-cert.png` · `-mobile-palette.png` · `-404-mobile.png` (390×844).

## 8. Yang ditolak (dan alasannya)

| Ditolak | Alasan |
|---|---|
| Objek 3D / partikel / node di kanvas | arah r2-3 adalah **satu medan**; objek mengubah rasa jadi "dunia 3D" (itu K1/r2-2) |
| Pin / scroll-hijack (ScrollTrigger `pin`) | situs ini CV, bukan landing; pin membuat pembaca kehilangan kendali scroll dan merusak pencarian teks |
| Lenis smooth-scroll | dependency tambahan, bentrok dengan View Transitions & `scrollIntoView`, dan RM tidak bisa "setengah" di-Lenis |
| Tema gelap / toggle tema | di luar lingkup; r2-3 dipilih justru karena terang; menambah tema = dua sistem kontras untuk dirawat |
| Kursor yang menyembunyikan kursor native | risiko aksesibilitas (trackpad, low vision) & pengguna kehilangan titik klik |
| Kursor/magnet di perangkat sentuh | tidak ada hover; hanya membuang baterai |
| Shader di <768 px | 60 fps fragmen fbm di ponsel = panas + boros; fallback gradien CSS sudah cukup (sama dengan r2-3) |
| Marquee logo / confetti / hover wobble acak | mainan, bukan isyarat fungsi; dilarang gerbang "bukan mainan" |
| Count-up untuk `MTCNA` | bukan angka; mengarang angka untuk dianimasikan = data palsu |
| Tooltip hover-only | semua label hop & catatan keahlian juga muncul lewat fokus keyboard |
| 3D card flip / shadow berubah saat hover (shadow berwarna) | mengganggu keterbacaan; lift cukup via tilt + border |
| Foto/aset berlisensi tak jelas | tidak dipakai; semua ikon tidak ada tambahan (hanya tipografi + SVG favicon repo) |
| `mix-blend-mode`, `transition: all`, animasi `width/height` | dilarang skill/gerbang; `#cur` memakai `scale`, progress memakai `transform` |
| Autoplay audio / suara UI | tidak ada audio sama sekali |
| Favicon/emoji kustom baru | ikon repo dipakai ulang (`assets/favicon.svg`) |

## 9. Belum diverifikasi / risiko jujur

1. **PDF di dalam iframe tidak tampil di Chromium headless** — frame terbukti bernavigasi ke `mtcna.pdf` (log `Page.frameNavigated`), tetapi plugin PDF Chrome tidak merender piksel di mode headless; screenshot `-cert.png` memperlihatkan kotak iframe kosong. Di peramban desktop biasa (dengan PDF viewer) same-origin → render normal; di produksi PDF memang same-origin. **Belum diuji** di Firefox/Safari (object PDF berbeda).
2. **`pointer:fine` bernilai false di Chromium headless** (tanpa pointing device), jadi jalur kursor/magnet/tilt/hover-huruf diuji dengan men-stub `matchMedia` hanya untuk query pointer/hover di harness (`probe2.py`). Kode tetap memakai query asli; di desktop nyata ia bernilai true. Belum diuji di trackpad nyata. (Jalur kursor sudah dicabut 28 Des 2026 — §12.)
3. **Clipboard** diuji dengan izin CDP + klik nyata; di peramban tanpa HTTPS/grant, `navigator.clipboard` menolak → fallback `execCommand` dan toast gagal (`Tidak bisa menyalin otomatis`) — belum diuji di Safari iOS.
4. **View Transitions** hanya ada di Chromium/Safari 18+; Firefox 14x belum (fallback ganti instan sudah ada, diuji via `rm`).
5. **Belum diuji pembaca layar nyata** (hanya atribut ARIA + `aria-live`); urutan baca dialog/palette belum didengar langsung.
6. **Ukuran 262 KB** karena vendor di-inline di mockup; angka produksi (±65,6 KB gzip tambahan) adalah perkiraan terhitung, belum diukur di bundel nyata.
7. **Traceroute** adalah ilustrasi (5 hop, ms perkiraan) — bukan hasil `mtr`/`traceroute` dari server.
8. **Mockbar** (`Beranda/Proyek/CV`) tetap ada seperti r2-3; ia bagian mockup, bukan desain produksi.

## 10. Serah terima ke implementasi (kartu laras `t_5629c306`)

- Ambil `plus.css` → gabung ke CSS situs (token di `:root`), `plus.js` → ganti router lama dengan router baru dari `build_plus.py` (bagian `new_router`) + tambahkan `init*` sesuai urutan di `plus.js` bagian 14.
- HTML: tambahkan `#rp`, tombol `.cmdk-btn` di header, `data-slug`/`data-tags` pada kartu, `.chips` sebelum `#proyek` grid (Home + halaman Proyek), catatan keahlian di `sec-h` Keahlian, section `data-sec="konsol"` di Home ID+EN, tombol salin di `.cbox-acts`, overlay `#pal`/`#dlg`/`#toast`/`#cur` + `<span id="skl-note-live" class="sr">` sebelum footer.
- PDF sertifikat produksi: pakai `/assets/sertifikat/…` (same-origin) — mockup memakai path relatif hanya agar bisa dibuka dari repo.
- Vendor: `<script src="/assets/vendor/gsap.min.js">` + `ScrollTrigger` + `SplitText` (tanpa CDN), muat `defer`, `plus.js` setelahnya.
- Halaman error: gabung `plus-error.css` + `plus-error.js`; perbaiki `paint()` agar memakai `querySelectorAll('.l-<lang>')` (dua pembungkus) dan mengirim event `codechange`; tambahkan label hop sesuai tabel §2.1.
- Kelas `js` di `html` (untuk `.rv`) — tambahkan di skrip paling awal `document.documentElement.classList.add('js')`.

## 11. Cara membuka ulang

```bash
# dari akar repo (VM dev atau salinan lokal)
python3 -m http.server 8123 --bind 127.0.0.1 &
# buka http://127.0.0.1:8123/docs/mockup/r2-3-plus.html  (dan r2-3-plus-error.html?code=503&lang=en)

# bangun ulang dari sumber
python3 docs/mockup/r23plus-src/build_plus.py
python3 docs/mockup/r23plus-src/build_plus_error.py

# uji (butuh Chromium + websockets + server 8123 di atas)
python3 docs/mockup/r23plus-src/probe.py     # screenshot + report.json
python3 docs/mockup/r23plus-src/probe2.py    # animasi + klik nyata
python3 docs/mockup/r23plus-src/nojs.py      # tanpa JS
sloplint docs/mockup/r2-3-plus.html --scope page   # alat internal (vault: catatan operasional)
```

## 12. Revisi pasca-audit — 2026-12-28

Audit ulang `docs/audit-r2-k1-ulang.md` (sela, kartu `t_80f29b59`, 28 Des 2026, atas commit `2ced028`) memutuskan **LULUS DENGAN CATATAN — 0 bloker, 2 catatan** (U-1, U-2) + 1 info (U-3: loader `fl.js` tanpa `onerror`, latar gradien body tetap tampil — tidak perlu tindakan). Tiga revisi menyusul; isi §1–§11 tidak ditulis ulang.

| Butir | Revisi | Angka / bukti | Sumber |
|---|---|---|---|
| #17 Kursor cincin | **Dicabut atas perintah Sir 28 Des 2026** — kembali ke kursor bawaan browser. `#cur` dibuang dari overlay `tools/gen.py`, `initCursor()` + loop `pointermove` dari `assets/js/site.js`, rule `#cur/.on/.hot` + `#cur` di blok reduced-motion dari `assets/css/site.css`. Interaksi lain utuh. | Edge: 6 halaman × 3 viewport (desktop 1280×800, mobile 390×844, RM) = **18/18 status 200**; `getComputedStyle(body).cursor` = `auto`; `#cur` 0; elemen `cursor:none` 0; console 0 error. | Commit `4d857d7`; kartu `t_ebcbbfa1` |
| U-1 `.skl` bertumpuk (audit §2 U-1) | `.skill-list` grid `gap:4px`, `li` `min-height:44px; align-items:center`; `.skl` flex `min-height:44px; padding:0; margin:0; width:100%` → **pitch 48 px, 0 tumpang tindih** (dulu kotak 46 px, pitch 28 px, tumpang tindih 18 px; 5 pasang per halaman ber-skil). | Tinggi `.skl` 44 px, jarak baris 4 px, 0 tumpang tindih, 0 tumpang tindih teks; `elementFromPoint` 4 titik/`.skl` × 9 tombol × 4 halaman × 390/1440 = **288/288** kena tombol sendiri (sebelum: 8 dari 9 `.skl` gagal di 1440). | Commit `1191826`; kartu `t_37894c78` |
| U-2 `.prj.dim` (audit §7 U-2) | `opacity:.72` (=28% pudar) + token teks naik satu tingkat: `.prj-no` → `--teal-ink`, `.prj-role/.mono/.prj-stack` → `--fg-2` (transisi warna 260 ms). `.7` gagal (`--fg-2` 4,475:1); `.72` lolos. | Kontras terendah **4,73:1** (`.prj-no` 5,01; `--fg` 7,11); 5 `.dim` + 1 `.hit` saat fokus keahlian. (Dulu `.93`: lolos kontras terendah 4,69 tetapi peredupan praktis tak terlihat.) | Commit `1191826`; kartu `t_37894c78` |

Catatan penomoran: commit `4d857d7` dan kartu `t_ebcbbfa1` menyebut kursor cincin sebagai "interaksi-12"; di tabel §2 nomor **#12 adalah garis waktu pengalaman** dan kursor cincin adalah **#17**. Yang dicabut `#cur` (kursor cincin); garis waktu pengalaman tetap dipakai.
