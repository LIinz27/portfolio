# r3+ — semua komponen interaktif dengan banyak animasi (3 kandidat 3D)

| | |
|---|---|
| Versi | v1 — 2026-12-29 (WITA) |
| Penulis | rupa (kartu `t_6626e378`) |
| Status | **LOKAL saja** — branch `r3-3d`, belum merge ke `main`, belum deploy |
| Input | kritik Sir: "Ngapain kalau Interaktifnya di kanan kotak itu doang — saya ingin SEMUA komponen di halaman itu interaktif dengan banyak animasi." |
| Dasar | `docs/desain-r3.md`, `docs/desain-r3-trim.md` (aturan trim), `docs/desain-r3-sanitasi.md` |
| Kandidat | r3-1 **RAK** · r3-2 **TITIK** · r3-3 **CETAK BIRU** — token, layout, scene 3D, sanitasi infra **tidak berubah** |
| Diterapkan ke | `docs/mockup/r3-1.html`, `r3-2.html`, `r3-3.html` + `r3-{1,2,3}-error.html` — dibangun dari `docs/mockup/r3-src/` (`build_r3.py`, `base.css`, `shell.js`, `ui.js` baru) |
| Tangkapan | `docs/mockup/shots/r3-{1,2,3}-{desktop,mobile,active,en,reduced,lost,404,palette,chip,proyek,cert,cv}.png` (36 PNG) |

**Brief, 8 baris.** (1) Perluas 3 kandidat r3 supaya **setiap** komponen punya interaksi + animasi, bukan cuma kanvas 3D. (2) Semua animasi wajib lolos kriteria trim: dihapus → pengunjung kehilangan informasi atau fungsi. (3) Tanpa library baru — CSS transition + JS kecil sendiri (Three.js r169 tetap satu-satunya dependensi, dan tetap dimuat malas). (4) Tiap interaksi ditulis satu baris: komponen → interaksi → pemicu → durasi/easing → info/fungsi → fallback reduced-motion → a11y. (5) Yang gagal uji masuk daftar tolak (bukan dihias setengah jalan). (6) Token, layout, scene 3D, dan sanitasi infra tidak disentuh. (7) Render ulang PNG desktop 1280×800, mobile 390×844, + state interaktif (palette, dialog proyek, chip, sertifikat) dan cek vision. (8) Commit ke `r3-3d`; `main`/live tidak disentuh.

---

## 1. Ringkasan angka

| | r3-1 RAK | r3-2 TITIK | r3-3 CETAK BIRU |
|---|---|---|---|
| Komponen interaktif di Beranda (sebelum) | 7 / 13 | 7 / 13 | 7 / 13 |
| Komponen interaktif di Beranda (sesudah) | **17 / 17** | **17 / 17** | **17 / 17** |
| Interaksi/animasi (sebelum, dari `desain-r3-trim.md` §2) | 13 | 15 | 15 |
| Interaksi/animasi baru (r3+) | +39 | +39 | +39 |
| **Interaksi/animasi (sesudah)** | **52** | **54** | **54** |
| Halaman error: interaksi (sebelum → sesudah) | 2 → **5** | 2 → **5** | 2 → **5** |
| Byte HTML sebelum → sesudah | 163.977 → **249.690** (+85.713) | 165.260 → **250.973** (+85.713) | 153.896 → **239.609** (+85.713) |
| Byte halaman error sebelum → sesudah | 85.103 → **110.920** | 84.101 → **110.033** | 83.430 → **109.094** |
| Library baru | **0** | **0** | **0** |

"Komponen" = blok mandiri di Beranda: (1) topbar, (2) hero-head, (3) kartu angka, (4) tentang/facts, (5) daftar objek 3D, (6) keahlian, (7) pengalaman, (8) proyek, (9) sertifikasi, (10) pendidikan+bahasa, (11) kontak, (12) footer, (13) kanvas 3D. Sesudah ditambah 4 komponen interaktif baru: (14) rail nomor bagian, (15) command palette, (16) dialog detail proyek, (17) dialog pratinjau sertifikat. Sebelum: yang punya interaksi sendiri hanya topbar (nav/bahasa), hero (CTA), daftar objek 3D, proyek (tautan repo), sertifikasi (tautan PDF), kontak (salin email), kanvas 3D → 7/13. Kartu angka, tentang, keahlian, pengalaman, pendidikan/bahasa, footer sama sekali tidak interaktif.

