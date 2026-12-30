# r4 — KONSOL SHIFT

| | |
|---|---|
| Versi | v1 — 2026-12-29 (WITA) |
| Penulis | rupa (kartu `t_e1b70050`) |
| Status | **Kandidat tidak terpilih** — Sir memilih r5-3 KALIBER (2026-12-30). Tidak pernah di-merge ke `main` dan tidak pernah di-deploy; tinggal di branch `r4` (dari `r3-3d`) sebagai arsip kandidat |
| Dasar | brief r4 · `docs/desain-r3-plus.md` (daftar komponen) · `docs/desain-r3-sanitasi.md` (gate infra) |
| Hasil | `docs/mockup/r4.html` · `docs/mockup/r4-error.html` · sumber `docs/mockup/r4-src/` · 19 PNG `docs/mockup/shots/r4-*.png` |
| Library | **GSAP 3.13.0** (core, di-vendor inline, 72.435 B, *GSAP Standard License* — https://gsap.com/standard-license). Tidak ada library lain. |
| Angka utama | 297 KB → gzip 105 KB (beranda) · 197 KB → gzip 85 KB (error) · 0 error konsol · 8 panel · 41 komponen interaktif |

**Brief, 8 baris.** (1) Satu kandidat R4 saja, arah "creative developer portfolio". (2) Satu konsep mati yang mengikat header, hero, data, proyek, sertifikat, kontak, error — tumbuh dari cara kerja Dasril (jaringan & infra yang bisa koding). (3) Ambil bahasa desain + kualitas gerak dari tiga referensi, jangan tiru palet/aset/teks. (4) Wajib: split-text mask, transisi veil 300–400 ms, hover physics + drag inersia, cursor-follow preview, angka ticker tabular-nums, titik status hidup, satu gerak besar khas konsep, scroll choreography struktural, semua komponen interaktif (daftar r3+), RM/mobile/keyboard/44 px/kontras ≥4,5:1/aria. (5) Jangan bocorkan infra asli. (6) Satu berkas mandiri per halaman, konten CV nyata, dwibahasa ID/EN, tiga view (Beranda/Proyek/CV). (7) Deliverable: `r4.html`, `r4-error.html`, `desain-r4.md`, PNG 1280×800 + 390×844 + 404 + ≥2 state interaktif, cek vision. (8) Commit + push branch `r4`; `main` dan deploy tidak disentuh.

---

## 1. Konsep — KONSOL SHIFT (`dasril.my.id` sebagai konsol shift operator jaringan)

**Satu kalimat: situs ini adalah konsol shift milik satu operator jaringan — header, hero, data, proyek, sertifikat, kontak, dan halaman 404 semuanya objek di dalam konsol yang sama.**

Yang dipakai dari brief: **(a) NOC console**, dipertajam jadi *shift console*: bukan dashboard grafik yang "menggambarkan" pekerjaan, melainkan **objek kerja itu sendiri** — dasbor yang dibuka operator waktu jaga (shift) untuk memantau jaringan, membaca log, dan menutup tiket.

Kenapa ini yang terkuat:

| Opsi | Kenapa tidak / kenapa dipilih |
|---|---|
| (b) shell / terminal | Paling dekat dengan `hancore.dev` → hasilnya tiruan referensi. Shell juga menuntut pengunjung hafal perintah; yang membaca CV ini juga rekruter dan klien retail, bukan operator. Terminal-hero sudah jadi genre (hampir semua portofolio dev). |
| (c) lab / rak fisik | Butuh 3D/aset berat, lemah di ponsel, dan interaksi kabel gampang jatuh jadi mainan (informasi sedikit, gerak banyak) — bertabrakan dengan aturan "bukan gimmick". |
| (d) telemetry index ala carter | Bahasanya sudah dipinjam (HUD), tapi kalau konsepnya cuma "index editorial + HUD", hasilnya tiruan. |
| **(a) NOC console → KONSOL SHIFT** | **Dipilih.** Pekerjaan Dasril memang kerja shift: on-call, jaga jaringan klien, 100+ titik CCTV, 20–40 kasus PC, lalu malamnya menulis kode & merawat homelab. Konsol adalah benda kerja harfiahnya. Setiap blok CV punya padanan objek konsol tanpa dipaksa: 4 angka = **metrik panel**, pengalaman = **log shift**, proyek = **tiket**, sertifikat = **PDF di panel dokumen**, keahlian = **chip filter**, jaringan = **topologi yang membangun sendiri**, 404 = **alarm (rute putus)**. |

Yang diambil dari referensi (bahasa desain & kualitas gerak, bukan palet/teks/aset):
- `carterogunsola.com` → **telemetry HUD** di tepi atas (di sini: nilai nyata — status tautan, UTC, SHIFT, TTFB, BACA%), index proyek bergaya tabel, ⌘K palette.
- `hancore.dev` → **diegetic UI**: antarmukanya objek karyanya sendiri (di sini: log stream & konsol, bukan buffer Vim).
- `mathiasadolfsson.dev` → **kepadatan interaksi**: tiap blok bisa disentuh, preview hidup, angka counter.

Yang membuatnya bukan tiruan: palet **phosphor hijau di atas hitam grafit** (bukan monokrom editorial carter, bukan hitam-putih hancore), tipografi Space Grotesk + IBM Plex Mono, dan objeknya sendiri: **log shift yang mengetik dirinya**, **topologi 8 node yang membangun sendiri saat digulir**, **tiket T-01..T-06**, **alarm 404 dengan 5 hop**.

Bukan gimmick — tiap gerak harus bisa dijawab "info/fungsi apa yang didapat":
- Log mengetik → urutan waktu CV (2020 → 2026) adalah isi hero; setelah selesai, semua baris terbaca utuh, lalu berhenti di heartbeat.
- Topologi membangun saat gulir → struktur (siapa → edge → situs → 3 layanan → lapangan) dibaca bertahap, bukan parallax hiasan.
- Veil transisi → menutup tukar view dan menyebut tujuan (`MEMUAT · PROYEK`).
- Telemetry → **semua nilai nyata** (kecuali SHIFT yang memang durasi sesi): `navigator.onLine` + event `online/offline`, jam UTC, TTFB dari Navigation Timing, persen baca dari posisi gulir, nomor panel dari seksi yang sedang di layar.
- Peek window → pratinjau isi tiket sebelum klik (hemat satu klik/dialog).
- Angka ticker → angka CV (100+, 20–40, 3.61) adalah isi, bukan hiasan.

---

## 2. Peta konsol

| ID | Seksi | Objek konsol | Isi nyata |
|---|---|---|---|
| P-00 | Beranda | **shift.log** (tty0, tail -f) | Nama, role, CTA; 11 baris log = kronologi CV 2020→2026 + MTCNA + homelab + 6 proyek |
| P-01 | Ringkas | 4 kartu metrik (S-01…S-04) | 100+ kamera CCTV · 20–40 kasus PC · MTCNA 2602NA6309 · IPK 3.61 |
| P-02 | Topologi | kanvas 2D, 8 node / 8 tautan | Anda → Edge (Cloudflare Tunnel) → Situs (nginx) → 3 VM (Proxmox VE) → Pantau (pemantauan internal); Edge → Lapangan (Prima Karya) → Router (MikroTik) → CCTV/NVR (100+ titik) |
| P-03 | Keahlian | 19 chip (4 grup) + bar pemakaian | 4 grup keahlian CV; chip menyorot tiket & pekerjaan terkait |
| P-04 | Log shift | timeline 2 pos | Prima Karya (sejak Des 2025, aktif) · PT Sinar Galesong Pratama (Okt–Des 2024) |
| P-05 | Tiket | tabel tiket T-01…T-06 | 6 proyek + repo publik; filter Semua 6 · Web 4 · Python 2 · Android 1 · Infrastruktur 2 |
| P-06 | Sertifikat | 5 kartu C-01…C-05 | MTCNA · EF SET C1 · Oracle Academy · Digitalent VSGA · Prokerna; **6 tautan PDF** `assets/sertifikat/` |
| P-07 | Pendidikan & bahasa | ring IPK + 2 bar bahasa | UM Makassar (S1 Informatika, lulus Jan 2026, IPK 3.61) · SMK Muh. 2 Bontoala 2020 · Indonesia 100 · Inggris 66 (EF SET C1) |
| P-08 | Kontak | panel dispatch | dasril.hasdar27@gmail.com · salin email · CV PDF · github/LIinz27 |
| — | View `#proyek` | 6 tiket + deskripsi panjang | filter sama, tersinkron dengan Beranda |
| — | View `#cv` | satu lembar setara PDF CV | ringkasan, pengalaman, 5 kartu proyek CV, sertifikat, pendidikan/bahasa, kontak |
| — | `r4-error.html` | **ALARM · NO ROUTE TO HOST** | 6 kode (403/404/410/500/502/503), rute 5 hop (ANDA → EDGE → SITUS → RUTE → BALASAN), alarm.log |

Telemetry strip (atas, tinggi 30 px): `● TAUTAN UP` · `UTC` · `SHIFT` · `TTFB` · `BACA` · `PANEL 0X/08 · NAMA`. Di ponsel: TAUTAN, UTC, PANEL (sisanya disembunyikan lewat CSS, bukan dihapus dari DOM).

---

## 3. Sistem desain (token)

Ditulis sebagai custom property di `docs/mockup/r4-src/r4.css`; tidak ada warna/ukuran ad-hoc di luar token.

| Token | Nilai | Pakai |
|---|---|---|
| `--bg` | `#090c0b` | latar |
| `--panel` / `--panel-2` / `--panel-3` | `#0f1513` / `#131b18` / `#18211d` | kartu, bar log, hover |
| `--line` / `--line-2` / `--line-3` | `#1c2722` / `#2b3a33` / `#3a4d44` | hairline, border kontrol, border aktif |
| `--fg` / `--fg-2` / `--muted` | `#e9efe9` / `#c0cbc2` / `#8d9b91` | teks utama / sekunder / label |
| `--sig` / `--sig-2` / `--sig-bg` / `--sig-ink` | `#6df0a6` / `#b4ffd5` / `#0e2a1d` / `#04150c` | sinyal (aksen), chip aktif, teks di atas sinyal |
| `--warn` / `--alarm` / `--alarm-bg` | `#ffb86b` / `#ff8d8d` / `#2a1212` | log WARN, alarm/kode error |
| `--mono` / `--disp` | IBM Plex Mono 500 / Space Grotesk var 300–700 | konsol / display |
| Skala jarak | 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96 px | `--s1…--s9` |
| Radius | 3 px (kontrol) · 6 px (panel) | `--r`, `--r-2` |
| Elevasi | `0 30px 80px -50px rgba(0,0,0,.9)` (log) · `0 40px 100px -40px` (overlay) · kartu hover `0 22px 44px -30px` | bayangan keras, tanpa glow |
| Fokus | `outline: 2px solid var(--sig); outline-offset: 3px` | `:focus-visible` global |
| Ikon | SVG inline, grid 24×24, stroke 1.9, `stroke-linecap/linejoin: round` | unduh, cari, dokumen, panah teks |
| Latar | grid 64 px `rgba(120,160,140,.07)` dengan mask radial di atas | `body::before` |

Kontras (WCAG 2.x; diukur dari `getComputedStyle` pada DOM hidup, Chromium 145 headless, 2026-12-29):

| Pasangan | Rasio | Contoh |
|---|---|---|
| `--fg` / `--bg` | **16,83** | h2, tombol ghost |
| `--fg-2` / `--bg` | **11,75** | paragraf, `.lnk`, isi log |
| `--fg` / `--panel` | **11,05** | label kartu |
| `--fg-2` / dialog `#0c1210` | **11,32** | isi dialog |
| `--muted` / `--bg` | **6,76** | pmeta, role, tanggal, status filter |
| `--muted` / `--panel` | **6,36** | stat-k, chip-c, chip-n |
| `--muted` / tele `#070a09` | **6,84** | telemetry strip |
| `--muted` / `--panel-2` | **6,04** | bar & kaki log |
| `#7f8e84` / `--bg` | **5,71** | timestamp log, `.topo-hint`, hop `is-off` |
| `--sig` / `--bg` | **13,72** | role di log shift, judul aktif |
| `--sig` / `--panel` | **12,90** | tautan PDF sertifikat |
| `--sig-ink` / `--sig` | **13,12** | tombol primer |
| `--fg-2` / tele | **11,89** | angka telemetry |

Terendah = **5,71:1** (timestamp log & hint topologi) — di atas 4,5:1. Garis (`--line*`) bukan teks, tidak masuk syarat teks.

Tipografi: display `clamp(44px, 6.5vw, 90px)` untuk H1 hero (letter-spacing −0.035em), H2 `clamp(26px,3.2vw,40px)`, body 16 px/1.62, mono mikro 10–12 px untuk label; semua angka pakai `font-variant-numeric: tabular-nums` (`.tnum`).

Breakpoint: 1100 (tiket → 2 baris grid, telemetry 4 item), 980 (hero 1 kolom, stats 2 kolom, certs 2, error 1 kolom), 760 (nav rapat, log 11,5 px, skills 1 kolom), 560 (stats 1 kolom baris, `.brand-t` disembunyikan, peek dimatikan).

---

## 4. Inventaris animasi

Kolom **RM** = perilaku saat `prefers-reduced-motion: reduce` (blok CSS global mematikan `animation`/`transition`; JS membaca `matchMedia` dan melewati tween; isi tidak pernah bergantung pada animasi untuk terlihat — diukur: `.rv` opacity 0 = **0**, `.wi` bertransform = **0**).

### 4.1 Sistem & gerak besar

| # | Komponen | Gerak | Properti | Durasi · easing | Pemicu | RM | a11y |
|---|---|---|---|---|---|---|---|
| 1 | **shift.log** (hero) | **Gerak besar A** — log mengetik dirinya: 4 baris pertama muncul instan (55 ms), sisanya per karakter + kursor blok berkedip; setelah selesai, heartbeat tiap 6,5 s | `textContent` + `.cur` | 8 ms/karakter · 130 ms antar baris · `steps(1)` untuk kursor | muat halaman · ganti bahasa (log diulang dalam bahasa baru) | 11 baris langsung tampil penuh, tanpa kursor/heartbeat | `aria-live="off"` (dekoratif); isi yang sama ada di P-04/P-07 |
| 2 | **Topologi** (P-02) | **Gerak besar B** — 8 tautan menggambar mengikuti gulir, node muncul saat tautannya tiba, 5 paket berjalan di tautan yang sudah penuh | canvas 2D: bezier per fraksi, radius node, posisi paket | progres `lerp 5,5/s` ke target gulir; paket 0,16–0,32 lebar/detik | gulir (posisi panel di viewport) | gambar penuh statis (`prog=1`), tanpa paket, tanpa loop rAF | kanvas `aria-hidden`; 8 nama node ada di chip `<button>` + readout `role=status` |
| 3 | **Veil** transisi view & bahasa | Bidang penuh turun menutup, isi ditukar, lalu lanjut keluar | `yPercent` (−101 → 0 → 101) | **180 ms `expo.out`** + jeda 20 ms + **170 ms `power3.inOut`** = ±370 ms | klik nav / tombol ID·EN | tanpa veil (langsung) | `aria-current` pindah; fokus tidak dicabut; `pointer-events` blokir selama veil |
| 4 | **Telemetry strip** | Nilai hidup: UTC per detik, SHIFT (durasi sesi), status tautan dari `online/offline`, TTFB (Navigation Timing), BACA (posisi gulir), nomor panel | teks | 1 s · tanpa easing | waktu · gulir · event jaringan | jalan (tanpa transisi) | strip `role="status"`; nilai berupa teks |
| 5 | **Split-text mask** (H1 ×3, H2 ×8) | Kata dibungkus `.w` (overflow hidden) + `.wi` naik dari bawah | `yPercent 108 → 0` | **800 ms `expo.out`**, stagger 45 ms/kata | masuk viewport (atau view aktif) | `transform: none` (langsung tampil) | tetap teks biasa (span), bukan gambar |
| 6 | **Reveal isi** (`.rv` ×41) | opacity + naik 14 px | `opacity`, `y` | 500 ms `power3.out`, delay 55 ms/kerabat (maks 6) | masuk viewport · ganti view | opacity 1 paksa | — |
| 7 | **Garis panel** (`.pline` ×8) | `scaleX 0→1` dari kiri | `transform` | 820 ms `var(--ease)` | masuk viewport | garis penuh | dekoratif |
| 8 | **Angka ticker** (`[data-count]` ×6: 100+, 20, 40, 3.61 ×2) | count-up 0 → nilai | teks + `tabular-nums` | 1050 ms `power2.out` | masuk viewport | nilai final | angka asli di DOM |
| 9 | **Bar & ring** (`[data-grow]` ×25: bar 19 chip, ring IPK, 2 bar bahasa, 2 bar progres) | `scaleX(var(--v))` / `stroke-dashoffset` | `--v` kustom | 600–1100 ms `var(--ease)` | masuk viewport | penuh | `role=progressbar` + `aria-valuenow` pada bar bahasa; angka teks selalu ada |
| 10 | **Timeline log shift** | `.tl` tumbuh mengikuti gulir; titik `.is-cur` per pos yang sedang dibaca | `height`, kelas | rAF langsung | gulir | tinggi penuh, tanpa transisi | dekoratif (posisi ada di teks) |
| 11 | **Panel sampul 404/403/…** | Lihat §4.3 | | | | | |

### 4.2 Fisika pointer (hanya `pointer: fine`; di ponsel mati)

| # | Komponen | Gerak | Properti | Durasi · easing | Pemicu | RM | a11y |
|---|---|---|---|---|---|---|---|
| 12 | Kartu metrik `.stat` & kartu sertifikat `.cert` | hover: **angkat 3 px + skala 1,02**; lepas: **spring** | `y`, `scale` | masuk 300 ms `back.out(2)` · lepas 550 ms `elastic.out(1, 0.55)` | pointerenter/leave (mouse) | tanpa transform | kartu tetap elemen semantik (`a`, `article`) |
| 13 | Baris tiket `.tkt` | angkat 3 px; judul & panah ikut menyala, panah geser (3, −3) | `y`, warna, `transform` panah | masuk 260 ms `power3.out` · lepas 450 ms `elastic.out(1, 0.6)` | hover baris | tanpa transform | — |
| 14 | Chip, filter, node chip, nav | `translateY(-2px)` + border/warna | `transform`, warna | 220 ms `var(--ease)` | hover / focus-visible | tanpa transisi | `:focus-visible` 2 px |
| 15 | Tombol `.btn` | tekan: `scale(.985)` + 1 px | `transform` | 120 ms · lepas 180 ms | `:active` | tanpa transform | target ≥44 px |
| 16 | Panah teks `→`/`↗` | geser 4 px | `transform` | 260 ms `var(--ease)` | hover tautan | mati | `aria-hidden` |
| 17 | **Peek window** (cursor-follow) | jendela 320 px mengikuti kursor dengan **tundaan = magnet** (mengejar posisi, maks 26 px di kanan–bawah kursor, dijepit ke viewport); muncul `scale .95→1`, keluar `scale .96` | `x`, `y` (`gsap.quickTo`), `opacity`, `scale` | posisi **400 ms `power3.out`** · muncul 240 ms · keluar 160 ms `power2.in` | hover baris tiket (mouse, lebar >980 px) | tidak dibuat | isi peek = info yang sama dengan dialog; tidak menangkap pointer (`pointer-events:none`) |
| 18 | **Drag topologi + inersia** | seret menggeser peta (klamp ±78 px x, ±47 px y); lepas → meluncur lalu kembali pegas; klik menandai node | `pan.x/y`, `pan.vx/vy` | inersia ×0,93/frame · kembali 0,18/frame | pointerdown+move di kanvas (touch: `touch-action: pan-y`, gulir vertikal tetap) | drag mati | node tetap bisa dipilih lewat 8 chip (keyboard) |

### 4.3 Halaman error (`r4-error.html`)

| # | Komponen | Gerak | Properti | Durasi · easing | Pemicu | RM | a11y |
|---|---|---|---|---|---|---|---|
| E1 | Kode error 403/404/410/500/502/503 | ganti angka (mask `.w`/`.wi`), judul, paragraf, `alarm.log`, rute | `yPercent` | 620 ms `expo.out` | klik chip kode · `#403` di URL | angka langsung | chip `aria-pressed`, `role=status` pada pembaca rute |
| E2 | **Rute 5 hop** | garis terisi hop demi hop + paket meluncur dan berhenti di hop gagal (skala 1,5), hop yang tak tercapai redup | `scaleX` garis, `x` paket, kelas `is-ok/is-stop/is-off` | 340 ms/hop `power1.inOut` + denyut 160 ms | muat · ganti kode · **Putar ulang rute** | garis penuh, paket disembunyikan | 5 tombol hop + `role=status` "hop 04/05 · RUTE…" |
| E3 | Hop chip | hover/focus → readout menyebut hop itu & statusnya (`ok` / `berhenti di sini` / `tidak pernah tercapai`) | teks | langsung | hover / focus | sama | — |
| E4 | `alarm.log` | typewriter 7 ms/karakter, 7–9 baris; record di-snap ke bawah (tak ada baris terpotong) | `textContent` | 7 ms/char · 110 ms antar baris | muat · ganti kode | semua baris langsung | `aria-live` tidak dipakai (teks pengganti ada di kiri) |
| E5 | Telemetry alarm | ALARM + kode, UTC, SHIFT, TTFB nyata, jumlah hop, `ALARM · HOP n/5` | teks | 1 s | waktu / ganti kode | jalan | `role=status` |

### 4.4 Komponen interaktif (bukan animasi) — paritas daftar r3+

Semua yang ada di `docs/desain-r3-plus.md` §2 yang relevan ada, dengan pola yang sama:

| Komponen r3+ | Bentuk di r4 | Bukti |
|---|---|---|
| Topbar nav, bahasa | nav 3 view (`aria-current`), tombol ID/EN (`aria-pressed`, `<html lang>` diubah) | uji: `data-view="proyek"`, `lang="en"` |
| Command palette | Ctrl/Cmd+K, `/`, tombol Cari → **41 entri** (3 view, 8 panel, 6 tiket, 19 chip, 5 sertifikat), combobox+listbox, `aria-activedescendant`, `<mark>`, ↑↓ Home End Enter Esc, latar `inert` | uji: 'turnitin' → 1 hasil, Enter → dialog + `#proyek-code-turnitin` |
| Kartu angka → lompat bagian | anker `#s-log` / `#s-sertifikat` / `#s-pendidikan` + smooth scroll | 4 kartu |
| Chip keahlian (19) | `aria-pressed`, bar pemakaian, sorot tiket & pekerjaan, redupkan yang lain, `role=status` | uji: js → "3 proyek dan 0 pekerjaan disorot", 3 tiket redup; cctv → "0 proyek dan 1 pekerjaan disorot" |
| Filter proyek (5 chip) | tersinkron di Beranda **dan** Proyek, status `aria-live` | uji: python → 2/2 baris, "2 proyek ditampilkan · filter Python" |
| Dialog detail proyek | role=dialog, focus trap, Esc, latar `inert`, scroll lock, deep link `#proyek-<slug>`, **Salin tautan** + toast | uji: focus → `dlgX`, Esc → hash `#home`, `inert=false` |
| Dialog pratinjau sertifikat | iframe PDF, **tab** untuk Oracle (2 PDF), `aria-selected`, tombol Unduh | uji: Oracle → 2 tab, `src=…/oracle-database-sql.pdf` |
| Salin email + toast | `data-copy` → toast `role=status` | uji: "Email disalin: dasril.hasdar27@gmail.com" |
| Timeline pengalaman | garis progresif, titik `is-cur`, hover band | P-04 |
| Nomor batch | ID berurut: `P-01…P-08`, `S-01…S-04`, `T-01…T-06`, `C-01…C-05`, node `01–08`, `HOP 01–05` | terlihat di tiap objek |
| Peek / pratinjau | jendela ikut kursor (baru r4) | lihat §4.2 #17 |
| Topologi node chip (8) | `aria-pressed`, hover/focus → sorot node + readout, klik pin | uji: klik chip 03 → readout "NODE 03 Situs — nginx · berkas statis", `aria-pressed` 1 |
| Putar ulang rute (error) | tombol nyata, mengulang E2 + E4 | ada |
| Reduce-motion | 1 sistem, lihat §5 | diukur |

Tombol/tautan nyata semua (`<button>`, `<a href>`), fokus terlihat, skip link "Lewati ke isi".

---

## 5. Reduced motion, ponsel, fokus, target

| Uji | Hasil (Chromium 145 headless, SwiftShader, 2026-12-29) |
|---|---|
| `prefers-reduced-motion: reduce` | `.rv` opacity 0 = **0** dari 41 · `.wi` bertransform = **0** dari 31 · topologi `prog=1` (gambar penuh) · log 11 baris langsung · tanpa kursor/heartbeat · veil `display:none` |
| Ponsel 390×844 | `scrollWidth − clientWidth` = **0** · peek dimatikan (`display:none`) · kanvas 2D jalan (tanpa WebGL) · label kanvas diganti nomor node; nama ada di chip |
| Desktop 1280×800 | `scrollWidth − clientWidth` = **0** |
| Fokus keyboard | `:focus-visible` 2 px `--sig`; dialog/palette: latar `inert` + focus trap + Esc + fokus kembali ke pemicu |
| `aria` | `role=dialog aria-modal aria-labelledby` (3 dialog), `role=combobox/listbox/option` + `aria-activedescendant` (palette), `role=status aria-live=polite` (status chip, filter, baca rute, toast, readout topologi), `role=progressbar` (2 bar bahasa), `aria-pressed` (chip, fchip, nchip, lang, kode error), `aria-current` (nav), `aria-hidden` (kanvas, ornamen) |
| Target sentuh ≥44 px (tinggi terukur) | Cari 44 · nav 44 · lang 44 · fchip 44 · chip 44 · nchip 44 · cert-pdf 44 · tkt-repo 44 · btn 46 · copy 46 · dlg-x 44 · dialog btn 46 · palette option 45 · palette input 45 · kode error 44 · hop 44 |
| Judul & bahasa | `<title>` per halaman, `<html lang>` ikut bahasa, heading berjenjang (h1 → h2 → h3/h4) |
| Kontras | terendah 5,71:1 (tabel §3) |

---

## 6. Library, ongkos byte

| Bagian | `r4.html` | `r4-error.html` |
|---|---|---|
| CSS + 2 font (base64 woff2) | 95.140 | 95.140 |
| GSAP 3.13.0 core (vendor inline) | 72.437 | 72.437 |
| App JS (`r4.js` / `r4-error.js`) + data JSON | 61.237 *(49.841 + 11.379)* | 22.359 *(10.963 + 11.379)* |
| Markup + sisanya | 69.823 | 7.037 |
| **Total** | **298.682 B** | **197.018 B** |
| **gzip −9** | **104.981 B** | **84.597 B** |

Sumber di `docs/mockup/r4-src/`: `build_r4.py` 53.450 · `r4.css` 45.260 · `r4.js` 49.841 · `r4-error.js` 10.963 · `fonts/` 37.192 (2 woff2) · `vendor/gsap.min.js` 72.435 · `cdp_shot.mjs` 9.643 (alat tangkap layar).

- **GSAP 3.13.0** — hanya core (`gsap.min.js`, 72.435 B, di-vendor lalu di-inline supaya berkas tetap mandiri dan bisa dibuka luring). Lisensi: *GSAP Standard License* (`https://gsap.com/standard-license`, 2025 GreenSock/Webflow — gratis untuk penggunaan komersial, tanpa atribusi wajib di halaman). Dipakai untuk: tween reveal/hero, `quickTo` (peek), `overwrite`, easing `expo.out/power3/back/elastic`. **Tidak** memakai plugin ScrollTrigger / SplitText / InertiaPlugin — split kata, scrub gulir, dan inersia drag ditulis sendiri (~4 KB) supaya tidak menambah 100 KB plugin.
- **Font**: Space Grotesk (variable, SIL OFL 1.1) + IBM Plex Mono 500 (SIL OFL 1.1), berkas yang sama dengan `r3-src/fonts`, di-embed base64 (sudah ada di repo, bukan aset baru).
- Tanpa jaringan saat dibuka: tidak ada `fetch`, tidak ada CDN, tidak ada gambar eksternal (PDF sertifikat relatif `../../assets/sertifikat/…`, hanya dimuat saat dialog dibuka).
- Biaya gravitasi untuk live nanti: berkas ini masih memuat data JSON 2 bahasa (11,4 KB) + semua view dalam satu HTML; kalau dipecah per halaman, tiap halaman ± 210–230 KB. gzip 105 KB setara satu foto JPEG kecil.

---

## 7. Apa yang ditolak

| Usulan | Keputusan | Alasan (1 baris) |
|---|---|---|
| Toggle tema terang/gelap | **TOLAK** | Situs ini gelap saja (seperti live); tema kedua = tabel kontras & token kedua, tanpa permintaan. |
| Three.js / WebGL | **TOLAK** | Konsep ini tidak butuh GPU; kanvas 2D cukup (hemat ±660 KB + jalan di ponsel). |
| Lenis smooth-scroll | **TOLAK** | Scrub gulir sudah rAF sendiri; library scroll buatan mengganggu keyboard/touch dan menambah byte. |
| Magnet pada tombol CTA | **TOLAK** | Tarikan tombol tidak memberi informasi (sama seperti keputusan r3). Magnet hanya di peek window, karena di sana ia memang mengejar kursor dan membawa isi. |
| Tilt 3D kartu / flip kartu sertifikat | **TOLAK** | Memiringkan teks menurunkan keterbacaan; isi belakang kartu justru informasi (diganti dialog pratinjau PDF). |
| Marquee, partikel debu, LED berkedip, bob idle | **TOLAK** | Gerak terus-menerus tanpa info; titik status berkedip hanya di penanda "hidup" (SHIFT aktif, TAUTAN, ALARM). |
| Skeleton / loading bar palsu | **TOLAK** | Berkas lokal, tak ada pemuatan; `BACA %` diukur dari gulir nyata. |
| Kursor kustom | **TOLAK** | Sudah dicabut di r2; peek window menggantikannya dengan fungsi. |
| Efek ketik pada heading / nama | **TOLAK** | Nama adalah hal pertama yang harus terbaca; cukup split-mask per kata. |
| Form kontak palsu | **TOLAK** | Tidak ada backend — form yang tak mengirim apa-apa = fungsi palsu. |
| Status "selesai" karangan per proyek | **TOLAK** | Tidak ada status kanonik per tiket di CV; yang dipakai hanya tahun + tag kategori. |
| Glitch/CRT pada 404 | **TOLAK** | Mengganggu keterbacaan kode error; identitas alarm sudah dibawa oleh warna + hop. |

---

## 8. Sanitasi infra

Gate yang sama dengan `docs/desain-r3-sanitasi.md` §2 (pola tidak ditulis literal di sini, lihat dokumen itu):

```bash
# pola: VM10[0-9] | 192\.168 | Graf[a]na | Lok[i] | Besze[l] | 9Rout[e]r | Jellyf[i]n | Tailscal[e]
#        + app-serve[r] | mon-serve[r] | ai-serve[r] | Verito[n] | i3-1010[5] | Prometheu[s] | :20[0-9]{3}
grep -rEn '<pola>' docs/mockup/r4.html docs/mockup/r4-error.html docs/mockup/r4-src/ docs/desain-r4.md | wc -l
# → 0
```

Yang **sengaja ada** (generik, sudah di CV/situs live): `Proxmox VE`, `3 VM`, `nginx`, `Cloudflare Tunnel`, `MikroTik`, `MTCNA 2602NA6309`, `layanan internal` → ditulis `pemantauan internal`, domain `dasril.my.id`, `github/LIinz27`, email. Tidak ada IP, nomor VM, nama host, nama layanan internal, port, path internal.

---

## 9. Bukti ukur (2026-12-29, Chromium 145 headless, `docs/mockup/r4-src/cdp_shot.mjs`)

| Uji | Hasil |
|---|---|
| Muat beranda 1280×800 & 390×844 | 0 error/peringatan konsol (19 job tangkapan, `logs: []` semua) |
| `scrollWidth − clientWidth` | 1280: **0** · 390: **0** · error 390: **0** |
| Antrean reveal beranda | 91 item (41 `.rv` + 11 split + 6 count + 25 grow + 8 pline); setelah gulir sampai bawah: **0** belum jalan, **0** opacity 0 |
| View CV | 13 `.rv` → **0** yang tak terlihat setelah view dibuka |
| Topologi | 8 node, 8 tautan, `prog` 0.96 pada gulir y=1050, 1.0 saat panel penuh; paket hanya di tautan yang sudah penuh |
| Ganti view (klik nav) | view `proyek`, `aria-current` pindah, veil kembali ke `-101%`, telemetry `TAMPILAN · PROYEK` |
| Palette | Ctrl+K → buka, fokus `palIn`, `main.inert=true`, **41 entri** (terakhir `Prokerna`); 'turnitin' → 1 hasil `Code-Turnitin`; Enter → dialog, hash `#proyek-code-turnitin`, fokus `dlgX`; Esc → modal null, `inert=false`, hash `#home`, `body.overflow=''` |
| Filter Python | Beranda 2, Proyek 2 baris; chip `aria-pressed` hanya python (2 salinan view); status "2 proyek ditampilkan · filter Python" |
| Chip JavaScript | 1 chip pressed, status "3 proyek dan 0 pekerjaan disorot", 3 tiket `.is-dim`, filter direset ke `all` |
| Chip CCTV/NVR | "0 proyek dan 1 pekerjaan disorot", 2 blok pekerjaan `.is-rel` (Beranda + CV) |
| Dialog sertifikat Oracle | 2 tab (dedupe), `src=../../assets/sertifikat/oracle-database-sql.pdf`, judul `Oracle Academy`; PDF ter-render di iframe (cek vision) |
| Salin email | toast "Email disalin: dasril.hasdar27@gmail.com", `is-on=true` |
| Ganti bahasa (klik EN) | `lang="en"`, `<html lang="en">`, H2 "Summary", status "6 projects shown · filter All", log diulang dalam EN, veil bersih (`yPercent` kembali −101%, class `is-on` hilang) |
| Deep link `#proyek-sceatt` | view `proyek`, modal `dlgOvl`, judul `Sceatt`, `data-copy` = `<url>#proyek-sceatt` |
| Error 500 | stop hop 3 (ok 2, off 2), readout "hop 03/05 · SITUS — nginx · proses gagal di hop 3", panel `ALARM · HOP 3/5`, alarm.log 7 baris |
| Error 403 | "hop 02/05 · EDGE — Cloudflare Tunnel · ditahan di gerbang" |
| Error EN | "The firewall refused this request." |
| Telemetry (nyata) | `TAUTAN UP` · `UTC 15:37:02` · `SHIFT 00:00:02` · `TTFB 1 ms` · `BACA 52%` (gulir 2400) · `PANEL 04/08 · LOG SHIFT` |
| Log record snap | mobile 390: 1 `.lg.is-clip` (record utuh yang disembunyikan) → log mulai dari baris utuh; desktop 0 |
| RM | `.rv` opacity 0 = 0, `.wi` transform ≠ none = 0, topologi `prog=1`, log 11 baris |

**Cek vision (19 PNG, `docs/mockup/shots/r4-*.png`):** desktop — telemetry tidak terpotong, nama 2 baris tidak tumpah, log 11 baris terbaca, hero dua kolom seimbang; mobile — tidak ada overflow, header rapat tetapi tidak bertabrakan, log mulai dari record utuh; 404 & 404-mobile — `404` besar, 6 chip kode, 5 hop berjajar, hop 4 menyala, hop 5 redup; topologi — 8 label node tidak bertabrakan dan tidak menempel tepi; log shift — timeline, chevron, status `AKTIF`/`SELESAI` rapi; peek — jendela T-03 Sceatt menutupi ruang kosong antar kolom, baris tetap terbaca; palette — 4 hasil, baris terpilih bergaris kiri hijau; dialog — judul, role, paragraf, tag, tombol; sertifikat — PDF MTCNA ter-render di dalam iframe; CV — `TAMPILAN · CV` dan nav CV aktif; EN — tidak ada sisa bahasa Indonesia di label UI; error-500 — hop 3 menyala, `ALARM · HOP 3/5`.

---

## 10. Bug yang ditemukan & diperbaiki selama pengerjaan

1. **Overflow horizontal 390 → 473 px.** `.top-r` (Cari + ID/EN) melebar keluar; `.brand-t` (teks nama) tidak disembunyikan. Perbaikan: `brand-t` hilang ≤560 px, padding nav 6 px, gap 6 px → `scrollWidth 390`.
2. **Veil tertahan menutup setelah ganti bahasa.** Token `S.tok` dipakai bersama oleh veil dan typewriter log; `startLog()` menaikkan token → callback veil menolak jalan dan veil berhenti di `yPercent 0`. Perbaikan: token terpisah (`veilTok` / `logTok`) + tween bertingkat dengan `killTweensOf`, bukan timeline.
3. **Esc tidak benar-benar menutup palette.** Escape menutup overlay tapi `PAL.open` tetap `true` → `palOpen()` berikutnya keluar lebih awal. Perbaikan: Escape memanggil `palClose()` bila palette terbuka.
4. **Chip keahlian langsung mati saat filter aktif.** `setSkill()` memanggil `applyFilter('all')`, dan `applyFilter()` memanggil `setSkill(null)` → skill yang baru di-set terhapus. Perbaikan: `clearSkill()` terpisah; urutan `applyFilter('all')` dulu, baru set skill.
5. **Dialog sertifikat Oracle menampilkan 4 tab.** `data-cert="2"` ada di dua salinan (Beranda + CV). Perbaikan: dedupe berdasarkan `data-pdf`.
6. **Tutup dialog proyek lewat Esc / klik latar meninggalkan `#proyek-…` di URL.** Perbaikan: reset hash ada di `closeOverlay()` untuk `dlgOvl`.
7. **Telemetry `PANEL 08/08 · KONTAK` terbawa ke view CV/Proyek.** Seksi Beranda yang disembunyikan tetap punya `rect.top = 0`. Perbaikan: lewati elemen tanpa ukuran; view lain menampilkan `TAMPILAN · X`.
8. **`aria-current` nav kosong saat muat pertama.** `paintView()` tidak dipanggil waktu init. Perbaikan: `markNav(S.view)` di `init`.
9. **Baris log terpotong di tengah record** (bottom-anchored, ponsel → potongan `Bontoala, Makassar` tanpa timestamp, tampak seperti data rusak). Perbaikan: `logFit()` menyembunyikan record yang tak muat (`visibility:hidden`) setelah tiap baris; mask gradien dihapus.
10. **Reveal tidak jalan untuk elemen yang "dilewati" saat loncat** (anchors/End). Perbaikan: syarat reveal `r.top < vh*0.9` (elemen di atas viewport langsung tampil).
11. **Palette baris & input 43 px** (<44). Perbaikan: `min-height: 46px` → terukur 45 px.
12. **Kontras di bawah 4,5:1**: timestamp log 3,55 · topo-hint 4,35 · hop `is-off`. Perbaikan: warna `#7f8e84` → 5,71:1 (diukur ulang).
13. **Palette hanya 40 dari 41 entri** (potong `slice(0,24)`, lalu 40). Perbaikan: 60.
14. **Telemetry karangan (RTT/PKT acak).** Diganti nilai nyata: status tautan `navigator.onLine`, TTFB Navigation Timing, `BACA` posisi gulir — supaya HUD tidak memuat angka palsu.

---

## 11. Berkas

| Berkas | Isi |
|---|---|
| `docs/mockup/r4.html` | Beranda + view Proyek + view CV, 1 berkas mandiri (297 KB) |
| `docs/mockup/r4-error.html` | Halaman alarm 403/404/410/500/502/503 (197 KB) |
| `docs/mockup/r4-src/r4.css` | token + komponen (45 KB) |
| `docs/mockup/r4-src/r4.js` | shell (view, lang, veil, hash), split/reveal, telemetry, log, topologi, peek, hover, filter, chip, palette, dialog, toast |
| `docs/mockup/r4-src/r4-error.js` | alarm log, rute 5 hop, ganti kode, ulang, bahasa |
| `docs/mockup/r4-src/build_r4.py` | konten nyata (dwibahasa) + perakit kedua HTML; `python3 build_r4.py ..` dari `r4-src/` |
| `docs/mockup/r4-src/vendor/gsap.min.js` | GSAP 3.13.0 core (lisensi di header berkas) |
| `docs/mockup/r4-src/fonts/*.woff2` | Space Grotesk var · IBM Plex Mono 500 (sama dengan r3-src) |
| `docs/mockup/r4-src/cdp_shot.mjs` | alat tangkap layar + bukti (sama dengan r3-src) |
| `docs/mockup/shots/r4-*.png` | 19 PNG: `desktop` `mobile` `404` `404-mobile` `error-500` `topo` `chip` `log` `peek` `palette` `dialog` `cert` `certs` `pendidikan` `kontak` `proyek` `cv` `en` `rm` |

Cara mengulang: `cd docs/mockup/r4-src && python3 build_r4.py ..`; tangkapan: `CHROME_BIN=<chrome> node cdp_shot.mjs jobs.json` (dengan `python3 -m http.server 8137` dari akar repo).

---

## 12. Catatan

**Ini r4 — belum live.** Branch `r4` dibuat dari `r3-3d` dan sudah di-push ke `origin` (`origin/r4`); `main` tidak disentuh, tidak ada deploy, tidak ada nginx/tunnel yang diubah. (Push dikerjakan dari mesin yang punya kredensial GitHub — di host repo sendiri tidak ada kredensial `gh`; commit sama, hash sama.) R4 adalah **satu kandidat** (bukan tiga): kalau arah "konsol shift" disetujui, langkah berikutnya adalah keputusan manusia — pindahkan token & komponen ke `assets/` situs live, atau minta satu putaran koreksi rasa (mis. intensitas warna sinyal, kepadatan telemetry, atau menukar `shift.log` dengan panel lain).