"Interaksi/animasi baru +39" = 42 baris tabel §2 (interaksi bersama) dikurangi 3 baris yang sudah dihitung di trim (ganti view, ganti bahasa, salin email — sekarang di-*upgrade*, bukan baris baru).

---

## 2. Tabel interaksi bersama (r3-1 · r3-2 · r3-3 — sama)

Kolom **RM** = perilaku saat `prefers-reduced-motion: reduce`. Semua animasi mati lewat aturan global `*,*::before,*::after{animation:none!important;transition:none!important}` + blok RM tambahan (reveal dipaksa `opacity:1`, bar/ring langsung penuh, pulse titik disembunyikan). Tidak ada isi yang bergantung pada animasi untuk terlihat (diukur: 0 elemen `.rv` beropacity 0 di mode RM).

| # | Komponen | Interaksi / animasi | Pemicu | Durasi · easing | Info / fungsi yang didapat | RM | a11y |
|---|---|---|---|---|---|---|---|
| 1 | Topbar | Progress baca 2 px di bawah topbar (`scaleX`) | scroll | langsung · rAF | posisi baca halaman 0–100% | tetap (tanpa transition) | `aria-hidden` (dekoratif, posisi sudah ada di rail) |
| 2 | Topbar | Underline sweep tautan nav | hover / focus | 260 ms · ease-out | umpan balik: tautan hidup & bisa diklik | statis | `:focus-visible` outline 2 px |
| 3 | Topbar | Tombol **Cari** menekan (`scale .97`) | pointer down | 120 ms · ease | afordans tombol | tanpa skala | `min-height:44`, `aria-keyshortcuts` |
| 4 | Topbar | Command palette terbuka | klik Cari · Ctrl/Cmd+K · `/` | 200 ms · ease-out (popIn) | fungsi: cari 40 entri (3 halaman, 7 bagian, 6 proyek, 19 keahlian, 5 sertifikat) | buka tanpa animasi | `role=dialog aria-modal`, `combobox` + `listbox`, `aria-activedescendant`, latar `inert`, focus trap, Esc |
| 5 | Command palette | Filter hasil saat mengetik + `<mark>` | input | langsung | mempersempit hasil | sama | daftar `role=option`, `aria-selected` |
| 6 | Command palette | Pindah pilihan ↑ ↓ Home End | keyboard | langsung | navigasi hasil tanpa mouse | sama | `aria-activedescendant` ikut pindah |
| 7 | Command palette | Enter/klik → lompat bagian · buka proyek · buka sertifikat | aksi | 0 / transisi view 220 ms | akses cepat ke isi | instan | fokus dikembalikan ke pemicu |
| 8 | Topbar | Ganti view Beranda/Proyek/CV + **View Transition** | klik nav | 220 ms · cubic-bezier(.22,1,.36,1) | navigasi utama | instan (tanpa VT) | `aria-current` dipindah |
| 9 | Topbar | Ganti bahasa ID/EN + **View Transition** | klik | 220 ms · cubic-bezier(.22,1,.36,1) | isi dwibahasa | instan | `aria-pressed` per tombol, `lang` di `<html>` |
| 10 | Hero | Titik kicker berdenyut (sinyal "aktif") | loop ambient | 2.8 s · ease · infinite | penanda baris kredensial = status terkini, bukan label mati | `display:none` | `aria-hidden` (teks kicker tetap terbaca) |
| 11 | Hero | Nama pecah per kata, reveal bertahap | muat / masuk viewport | 620 ms transform + 460 ms opacity · ease-out · 46 ms/kata | hierarki judul | tampil langsung | kata tetap teks biasa (bukan gambar) |
| 12 | Hero | CTA menekan + terangkat saat hover | pointer | 120 ms / 260 ms · ease-out | umpan balik tombol | tanpa transform | target ≥44 px |
| 13 | Rail bagian | Nomor 01–09 sticky: nomor aktif + label bagian | scroll | 160 ms · ease | posisi baca + nama bagian aktif | transition mati | `aria-current`, `aria-label` per tombol, target 44 px |
| 14 | Rail bagian | Klik nomor → lompat ke bagian + hash `#s-…` | klik | smooth scroll (RM: auto) | navigasi langsung ke bagian | auto | tombol nyata (keyboard), `scroll-margin-top:74px` |
| 15 | Semua seksi | Judul `.h2` pecah per kata, reveal bertahap | masuk viewport (IO) | 620 ms · ease-out · 46 ms/kata | hierarki bagian | tampil langsung | teks utuh |
| 16 | Semua seksi | Garis pemisah `draw-X` (`scaleX 0→1`) | masuk viewport | 800 ms · ease-out (+50 ms) | batas bagian (struktur) | garis penuh | dekoratif |
| 17 | Semua seksi | Reveal berjenjang isi (`.rv`, 100–103 elemen) | masuk viewport | 420 ms · ease-out · 55 ms/item (maks 6) | urutan baca | `opacity:1` paksa | — |
| 18 | Semua seksi | Kilat sorotan bagian tujuan | lompat dari kartu angka / rail / palette | 1.1 s · ease-out | menandai bagian yang dimaksud | tanpa animasi | murni visual (fokus keyboard tak dipindah paksa) |
| 19 | Kartu angka | Count-up 100+ · 20–40 · 3.61 (MTCNA tanpa angka) | masuk viewport | 950 ms · easeOutCubic (JS) | angka nyata (bukan hiasan) | langsung nilai final | teks angka asli |
| 20 | Kartu angka | Hover/focus → baris "→ pengalaman kerja" bergeser + warna teal | hover / focus | 160–260 ms · ease-out | asal angka (ini tautan, bukan hiasan) | tanpa gerak | baris tujuan selalu terlihat (`opacity .85`) |
| 21 | Kartu angka | Klik kartu → lompat ke bagian terkait + kilat | klik | smooth + 1.1 s | bukti angka (pengalaman/sertifikat/pendidikan) | auto | `<a href="#s-…">` — jalan tanpa JS |
| 22 | Keahlian | Chip toggle (`aria-pressed`, 19 kunci) | klik / Enter / Space | 160 ms · ease | memilih keahlian | tanpa transisi | tombol asli, sinkron di 2 blok bahasa |
| 23 | Keahlian | Bar pemakaian per chip (`scaleX --v`) | reveal | 600 ms · ease-out | berapa proyek/kerja memakai keahlian itu (0–3) | langsung penuh | teks jumlah (`3 proyek`) selalu ada |
| 24 | Keahlian | Pilih chip → sorot proyek & pekerjaan terkait, redupkan sisanya, status `aria-live` | klik | 260 ms · ease | menghubungkan keahlian → bukti ("3 proyek dan 0 pekerjaan disorot" / "belum tertaut") | tanpa gerak | `role=status aria-live=polite`, `aria-pressed` |
| 25 | Pengalaman | Garis timeline progresif (`scaleY --p`) | scroll | langsung · rAF | kemajuan membaca riwayat | tetap (tanpa transition) | dekoratif |
| 26 | Pengalaman | Titik aktif per item (`.is-cur`) | scroll | 260 ms · ease | item yang sedang dibaca | statis penuh | — |
| 27 | Pengalaman | Baris hover terangkat (band) + penanda rel | hover | 160 ms · ease | afordans | mati | — |
| 28 | Proyek | Filter chip + jumlah (Semua 6 · Web 4 · Python 2 · Android 1 · Infra 2) | klik | 320 ms · ease-out (masuk ulang) | menyaring 6 proyek | tanpa animasi | `aria-pressed`, `role=status aria-live` |
| 29 | Proyek | Kartu terangkat saat hover | hover | 260 ms · ease-out | afordans kartu | mati | — |
| 30 | Proyek | Judul → dialog detail + deep-link `#proyek-slug` | klik | 220 ms · ease-out (popIn) | baca detail panjang + repo | tanpa animasi | `role=dialog aria-modal`, `aria-labelledby`, focus trap, Esc, latar `inert` |
| 31 | Proyek | Salin tautan proyek + toast | klik | toast 1.9 s · 260 ms | berbagi tautan | tanpa animasi | `role=status aria-live=polite` |
| 32 | Proyek | Panah `↗` pada judul bergeser | hover | 260 ms · ease-out | penanda bisa dibuka | mati | `aria-hidden` |
| 33 | Sertifikasi | Kartu terangkat saat hover | hover | 260 ms · ease-out | afordans kartu | mati | — |
| 34 | Sertifikasi | Tautan PDF → dialog pratinjau PDF (iframe) + tombol Unduh | klik | 220 ms · ease-out | lihat sertifikat sebelum unduh | tanpa animasi | `role=dialog`, iframe ber-`title`, Esc, focus trap |
| 35 | Sertifikasi | Tab berkas (Oracle: 2 PDF) | klik | 160 ms · ease | memilih sertifikat mana yang dipratinjau | tanpa transisi | `aria-pressed` |
| 36 | Pendidikan/bahasa | Bar bahasa (`scaleX --v`): Indonesia 100, Inggris 66 + label angka | reveal | 900 ms · ease-out | skor EF SET 66/100 & penutur asli | langsung penuh | `role=progressbar aria-valuenow` |
| 37 | Pendidikan | Ring IPK (stroke-dashoffset) + count-up 3.61 | reveal | 1.1 s · ease-out | IPK 3.61/4.00 | langsung penuh | angka teks nyata (bukan hanya cincin) |
| 38 | Pendidikan | Baris hover band | hover | 160 ms · ease | afordans | mati | — |
| 39 | Kontak | Salin email → label "Tersalin ✓" 1.6 s + toast | klik | 160 ms / toast 1.9 s | konfirmasi email tersalin | tanpa animasi | `role=status aria-live=polite` |
| 40 | Kontak | Panah tautan sosial bergeser | hover | 260 ms · ease-out | arah tautan keluar | mati | `aria-hidden` |
| 41 | Kanvas 3D | Tombol **Putar otomatis** (`aria-pressed`, ikon berputar 2.2 s) | klik | yaw 0,42 rad/s · ikon 2.2 s linear | memutar objek untuk inspeksi tanpa drag (ukuran/kedalaman/tepi belakang) | 3D mati → tombol tersembunyi, ganti SVG statis | tombol nyata, `aria-pressed`, ≥44 px |
| 42 | Footer | Reveal saat masuk viewport | scroll | 420 ms · ease-out | urutan baca penutup | tampil | — |

Catatan kejujuran soal baris yang "dipertimbangkan, tapi tetap masuk": #1 progress baca, #25 timeline progresif, #10 titik berdenyut. Ketiganya membawa satu informasi yang tidak ada di tempat lain (posisi baca; kemajuan riwayat; penanda baris status terkini). Kalau Sir menilai itu hiasan juga, tiga baris itu bisa dicabut tanpa merusak baris lain — semua independen (satu aturan CSS/JS per baris).

---

## 3. Animasi khas tiap kandidat

Trim ronde sebelumnya memangkas idle motion (LED berkedip, napas kamera/emissive/lapisan, skala hover) — **tidak ada yang dikembalikan**. Yang ditambah hanya satu kontrol baru yang sama untuk ketiganya + label sorot yang sudah ada.

| Kandidat | Yang khas | Perubahan r3+ |
|---|---|---|
| r3-1 RAK | Drag orbit, kursor grab/pointer, hover raycast → kartu info unit, klik pilih unit, daftar indeks 6 unit, fokus kamera 550 ms, scroll menurunkan kamera, veil + garis tepi unit | + **Putar otomatis** (`orbit.yaw += dt·0,42` saat aktif, untuk 3 kandidat); daftar indeks ikut menyorot saat chip keahlian aktif |
| r3-2 TITIK | Paket berjalan di 8 kabel, kamera vantage ikut scroll, 7 label node proyeksi, sorot node emissive ×1,6, fokus kamera terbang 700 ms | + **Putar otomatis**; label node `.is-on` sudah menyorot saat node dipilih (dipertahankan apa adanya) |
| r3-3 CETAK BIRU | Rakit tumpukan ikut scroll, kamera ikut scroll, klik isolasi lapisan (naik 0,26 m + redup 0,26), hover angkat 0,1 m, paket turun di kolom nginx | + **Putar otomatis**; label lapisan `.is-on` sudah menyorot saat lapisan dipilih |

Tidak ada tambahan partikel, dust, bob idle, atau glow berdenyut di ketiga scene.

---

## 4. Halaman error — traceroute

Sebelum: pemilih kode 403/404/410/500/502/503 + ganti bahasa (2 interaksi). Sesudah: +3.

| # | Komponen | Interaksi | Pemicu | Durasi · easing | Info / fungsi | RM | a11y |
|---|---|---|---|---|---|---|---|
| E1 | Ilustrasi error | Garis rute berjalan hop demi hop + titik paket; berhenti di hop sesuai kode | muat / ganti kode | 360 ms/hop + 300 ms · linear | menunjukkan **di mana** permintaan berhenti (hop 4 = Proxmox VE / VM 2 / L1 · 3 VM) | garis langsung penuh, titik disembunyikan | status teks `hop 4/6 · Proxmox VE` di `role=status aria-live` |
| E2 | Strip hop | Hover/focus chip hop → cincin hop menyala + label "hop n/total · nama" | hover / focus | 160 ms · ease | nama & nomor hop | tanpa transisi | tombol nyata, `focusin/focusout` |
| E3 | Strip hop | Tombol **Putar ulang** mengulang animasi rute | klik | sama dengan E1 | menonton ulang rute | tetap (tanpa gerak) | tombol nyata |

Perilaku per kode: 403 berhenti di hop 2 (gerbang), 404 hop 4, 410 hop 5, 500 jalan penuh lalu **berbalik** ke asal ("paket berbalik"), 502 berhenti di hop sebelum terakhir ("hulu diam"), 503 sampai ujung lalu menunggu (titik berdenyut). Hop: r3-1 6 hop (Anda → Router → Switch → Proxmox VE → NVR → PDU), r3-2 6 hop (Anda → Edge Cloudflare → VM 1 nginx → VM 2 layanan internal → Host Proxmox VE → Lapangan Prima Karya), r3-3 5 hop (Anda → L3 edge → L2 layanan → L1 3 VM → L0 host).

---

## 5. Global

| Uji | Hasil (diukur, Chromium 145 headless, SwiftShader) |
|---|---|
| `prefers-reduced-motion: reduce` → semua animasi mati, isi tetap terlihat | r3-1/2/3: `body[data-gl=off]`, elemen `.rv` beropacity 0 = **0**, `stat b` tetap `100+`, IPK tetap `3.61`, bar bahasa penuh, trace tanpa gerak |
| Fokus keyboard terlihat | `:focus-visible{outline:2px solid var(--teal);outline-offset:3px}` (token lama, tetap); semua kontrol baru = `<button>/<a>` asli |
| Focus trap modal | latar (`header.top`, `#main`, `footer`) diberi `inert`; Tab berputar di dalam dialog; Esc menutup; fokus balik ke pemicu (diuji: buka `Ctrl+K` → `inert:true` → Esc → `inert:false`) |
| Target ≥44 px | Cari 44 px, chip keahlian 48 px, filter chip 44 px, rail 44 px, hop chip 44 px, pilihan palette 44 px, tombol dialog 44 px (diukur via `offsetHeight`) |
| Kontras teks ≥4,5:1 | lihat tabel di bawah — semua pasangan teks lolos; `rule-2` (garis, bukan teks) 3,1–5,3:1 |
| Overflow horizontal | `scrollWidth − clientWidth` = **0** di 1280 dan 390 untuk ketiga kandidat |
| Konsol | 0 error; warning hanya `sigmaRadians` bawaan `RoomEnvironment` (2×, sudah ada sebelumnya) |
| Ganti view/bahasa | View Transitions dipakai bila `document.startViewTransition` ada **dan** bukan RM; kalau tidak → instan |

Rasio kontras (WCAG 2.x, dihitung dari token `base.css`):

| Pasangan | r3-1 RAK | r3-2 TITIK | r3-3 CETAK BIRU |
|---|---|---|---|
| fg / bg | 16,91 | 16,61 | 11,77 |
| fg-2 / bg | 10,65 | 12,31 | 7,94 |
| muted / bg | 6,64 | 8,22 | 5,18 |
| teal-ink / bg | 11,22 | 11,71 | 9,73 |
| on-accent / teal (chip & tombol aktif) | 5,43 | 7,45 | 5,36 |
| fg / surface (dialog) | 17,81 | 15,36 | 12,75 |
| muted / surface | 6,99 | 7,60 | 5,61 |
| teal-ink / panel (chip aktif) | 10,62 | 10,40 | 9,91 |

---

## 6. Daftar ditolak (gimmick)

| Usulan | Kandidat | Keputusan | Alasan (1 baris) |
|---|---|---|---|
| Logo magnetik / rotasi kecil | semua | **TOLAK** | Tidak ada informasi yang didapat dari logo yang mengekor kursor; afordan klik sudah dari `≥44 px` + hover nav |
| CTA magnetik | semua | **TOLAK** | Sama — tarikan posisi tombol tanpa makna; dipertahankan `:active` press state (umpan balik nyata) |
| Hover per huruf di nama | semua | **TOLAK** | Mengganggu pembacaan nama; reveal per kata sudah menunjukkan hierarki |
| Kartu proyek tilt 3D | semua | **TOLAK** | Memiringkan teks 6 baris menurunkan keterbacaan; lift + sorot rel sudah cukup |
| Kartu sertifikat flip | semua | **TOLAK** | Sisi belakang menutupi teks & tautan PDF yang justru informasinya; diganti dialog pratinjau PDF (fungsi nyata) |
| Tahun/tanggal flip di pengalaman | semua | **TOLAK** | Tidak menambah info; tanggal sudah terbaca statis |
| Mini marquee di footer | semua | **TOLAK** | Gerak terus-menerus tanpa info; footer cukup reveal |
| Hover preview gambar proyek | semua | **TOLAK** | Tidak ada gambar di mockup (aset tangkapan layar tidak tersedia); memaksa gambar palsu = mengarang |
| Form kontak palsu | semua | **TOLAK** | Tidak ada backend — form yang tidak mengirim apa-apa = fungsi palsu |
| Idle bob / particle dust / LED berkedip | semua | **TOLAK** | Sudah dipangkas di `desain-r3-trim.md`; tidak dikembalikan |
| Skeleton / loading bar palsu | semua | **TOLAK** | Data lokal, tak ada pemuatan; bar progres baca (#1) beda: ia mengukur gulir nyata |
| Cursor kustom | semua | **TOLAK** | Sudah dicabut di ronde r2 (riwayat repo); tidak diulang |

---

## 7. Bug yang ditemukan & diperbaiki saat mengerjakan

1. **View page kosong sesaat setelah ganti view.** `IntersectionObserver` tidak menembak untuk elemen `.rv` yang tadinya `display:none` (halaman Proyek/CV) — di headless baru kebaca ~1,5–2,3 s setelah view berganti, jadi sekejap halaman tampak blank. Diperbaiki di `ui.js`: fungsi `revealInView()` dipanggil dari `tick()` (scroll) dan 4× setelah `r3:view` (0/60/240/520 ms) — reveal deterministik, tidak bergantung timing IO.
2. **Filter proyek tidak sinkron antar blok bahasa.** Dua blok ID/EN punya `.filters` sendiri; klik di ID menyaring 6 → 2 tapi blok EN tetap 6. Diperbaiki: `applyFilter(key)` menyapu semua `.filters` yang punya tombol kunci sama; status `aria-live` ikut diperbarui.
3. **Status chip keahlian di bawah fold.** Baris status diletakkan setelah 4 grup keahlian sehingga tak terlihat saat chip diklik di atas. Dipindah ke atas `.skills` (langsung di bawah judul bagian).
4. **Label rail kosong untuk bagian 01.** Bagian "Ringkas" tidak punya `.h2` (isinya 4 kartu angka), jadi label rail mengambil teks kosong. Diperbaiki: label bagian disimpan di tombol rail (`.rail-txt`, dua bahasa) dan diumumkan lewat `aria-label`.
5. **`data-copy` tautan proyek `undefined`.** Dialog proyek memakai field `share` yang tidak ada di data. Diperbaiki: tautan disusun saat runtime (`location.href.split('#')[0] + '#proyek-' + slug`).
6. **Angka di kartu jadi 0.00 di mode RM** sebelum reveal. `markReveals()` tidak lagi me-nol-kan angka saat `prefers-reduced-motion` aktif.
7. **Tombol Cari 41 px di ponsel** (di bawah target 44). Ditambah `min-width:44px`.
8. **Cincin hop menutupi nomor hop di halaman error.** Titik paket (r=7, isi penuh) menimpa angka hop yang berhenti. Diganti cincin (`fill:none`, r=14) sehingga nomor hop tetap terbaca saat dilewati.

Tidak ada perubahan token, layout kolom, ukuran tipografi, scene 3D (kecuali hook `setAuto`), atau konten CV.

---

## 8. Bukti (diukur 2026-12-29, Chromium 145 headless, SwiftShader, `docs/mockup/r3-src/cdp_shot.mjs`)

| Uji | r3-1 | r3-2 | r3-3 |
|---|---|---|---|
| `body[data-gl]` desktop 1280×800 | `on` | `on` | `on` |
| Draw call / segitiga (sama dengan `f708bfc`) | 243 / 17.072 | 53 / 16.032 | 86 / 6.170 |
| `scrollWidth − clientWidth` 1280 / 390 | 0 / 0 | 0 / 0 | 0 / 0 |
| Ponsel 390×844 | `off` + SVG, rail `display:none` | `off` | `off` |
| Elemen reveal (`.rv`) / yang aktif saat awal | 102 / 2 | 103 / 2 | 100 / 2 |
| Target sentuh terukur (Cari / chip / filter chip) | 44 / 48 / 44 px | 44 / 48 / 44 px | 44 / 48 / 44 px |
| Palette: buka `Ctrl+K`, ketik `proyek` | 8 hasil | 8 hasil | 8 hasil |
| Palette: ↑↓ lalu Enter | pilihan pindah (`aria-activedescendant` `pal-opt-2`), Enter menutup + navigasi, fokus balik ke pemicu | idem | idem |
| Chip `JavaScript` diklik | 4 chip `aria-pressed=true` (2 blok bahasa), 6 kartu proyek `.is-rel`, status "3 proyek dan 0 pekerjaan disorot" | idem | idem |
| Filter Python / Infrastruktur | 2 proyek · "2 proyek ditampilkan · filter Python" | "2 proyek ditampilkan · filter Infrastruktur" | idem |
| `#proyek-portfolio` di URL | dialog "Situs Portofolio (dasril.my.id)", view `proyek`, `data-copy` = `<url>#proyek-portfolio` | idem | idem |
| Tautan sertifikat | dialog "MTCNA", iframe `../../assets/sertifikat/mtcna.pdf` (PDF ikut ter-render di pratinjau) | idem | idem |
| `webglcontextlost` sintetis | `gl=lost`, flag "Muat ulang" | idem | idem |
| Halaman error 404 | hop 4/6 · Proxmox VE, 6 hop | hop 4/6 · VM 2 · layanan internal, 6 hop | hop 4/5 · L1 3 VM, 5 hop |
| Halaman error 503 | hop 6/6 · PDU, titik `is-wait` | idem (6 hop) | 5 hop |
| RM: elemen `.rv` tersembunyi | 0 | 0 | 0 |
| Putar otomatis | `aria-pressed=true`, `window.__r3Auto` fungsi; dua tangkapan 1,2 s terpisah berbeda (md5 beda: `16e4a1c8…` vs `14f4f869…`) | idem (kode sama) | idem |
| Log konsol | 0 error | 0 error | 0 error |

**Cek vision (12 PNG utama + 3 CV):** desktop ketiga kandidat — header (Cari + kbd + ID/EN), rail 01–09 + label bagian, kartu angka dengan baris "→ …", tombol "Putar otomatis" di kanan atas kanvas tidak bertabrakan dengan hint pill; palette — 8 hasil terlihat, baris terpilih punya latar + garis kiri teal; dialog proyek — judul/role/paragraf/tag, tombol repo (primer) + Salin tautan (ghost), tombol tutup 44 px; chip — chip JavaScript aktif (latar panel + garis kiri teal) dan status terbaca; dialog sertifikat — viewer PDF menampilkan halaman MTCNA, tombol Unduh; halaman error — rute bernomor 1–6 di atas gambar, strip hop di bawah, hop 4 tersorot, hop 5–6 redup; CV — konten tampil penuh setelah perbaikan #1.

---

## 9. Byte & library

| Berkas | Sebelum (`f708bfc`) | Sesudah | Selisih |
|---|---|---|---|
| `docs/mockup/r3-1.html` | 163.977 B | 249.690 B | +85.713 B (+52,3%) |
| `docs/mockup/r3-2.html` | 165.260 B | 250.973 B | +85.713 B |
| `docs/mockup/r3-3.html` | 153.896 B | 239.609 B | +85.713 B |
| `docs/mockup/r3-1-error.html` | 85.103 B | 110.920 B | +25.817 B |
| `docs/mockup/r3-2-error.html` | 84.101 B | 110.033 B | +25.932 B |
| `docs/mockup/r3-3-error.html` | 83.430 B | 109.094 B | +25.664 B |
| `r3-src/base.css` | 21.640 B | 41.293 B | +19.653 B |
| `r3-src/ui.js` (baru) | — | 28.048 B | +28.048 B |
| `r3-src/shell.js` | 5.755 B | 7.583 B | +1.828 B |
| `r3-src/build_r3.py` | 49.991 B | 65.301 B | +15.310 B |
| `r3-src/scene{1,2,3}.js` | 64.434 B (total) | 65.434 B | +~1.000 B (hook `setAuto`) |
| JSON data tertanam (`r3-projects` + `r3-skillmap`) | — | 6.363 B (di dalam HTML) | +6.363 B |

Kenaikan +85,7 KB per halaman = CSS (+19,7 KB) + `ui.js` (+28,0 KB) + markup/JSON (+36,6 KB: 19 chip × 2 bahasa + 4 baris teks chip, 4 blok filter, 4 dialog-template terisi, ring IPK, 2 bar bahasa, rail 9 tombol, JSON proyek 2 bahasa). Halaman error +25,8 KB hampir seluruhnya CSS bersama.

Library: **tidak ada tambahan.** Animasi = CSS transition/animation + `requestAnimationFrame`/`getPointAtLength` di `ui.js`; View Transitions = API bawaan browser (ada di Chromium 111+), fallback instan. Three.js tetap r169 dari CDN, tetap dimuat malas hanya saat `boot3d()` (fallback ponsel/RM tidak pernah memanggil `loadThree()`).

---

## 10. Berkas yang disentuh

| Berkas | Perubahan |
|---|---|
| `docs/desain-r3-plus.md` | dokumen ini (baru) |
| `docs/mockup/r3-src/ui.js` | **baru** — reveal, split kata, count-up, rail, progress baca, timeline, chip keahlian, filter, palette, dialog proyek, dialog sertifikat, tombol putar otomatis, salin label, reaksi view/bahasa |
| `docs/mockup/r3-src/shell.js` | View Transitions (view + bahasa), hash `#proyek-<slug>` & `#s-…`, `window.__r3Shell`, event `r3:view`/`r3:lang`/`r3:hash` |
| `docs/mockup/r3-src/base.css` | +19,7 KB komponen & state interaksi baru, blok RM tambahan, `scroll-margin-top`, style traceroute |
| `docs/mockup/r3-src/build_r3.py` | markup baru (stats, chip, filter, ring IPK, bar bahasa, rail, tombol Cari, tombol Putar otomatis, trace box), blob `ui.js` masuk bundle, JSON data, JS traceroute |
| `docs/mockup/r3-src/scene1.js` `scene2.js` `scene3.js` | hook `let auto` + `orbit.yaw += dt·0,42` + `live.setAuto` + `window.__r3Auto` (tidak ada perubahan material/cahaya/animasi idle) |
| `docs/mockup/r3-1.html` `r3-2.html` `r3-3.html` | dibangun ulang (249.690 / 250.973 / 239.609 B) |
| `docs/mockup/r3-1-error.html` … `r3-3-error.html` | dibangun ulang dengan strip rute + animasi traceroute |
| `docs/mockup/shots/r3-*` | 36 PNG ditimpa/ditambah: `desktop`, `mobile`, `active`, `en`, `reduced`, `lost`, `404`, `palette`, `chip`, `proyek`, `cert`, `cv` (12 per kandidat; `en/lost/reduced/proyek/cert/chip/palette/cv` = state interaktif) |

Tidak menyentuh konten CV, token warna, tipografi, layout kolom, atau sanitasi infra (tidak ada nama host, layanan internal, atau alamat IP di berkas baru maupun di dokumen ini). Situs live/`main` tidak disentuh; belum di-merge, belum deploy.
