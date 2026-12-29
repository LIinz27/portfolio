# Desain Ronde 3 — Tiga Kandidat 3D-first (Three.js jadi bintang)

| | |
|---|---|
| Versi | v1 — 2026-12-29 (WITA) |
| Penulis | rupa (kartu `t_4a18c934`) |
| Status | **LOKAL saja** — branch `r3-3d`, belum di-merge ke `main`, belum deploy ke server produksi. `dasril.my.id` tetap r2-3+ sampai Sir memilih. **Sudah disaring** (hiasan dicabut): keputusan & tabel per interaksi ada di `docs/desain-r3-trim.md`. |
| Input | `docs/riset-r3.md` (nara, `t_ee635f59`), `docs/riset-r2.md` §3.2, `docs/spec.md` v1.5, skill `threejs-scene` |
| File | `docs/mockup/r3-1.html` … `r3-3.html` + `r3-<n>-error.html`; sumber `docs/mockup/r3-src/`; tangkapan `docs/mockup/shots/r3-*.png`; catatan sanitasi `docs/desain-r3-sanitasi.md` |
| Bukti | semua angka [T] diukur 2026-12-29 di mesin kerja (Chromium 145 headless, SwiftShader, `--use-angle=swiftshader --enable-unsafe-swiftshader`) |

**Brief, 8 baris.** (1) Arah ronde 3: Three.js jadi bintang — objek 3D bermakna, bukan latar shader. (2) Tiga kandidat baru, masing-masing satu file HTML mandiri + halaman error senada. (3) Niche tetap "Network & Infrastructure yang bisa koding": rak, topologi ruang, tumpukan homelab. (4) Interaksi wajib: orbit/drag, raycast hover/klik, scroll menggerakkan kamera/objek. (5) Konten nyata: nama, ringkasan, Prima Karya, 6 proyek + tautan repo, 6 sertifikat PDF, pendidikan, bahasa; ID/EN view-switch. (6) Wajib fallback: `prefers-reduced-motion` + layar kecil (tanpa WebGL) dan perilaku `webglcontextlost`. (7) Semua di lokal (branch `r3-3d`), tidak merge/deploy. (8) Laporan: path, ukuran, library, satu baris pembeda tiap kandidat, status lokal.

---

## 0. Apa yang dipakai dan ditolak dari `docs/riset-r3.md`

| Temuan / saran riset-r3 | Keputusan di r3 | Alasan |
|---|---|---|
| §0.5–0.6: "3D jadi bintang" kalau objek = subjek; **lubang pasar**: 0 dari 17 situs memakai metafora infrastruktur literal; yang murah = prosedural tanpa GLB | **Dipakai.** Semua objek prosedural (`RoundedBoxGeometry`, `TubeGeometry`, `EdgesGeometry`, `InstancedMesh`, `canvasTex`), **0 byte model/GLB/KTX2** | 3 kandidat = 3 metafora literal niche: rak 12U, topologi ruang, tumpukan homelab |
| §2.2 resep 1 (satu objek = subjek, orbit+dolly) & resep 4 (3D = mekanik: drag/klik) | **Dipakai** di ketiganya: satu stage, satu objek/topologi, drag orbit + klik objek | Satu scene per halaman, bisa dijelaskan dalam 1 kalimat |
| §5 A **RAK PINTU KACA**, C **CHASSIS DIBONGKAR**, D **JARING KAWAT**, E **DENAH ISOMETRIK** | **Dipakai sebagai induk arah**: r3-1 = A (tanpa pintu kaca), r3-2 = D (versi solid + emissive), r3-3 = C/E (explode/assemble aksonometrik) | Tiga arah riset teratas + cadangan; memberi tiga rasa yang jelas berbeda (terang studio / gelap NOC / terang kertas gambar) |
| §5 B **JALUR KABEL** (kamera orang-pertama menyusuri kabel, gulir = traceroute) | **Ditolak untuk putaran ini** | Itu "dunia yang di-scroll" (pola b) yang riset sendiri catat 8–27 MB; scroll-jacking berat untuk halaman CV. Motif traceroute tetap hidup di halaman error (6 kode) |
| §4: starter mem-pin **three@0.169.0** CDN; repo aturan "tanpa CDN saat runtime" → **vendor r188 + esbuild** | **Mockup pakai CDN r169** (kartu mengizinkan); **produksi wajib vendor r188** sebelum merge | Mockup harus bisa dibuka tanpa build; r169 = versi yang sudah diuji skill `threejs-scene`. Lihat §9 (utang produksi) |
| §6.2: poster PNG/WebP via `?record=1` + tombol "lihat versi 3D", bukan auto-muat di ponsel | **Sebagian dipakai**: tombol opt-in **"Coba 3D"** dipakai; poster diganti **SVG statis inline** (3–5 KB) | SVG ikut token warna/tema, tajam di semua DPR, bisa menyorot bagian objek per kode error, tanpa berkas raster. `?record=1` tidak dibuat — screenshot diambil langsung dari Chromium |
| §6.1: loop rAF = ongkos yang tak terlihat; wajib tier/DPR≤2/tidak render saat diam | **Dipakai sebagian**: DPR ≤1.75 (1 di software renderer), rAF berhenti saat stage di luar viewport (`IntersectionObserver`), 1 scene/kanvas, tanpa post-processing (tanpa GTAO/bloom pass). **Belum**: tier kualitas otomatis 3 langkah | Post-processing dilepas supaya tetap < 300 draw call & < 2 juta segitiga; tier manual belum perlu karena skala scene kecil |
| §6.3: jangan ulangi K1 (gelap-topologi, Three 138 KB dibuang, ADR-14) | **Dijawab**: r3-2 memang gelap-topologi (risiko K1) — karena itu r3-1 & r3-3 terang dan **three tidak diunduh di ponsel/reduced-motion** (dimuat dinamis hanya saat 3D benar-benar dinyalakan) | Beda dari K1: three hanya ~138 KB br (bukan 138,3 KB gzip + Lenis 24,6 KB), tanpa scroll-jacking, fallback tanpa WebGL, label di DOM |
| §7.3: "apakah scroll benar-benar menggerakkan kamera" belum diuji | **Diuji**: lihat §7 (selisih piksel stage 32,9 % / 17,0 % / 59,9 %; `gap` r3-3 0,70 → 0,057) | Bukti angka, bukan klaim |

---

## 1. Sistem desain bersama (satu sumber, tiga token)

- **Berkas**: `docs/mockup/r3-src/base.css` (21.640 B) memuat token + seluruh komponen; tiap kandidat hanya mengganti kelas `body.c1/c2/c3`. Font **Space Grotesk** (variabel, OFL) + **IBM Plex Mono 500** (OFL) di-inline base64 dari `assets/fonts/` repo (22.288 B + 14.904 B woff2 → ~50 KB base64 per halaman).
- **Komponen inti (6)**: (1) top bar + nav pill + language switch; (2) tombol primer/sekunder/tautan (`min-height 44–46px`); (3) kartu/panel (`--surface`, `--rule`, radius 16–24px); (4) daftar indeks objek `.idx-item` (tombol 48px, `aria-pressed`, garis teal kiri saat aktif); (5) stage 3D + kartu info `#info` + pill petunjuk + flag fallback; (6) kartu proyek/sertifikat/CV.
- **Status yang dirancang**: hover, focus-visible (outline teal 2px, offset 3px), active/selected (`aria-pressed`/`is-on`), disabled (tidak dipakai — tidak ada aksi yang bisa dimatikan), loading 3D (`body[data-gl="boot"]`), gagal (`off`/`lost`).
- **View switch**: `html[data-view=home|proyek|cv]` + hash `#home/#proyek/#cv`; tanpa JS ketiga view tampil bertumpuk (tidak ada konten tersembunyi permanen). Bahasa: `html[data-lang=id|en]` + `[data-l]`. DOM halaman Proyek/CV diduplikasi per bahasa (tanpa ID ganda); Home satu DOM dengan blok `[data-l]` supaya `#gl`, `#info`, `.idx-item` tetap tunggal.
- **Breakpoint**: `≤899px` satu kolom (stage di antara hero-head dan hero-rest); `≤760px` 3D tidak dinyalakan (SVG statis); `≤420px` statistik dipadatkan.
- **Kontras terukur** (WCAG 2.1, teks): lihat tabel token per kandidat — semua pasangan teks ≥ 5,1:1.

---

## 2. Kandidat r3-1 — RAK

**Arah.** Rak server 19" 12U prosedural berdiri di "studio" gading hangat (cahaya jendela pagi, lantai kertas, bayangan lembut). Enam unit di rak = enam bagian CV yang nyata: PDU (daya), NVR (100+ titik CCTV), Proxmox VE (host 3 VM), switch 24 port, patch panel, router MikroTik (MTCNA). **Alasan**: paling literal ke niche, paling mudah dibaca perekrut ("orang ini memegang rak & jaringan"), satu objek satu cerita (riset §2.2), nol byte model.

**Token warna (`body.c1`)** — peran: bg/surface/panel, fg/fg-2/muted, teal/teal-ink/on-accent, amber, stroke, stage-a/b, shadow.

| Token | Nilai | Kontras thd bg | Catatan |
|---|---|---|---|
| `--bg` / `--surface` / `--panel` | `#F6F4EE` / `#FBFAF6` / `#F1EEE2` | — | gading hangat, panel sediki lebih gelap |
| `--fg` | `#14130E` | **16,91 : 1** | teks utama |
| `--fg-2` | `#3B382F` | **10,65 : 1** | teks sekunder |
| `--muted` | `#5B564A` | **6,64 : 1** (6,99 di surface) | label mono |
| `--teal` / `--teal-ink` | `#1F6F6B` / `#0E3B38` | teal-ink **11,22 : 1** | aksen, tautan |
| `--on-accent` di `--teal` | `#F7F5EF` | **5,43 : 1** | tombol primer |
| `--amber` | `#D79A3C` | — | LED, titik kicker, sorotan error |
| `--stroke` / `--rule` | `#6A6557` / rgba(20,19,14,.15) | — | garis |
| `--stage-a` / `--stage-b` | `#FCF8EC` / `#EBE4D2` | — | gradien stage |

**Objek 3D.**
- Geometri: 12U, `U = 0,04445 m`, lebar dalam 0,482 m, dalam 0,40 m, alas 0,07 m; unit memakai `RoundedBoxGeometry`; port/LED/slot = `BoxGeometry`/`CircleGeometry` kecil; kabel = `TubeGeometry` di atas `CatmullRomCurve3` (patch→switch teal, switch→router amber); laci drive & takik ventilasi. Slot: PDU U0, NVR U1–2, Proxmox U3–4, Switch U6, Patch U7, Router U9; 4 slot kosong (termasuk 2 ghost untuk highlight error). Semua mesh di-merge per material sebisanya; hit-hanya unit (bukan kabel).
- Material: `MeshStandardMaterial` (body logam bubuk roughness tinggi, panel, metal); LED `emissive` teal/amber; environmen `RoomEnvironment` lewat `PMREMGenerator` (intensity 0,5); tanpa tekstur kecuali 0 (prosedural penuh). Tone mapping ACES Filmic, exposure 1,06, shadow PCFSoft 2048 (1024 di software renderer).
- Kamera: `PerspectiveCamera` 32° (naik sampai ~41° di layar sempit); orbit di sekitar target `(0, ty, 0.06)`; **scroll**: `ty 0,555→0,240 m`, radius `1,92→1,48 m`, azimut `-0,32→+0,42 rad`, polar `1,30→1,38 rad` (smoothstep dari `scrollY` atas `.home-grid`, span = tinggi grid − viewport).
- Kontrol: kelas `Orbit` sendiri (pointer drag, yaw bebas, pitch clamp `-0,32…+0,50 rad`, sensitivitas 0,0055/0,0045 rad/px, inersia damping 0,9, **tanpa wheel** → scroll halaman tidak direbut). Raycast 1× per `pointermove` (`Raycaster` + array mesh unit): hover → sorot unit + kartu info; klik (gerak <8 px, <500 ms) → pilih + fokus kamera (radius 1,02 m); klik kosong/klik ulang → lepas. Keyboard: 6 tombol daftar "Perangkat di rak" (`aria-pressed`) memicu hover/pilih yang sama; urutan DOM = urutan baca.

**Animasi.**

| Animasi | Durasi / easing | Pemicu |
|---|---|---|
| Fokus unit (kamera mendekat) | 550 ms `easeInOutCubic` (`Tween`) | klik unit / daftar |
| Lepas fokus | 500 ms `easeInOutCubic` | klik ulang / Escape daftar |
| Sorot unit (opacity veil 0→0,2, edge 0→0,9) | lerp `dt×10` (≈95 % dalam 0,30 s) | hover / pilih |
| LED berkedip | `0,62–1,0 × base`, sinus 1,0–2,6 dtk, fase tetap | konstan saat 3D hidup |
| Kamera idle breath | ±0,012 rad, 0,22 rad/s | konstan (halus, bukan auto-rotate) |
| Kamera ikut scroll | kontinu, smoothstep `scrollP` | scroll halaman |
| Transisi UI (hover/tombol/bahasa) | 160 ms `cubic-bezier(.25,.8,.25,1)` | hover/fokus |

**Library & lisensi.** three.js **0.169.0** (MIT, jsDelivr via importmap, di-import dinamis `loadThree()`), addon `RoomEnvironment` (MIT), `RoundedBoxGeometry` (MIT); Space Grotesk & IBM Plex Mono (SIL OFL 1.1, dari `assets/fonts/` repo). Tidak ada pustaka lain (tanpa GSAP/Lenis di mockup r3).

**Ongkos byte / GPU.** HTML 163.977 B mentah / **65.639 B gzip**; three 687.458 B mentah / **138.123 B br** (170.205 gzip); addon ±2 KB br. Transfer desktop terukur (tanpa kompresi HTML di server lokal): **302 KB** (HTML 164 + three 135 + addon 2 + favicon 1); dengan gzip/br di nginx: **≈206 KB** (≤ target G-09 250 KB). Ponsel ≤760 px & reduced-motion: **hanya dokumen** (66 KB gzip) — three tidak diunduh (terukur `performance` → 0 resource). GPU: **243 draw call, 17.072 segitiga**, 1 directional berbayang + 1 fill + 1 point rim + hemi; shadow 2048 (1024 software); PMREM 1× saat init; rAF berhenti saat stage tak terlihat. (Anggaran skill: <300 call, <2 juta tri — lulus; 243 call adalah yang tertinggi dari tiga kandidat karena bayangan & banyak bagian rak.)

**a11y.** Kanvas `aria-hidden=true`; seluruh isi ada di DOM (kartu info default + 6 tombol daftar perangkat + 6 kartu proyek + 5 kartu sertifikat/6 PDF); fallback SVG `role="img"` berlabel dwibahasa; `focus-visible` 2 px teal; target tombol/aksi ≥44 px; audit: 35 elemen interaktif terlihat di Home desktop, **3** di bawah 44 px — semuanya tautan teks inline (`mail` 37 px desktop / 27 px ponsel, 2 tautan footer 17 px) — dicatat, bukan tombol aksi; tidak ada scroll horizontal di 390 px (`scrollWidth 390 = innerWidth 390`).

**Fallback.** State mesin `body[data-gl]`: `boot` (awal / tanpa JS) → `on` | `off` | `lost`. `off` bila `prefers-reduced-motion: reduce`, lebar ≤760 px, atau WebGL gagal: stage menampilkan **SVG rak** (`art1.svg`, 4.703 B) + flag amber ("Mode diam…" / "Layar kecil…" / "WebGL tidak tersedia…") + tombol **"Coba 3D"** (opt-in, memuat three saat diklik). `webglcontextlost`: `preventDefault()`, `disposeScene()`, kanvas ↔ SVG, flag "Konteks WebGL hilang — objek diganti gambar statis." + tombol **"Muat ulang"**, toast; `webglcontextrestored` mencoba boot lagi. Tanpa JS: `body[data-gl=boot]` → SVG + seluruh teks/tautan tetap terbaca.

**Ditolak.** Pintu kaca `transmission` (biaya render & pass tambahan; rak terbuka lebih jujur); poster PNG `?record=1`; teks 3D/MSDF (label di DOM); rotasi otomatis tanpa masukan; Lenis/scroll-jacking; globe/topologi gaya K1; CDN tanpa versi pin.

---

## 3. Kandidat r3-2 — TITIK

**Arah.** NOC malam: topologi ruang gelap — pengunjung (HP) → edge Cloudflare → tunnel → tiga VM di atas host Proxmox → lapangan Prima Karya (CCTV/PC), dengan **32 paket** berjalan di 8 kabel. **Alasan**: topologi adalah bahasa visual yang sudah dimiliki situs ini (halaman error r2 memakai traceroute 5 hop); tiap node = fakta CV/homelab nyata pada tingkat generik (VM situs dengan nginx, layanan internal, host Proxmox, lapangan 100+ CCTV) — tanpa nama/nomor VM, layanan, atau perangkat keras internal (lihat `docs/desain-r3-sanitasi.md`). Ditempatkan sebagai arah gelap karena riset-r3 menandai risiko K1 — dibanding K1, three hanya diunduh saat 3D hidup dan tidak ada tarikan scroll virtual.

**Token warna (`body.c2`)**.

| Token | Nilai | Kontras thd bg | Catatan |
|---|---|---|---|
| `--bg` / `--surface` / `--panel` | `#0B1413` / `#111D1B` / `#13211F` | — | hijau-arang malam |
| `--fg` | `#EDF3EF` | **16,61 : 1** | |
| `--fg-2` | `#C6D5D0` | **12,31 : 1** | |
| `--muted` | `#9DB0AB` | **8,22 : 1** | |
| `--teal` / `--teal-ink` | `#37B3A6` / `#8ADBD3` | teal-ink **11,71 : 1** | |
| `--on-accent` di `--teal` | `#06110F` | **7,45 : 1** | |
| `--amber` | `#E0A94A` | — | paket, edge |
| `--stroke` / `--rule` | `#4E6864` / rgba(237,243,239,.14) | — | |
| `--stage-a` / `--stage-b` | `#0F1C1A` / `#070E0D` | — | |

**Objek 3D.**
- Geometri: 7 node — pengunjung (slab 0,42×0,62 m di `(-2,45; 0,86; 1,05)` + layar emissive + stand), edge (torus 0,17/0,036 + bola inti 0,06 di `(-1,2; 1,12; 0,42)` + batang), host (slab 1,9×0,2×1,38 di `(0,42; 0; -0,12)` + strip teal + 4 kaki) dengan 3 VM `RoundedBoxGeometry(0,5; 0,26; 0,5)` di x −0,56 / 0,02 / 0,60 + band & LED emissive, lapangan (slab 1,25×0,12×1,0 di `(2,12; 0; 1,08)` + NVR + 3 kamera + PC klien). Kabel: 8 `CatmullRomCurve3` → `TubeGeometry` (40 segmen, r 0,012 trunk / 0,008 dalam) ; **paket**: 1 `InstancedMesh` sphere r 0,024, 32 instance, warna per instance (amber/teal). Lantai: grid 16/32 + `ShadowMaterial`.
- Material: `MeshStandardMaterial` roughness 0,5–0,6 metalness 0,45–0,55; emissive teal/amber 1,8–2,4; `RoomEnvironment` PMREM (0,22); fog `0x0a1312` 8→22; ACES exposure 1,1; shadow 2048 (1024 software). Tanpa tekstur (kecuali sprite glow radial 128² untuk halo).
- Kamera: `PerspectiveCamera` 36° (naik di layar sempit); 3 vantage + fokus node: **V0** `(1,9; 4,0; 9,9)`→`(-0,12; 0,35; 0,50)` (overview 7 titik), **V1** `(0,52; 1,05; 2,15)`→`(0,16; 0,42; -0,02)` (host dekat), **V2** `(2,0; 0,95; 2,5)`→`(2,05; 0,26; 1,02)` (lapangan); scroll 0–0,5: V0→V1, 0,5–1: V1→V2 (smoothstep); fokus node = 1,25 m dari node, tinggi +0,55 m.
- Kontrol: `Orbit` drag (pitch `-0,28…+0,42 rad`, sens 0,005); raycast per `pointermove` pada mesh 7 node (42 mesh hit); hover → emissive naik + label aktif; klik → pilih + kamera terbang ke node; **label HTML** 7 `button.node-label` diproyeksikan tiap frame di atas node (`y+0,24`), disembunyikan (opacity 0) bila keluar margin 8 px atau bertumpuk (diurutkan dari jarak kamera); `#labels` ber-`aria-hidden` — jalur keyboard lewat 7 tombol daftar "Titik di topologi".

**Animasi.**

| Animasi | Durasi / easing | Pemicu |
|---|---|---|
| Paket di kabel | `u = (t·speed + i/n) mod 1`, speed 0,14–0,30 /s per alur | konstan saat 3D hidup |
| Fokus node (kamera) | 700 ms `easeInOutCubic` | klik node / label / daftar |
| Sorot node | emissive ×(1+1,6) lerp 9/s + skala 1,035 | hover / pilih |
| Label proyeksi + anti-tumpang-tindih | tiap frame, tanpa transisi | kamera bergerak |
| Kamera ikut scroll | kontinu, smoothstep `scrollP` (2 segmen) | scroll halaman |
| Kamera idle | ±0,012 rad (drift), tidak ada rotasi | konstan |
| UI hover/bahasa | 160 ms | hover |

**Library & lisensi.** Sama dengan r3-1 (three 0.169.0 MIT + `RoomEnvironment`, `RoundedBoxGeometry` MIT; font OFL).

**Ongkos byte / GPU.** HTML 165.260 B / **66.457 B gzip**; three sama (138 KiB br); desktop ≈206 KB br; ponsel & reduced = dokumen saja. GPU: **53 draw call, 16.032 segitiga**; 32 paket = 1 draw call; 8 kabel tabung = 8 draw call; 1 directional berbayang + 2 point + hemi; fog.

**a11y.** 7 node dapat dipilih lewat daftar tombol (bahasa ID/EN, `aria-pressed`); label kanvas-ke-DOM `aria-hidden` (tidak dobel dibacakan); kanvas `aria-hidden`; kartu info default ada di DOM; kontras 8,2–16,6 : 1; fokus terlihat; target ≥44 px; tidak ada scroll horizontal 390 px; 36 elemen interaktif (3 tautan inline <44 px, sama seperti r3-1).

**Fallback.** SVG `art2.svg` (3.687 B): 7 node + ghost 404/410 + legenda; flag + tombol "Coba 3D"; `lost` → SVG + "Muat ulang". Tanpa JS tetap terbaca.

**Ditolak.** Graf "POP Jakarta–Singapura" (tidak ada di CV — jangan karang); garis additive murni (sulit menampilkan perangkat; dipakai solid PBR + emissive); label MSDF di kanvas; scroll-jacking ala dunia 8–27 MB; lebih dari satu kanvas. **Catatan jujur**: label node yang bertumpuk disembunyikan (di overview 6 dari 7 tampil; label *Proxmox VE* bersembunyi di belakang label VM 2) — node tetap bisa diklik + ada daftar 7 titik.

---

## 4. Kandidat r3-3 — CETAK BIRU

**Arah.** Kertas gambar biru-linen: tumpukan homelab **explodable** aksonometrik — L0 host Proxmox → L1 tiga VM → L2 layanan (nginx, layanan internal) → L3 edge Cloudflare + 18 paket turun di kolom nginx. Scroll **merapatkan** tumpukan (exploded → rakitan); klik lapisan **mengisolasi** (naik 0,26 m, sisanya redup 0,26). **Alasan**: pola (f) explode/assemble + (c) metafora infra; tiap lapisan = fakta homelab nyata; rasa kertas teknik membedakan dari dua lainnya dan dari K1.

**Token warna (`body.c3`)** — plus tekstur grid 34 px di bg (`background-blend-mode: multiply`).

| Token | Nilai | Kontras thd bg | Catatan |
|---|---|---|---|
| `--bg` / `--surface` / `--panel` | `#EFEBDF` / `#F7F4EA` / `#F1EDE1` | — | kertas gambar |
| `--fg` | `#17302D` | **11,77 : 1** | tinta hijau tua |
| `--fg-2` | `#2F4B47` | **7,94 : 1** | |
| `--muted` | `#4E6662` | **5,18 : 1** (5,61 di surface) | label |
| `--teal` / `--teal-ink` | `#2C6E68` / `#173F3B` | teal-ink **9,73 : 1** | |
| `--on-accent` di `--teal` | `#F7F3E9` | **5,36 : 1** | |
| `--amber` | `#C9862B` | — | aksen, sorotan error |
| `--stroke` / `--rule` | `#5E7873` / rgba(23,63,59,.2) | — | garis |
| `--stage-a` / `--stage-b` | `#F2EEE2` / `#E6E0CE` | — | |

**Objek 3D.**
- Geometri: 4 `Group` lapisan (`restY` 0,10 / 0,345 / 0,535 / 0,86 m). L0: `RoundedBox(2,8; 0,16; 1,9)` teal + 3 soket VM + 6 takik ventilasi; L1: 3 tile cream `0,72×0,13×1,08` + strip warna (teal/ink/amber) + 6 pin; L2: 3 blok layanan `0,56×0,07×0,6`; L3: torus edge `0,34/0,06` + cap + cincin. Tiap mesh diberi `EdgesGeometry` → `LineSegments` tinta (opacity 0,85) = "garis cetak biru". Kertas: `PlaneGeometry(18,18)` + tekstur kanvas 2D prosedural (repeat 4×4, anisotropy 4). Paket: 1 `InstancedMesh` 18 kuning/teal turun di kolom x −0,88.
- Material: `MeshStandardMaterial` matte (roughness 0,92, metalness 0) — clay/kertas; tanpa PBR transmissive; hemi 1,15 + directional 1,55 (shadow 2048/1024), ACES exposure 1,0. Tanpa PMREM (hemat satu pass PMREM; warna datar disengaja).
- Kamera: `PerspectiveCamera` 26° (lensa panjang, naik di layar sempit); arah `(3,35; 2,9; 4,35)` dinormalisasi; target `(-0,3; 1,5→0,48; 0)`; jarak `10,2→7,4 m`; scroll memetakan `gap` tumpukan: `lerp(0,70 → 0,055 m, smoother(scrollP))`.
- Kontrol: `Orbit` drag (pitch `-0,2…+0,38`, sens 0,005); raycast per `pointermove`; hover → angkat 0,1 m + sorot; klik → pilih lapisan (angkat 0,26 m, lapisan lain redup ke opacity 0,26, garis tinta meredup); klik ulang/daftar → lepas. Daftar "Lapisan tumpukan" 4 tombol.

**Animasi.**

| Animasi | Durasi / easing | Pemicu |
|---|---|---|
| Rakit tumpukan (`gap` 0,70→0,055 m) | mengikuti `smoother(scrollP)`, respons `gap += (gapV-gap)·dt·6` (≈0,5 s menetap) | scroll halaman |
| Angkat lapisan terpilih | 0,26 m, lerp `dt×8` | klik/hover |
| Redup lapisan lain | opacity 1→0,26, lerp `dt×8`, `transparent` aktif saat <0,99 | pilih |
| Fokus kamera | 700 ms `easeInOutCubic` | klik lapisan |
| Paket turun | `u = (t·0,1 + i/18) mod 1` | konstan |
| Napas lapisan | ±0,004 m @ 0,6 rad/s + fase | konstan (halus) |

**Library & lisensi.** three 0.169.0 (MIT) + `RoundedBoxGeometry` (MIT) saja — tanpa `RoomEnvironment` (tidak pakai PMREM). Font OFL sama.

**Ongkos byte / GPU.** HTML 153.896 B / **63.695 B gzip**; three sama; desktop ≈204 KB br. GPU: **86 draw call, 6.170 segitiga** — paling ringan dari tiga (tidak ada PMREM, tekstur kecil, 4 grup). Shadow 2048/1024, 18 instanced dot = 1 draw call.

**a11y.** 4 tombol daftar lapisan (DESC jelas: L0 host … L3 edge); kartu info default + hasil klik di DOM; kanvas `aria-hidden`; kontras 5,2–11,8 : 1; fokus terlihat; target ≥44 px; 33 elemen interaktif (3 tautan inline <44 px); tidak ada scroll horizontal 390 px.

**Fallback.** SVG `art3.svg` (2.981 B): 4 pelat isometrik + label L0–L3 + garis bantu putus-putus; flag + "Coba 3D"; `lost` → SVG + "Muat ulang"; tanpa JS terbaca.

**Ditolak.** "Switch 1U raksasa" persis arah C riset (terlalu banyak sub-bagian PCB/kipas/PSU untuk satu putaran; tumpukan 4 lapisan lebih jujur ke data homelab); material transmissive/volumetrik; ortografis penuh (perspektif 26° menjaga tepi & label tetap terbaca tanpa distorsi); auto-rotate; teks 3D.

---

## 5. Tabel perbandingan

| | r3-1 RAK | r3-2 TITIK | r3-3 CETAK BIRU |
|---|---|---|---|
| **Satu baris** | Rak 12U prosedural di studio gading; 6 unit = 6 bagian CV; kamera turun rak saat scroll | Tumpukan homelab explodable di kertas gambar; scroll merakit, klik mengisolasi lapisan | Topologi ruang NOC malam; 32 paket berjalan di 8 kabel; scroll mengikuti alur paket |
| Palet | terang gading + teal + amber | terang kertas + tinta hijau + amber | gelap hijau-arang + teal neon + amber |
| Objek | 1 rak 12U, 6 unit + kabel | 4 lapisan + garis tinta + 18 paket | 7 node + 8 kabel + 32 paket |
| Kamera | 32°, orbit + dolly turun | 26°, orbit + rakit (gap 0,70→0,055) | 36°, orbit + 3 vantage (V0/V1/V2) |
| Raycast | 6 unit | 4 lapisan | 7 node (42 mesh) |
| Label | kartu info DOM + daftar 6 | kartu info DOM + daftar 4 | 7 label HTML diproyeksikan + daftar 7 |
| Draw call / tris [T] | 243 / 17.072 | 86 / 6.170 | 53 / 16.032 |
| HTML mentah / gzip [T] | 163.977 / 65.639 B | 153.896 / 63.695 B | 165.260 / 66.457 B |
| Muat 3D (br) [T] | three 138 KB + addon 2 KB | three 138 KB + 1 KB | three 138 KB + 2 KB |
| Fallback | SVG rak 4.703 B | SVG tumpukan 2.981 B | SVG topologi 3.687 B |
| Ponsel ≤760 px | SVG, three 0 KB | SVG, three 0 KB | SVG, three 0 KB |
| Kekuatan | paling literal & mudah dibaca; highlight perangkat jelas | paling menjelaskan arsitektur homelab; paling ringan di GPU | paling "hidup" (paket) & paling dekat ke topologi yang sudah dikenal |
| Risiko | 243 draw call (tertinggi); rak = benda umum | 4 lapisan bisa dibaca kurang seperti "rak" | paling dekat K1 yang pernah dicabut; label bertumpuk disembunyikan (6/7 di overview) |

Urutan pilihan pribadi (bukan keputusan): **r3-3 CETAK BIRU** (paling menjelaskan "infra yang bisa koding" dengan biaya GPU terkecil) → **r3-1 RAK** (paling gampang dibaca perekrut) → **r3-2 TITIK** (paling dramatis, paling dekat K1). Sir yang memilih.

---

## 6. Halaman error (`r3-<n>-error.html`)

- Satu templat per kandidat, palet & font sama dengan kandidatnya (body.c1/c2/c3), **tanpa WebGL & tanpa three** (85.103 / 84.101 / 83.430 B mentah; 48.388 B gzip untuk r3-1).
- Pemilih kode **403, 404, 410, 500, 502, 503** (`aria-pressed`, min 44×44 px); teks ID/EN diambil dari tabel yang sama dengan r2-3+ (pesan nyata: 404 "Tidak ada rute ke alamat ini." → "berhenti di hop 4", 403 "ditahan di gerbang", 410 "node dimatikan", 500 "paket berbalik", 502 "hulu diam", 503 "menunggu maintenance"); ganti kode → kode besar, judul, pesan, baris `end`, dan **sorotan SVG** berganti (`[data-err]` → kelas `.is-err` + drop-shadow amber); ganti bahasa → seluruh blok `[data-l]` berganti, `document.title` ikut.
- Ilustrasi = SVG fallback yang sama (`art1/2/3`) dengan grup `data-err` per kode: r3-1 → 403 router, 404 slot kosong (dashed), 410 unit yang dulu ada, 500 Proxmox, 502 switch, 503 PDU; r3-2 → 403 edge, 404 node "tidak dikenal", 410 node "dihapus", 500 VM 1, 502 link tunnel, 503 host; r3-3 → 403 L3 edge, 404 pelat hantu, 410 L2 layanan, 500 L1 VM, 502 sambungan L3–L2, 503 L0 host.
- Tombol: "Kembali ke beranda" → `r3-<n>.html#home`, + CV / Proyek, + footer "Kembali ke kandidat".

Bukti interaksi [T]: r3-1 error — klik 503 → judul "Layanan sedang tidak tersedia.", end "menunggu maintenance", `[data-err].is-err = ['503']`; klik 502 di blok EN + toggle EN → "The gateway got no answer from upstream.", `lang=en`, title "502 · Bad Gateway · …", `is-err = ['502']`.

---

## 7. Bukti verifikasi (angka)

Semua diukur ulang pada build final di atas `http://127.0.0.1:8138` (Chromium 145.0.7632.6 headless, SwiftShader).

| Uji | r3-1 RAK | r3-2 TITIK | r3-3 CETAK BIRU |
|---|---|---|---|
| Desktop 1280×800: `body[data-gl]` | `on` | `on` | `on` |
| Renderer (canvas yang sama) | `ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero)), SwiftShader driver)` | sama | sama |
| `window.__r3Stats()` | 243 call / 17.072 tri / dpr 1 / webgl 2 | 53 / 16.032 / dpr 1 / webgl 2 | 86 / 6.170 / dpr 1 / webgl 2 |
| Ponsel 390×844 (`mobile:true`) | `off`, resource = **[]** (three 0 KB), SVG tampil | `off`, [] | `off`, [] |
| `prefers-reduced-motion: reduce` | `off`, `matchMedia=true`, resource **[]**, flag "Mode diam…" | — (shell sama) | — |
| `webglcontextlost` (WEBGL_lose_context) | `lost`, kanvas→SVG, flag "Konteks WebGL hilang — … / Muat ulang", toast muncul, `#info` display none | shell sama | shell sama |
| Interaksi pointer nyata: hoverUntilPointer (scan raycast sampai `cursor=pointer`) + klik | hit (729,464) → `infoDev=router` (03/06), `.idx-item.is-on = 1`; drag sebelumnya mengubah orbit | hit (673,390) → `viewer` (01/07), `is-on = 1`; drag lebih dulu | hit (785,464) → `vms` (02/04), `is-on = 1` |
| Scroll menggerakkan kamera/objek | piksel stage berubah **32,9 %** (scroll 1800) | **17,0 %** (scroll 2000) | **59,9 %** (scroll 4862 = dasar); `stats.gap` 0,700 → **0,057** |
| Ganti view / bahasa | `#proyek`/`#cv` → `data-view` berubah, 3D di-dispose (`gl=boot`); EN → info card "A server rack you can turn." | shell sama | shell sama |
| Log konsol | 0 error (hanya warning PMREM `sigmaRadians 0.05` dari `RoomEnvironment`, bawaan three) | 0 error (warning sama) | 0 error |

**Angka checklist.**

- Kontras teks: c1 5,43–16,91 : 1 · c2 7,45–16,61 : 1 · c3 5,18–11,77 : 1 (semua ≥ 4,5 : 1).
- Target sentuh: semua tombol/aksi ≥ 44 px; **3 tautan teks inline** (<44 px: mail 37/27 px, 2 tautan footer 17 px) — dibiarkan sebagai tautan inline, dicatat.
- 1 `<h1>` terlihat per view (Home: `Muhammad Dasril Asdar`; Proyek: `Proyek`; CV: `Muhammad Dasril Asdar`); h1 halaman lain `display:none` (tidak di pohon a11y).
- Tanpa scroll horizontal di 390 px: `scrollWidth 390 = innerWidth 390` (ketiga kandidat).
- Kanvas `aria-hidden=true`; 1 `role="img"` (fallback SVG) per halaman; `#labels` `aria-hidden=true` + 7 tombol daftar sebagai jalur keyboard.
- Fallback SVG ukuran: 4.703 / 3.687 / 2.981 B; render di 390 px pada skala ≈0,52–0,56 → label utama ≈11 px, sub-label ≈8 px (kecil; dicatat).
- Byte: HTML gzip 63,7–66,5 KB; desktop + three br ≈206 KB (target G-09 ≤250 KB lulus **dengan kompresi**; tanpa kompresi 300–302 KB, melampaui target — wajib gzip/br di nginx); ponsel/reduced 63,7–66,5 KB.
- GPU: 53–243 draw call (≤300), 6.170–17.072 segitiga (≤2 juta), DPR ≤1,75 (1 di software), shadow ≤2048, rAF berhenti di luar viewport.

---

## 8. Berkas & ukuran

| Berkas | Ukuran | Keterangan |
|---|---|---|
| `docs/mockup/r3-1.html` | 163.977 B (65.639 gz) | mandiri; CSS+font base64, modul core+scene1+shell inline, SVG inline, three dari CDN |
| `docs/mockup/r3-2.html` | 165.260 B (66.457 gz) | idem, scene2 (gelap) |
| `docs/mockup/r3-3.html` | 153.896 B (63.695 gz) | idem, scene3 (cetak biru) |
| `docs/mockup/r3-1-error.html` … | 85.103 / 84.101 / 83.430 B | tanpa three; pemilih 6 kode; SVG yang sama dengan fallback |
| `docs/mockup/r3-src/base.css` | 21.640 B | token + komponen |
| `docs/mockup/r3-src/core.js` | 4.828 B | orbit, tween, makeInfo, deteksi renderer |
| `docs/mockup/r3-src/scene1.js` | 23.531 B | rak 12U |
| `docs/mockup/r3-src/scene2.js` | 25.506 B | topologi + paket |
| `docs/mockup/r3-src/scene3.js` | 15.761 B | tumpukan explodable |
| `docs/mockup/r3-src/shell.js` | 5.755 B | view/bahasa/state `data-gl`/contextlost/copy |
| `docs/mockup/r3-src/art1.svg` … `art3.svg` | 4.703 / 3.687 / 2.981 B | ilustrasi tangan, palet token |
| `docs/mockup/r3-src/build_r3.py` | 49.991 B | pembangun (konten nyata + perakitan bundle) |
| `docs/mockup/r3-src/cdp_shot.mjs` | 9.691 B | driver Chromium headless (screenshot + bukti) |
| `docs/mockup/r3-src/fonts/*.woff2` | 22.288 + 14.904 B | salinan dari `assets/fonts/` (OFL) |
| `docs/mockup/shots/r3-*.png` | 17 PNG (3.7M) | semua 1280×800 atau 390×844 |
| `docs/desain-r3-sanitasi.md` | 4.2 KB | apa yang dihapus dari mockup (nomor VM, layanan internal, perangkat keras) + pola gate grep |

**Shot** (`docs/mockup/shots/`): `r3-{1,2,3}-desktop.png` (1280×800), `r3-{1,2,3}-mobile.png` (390×844), `r3-{1,2,3}-404.png` (1280×800), `r3-{1,2,3}-active.png` (keadaan 3D aktif: drag + hover raycast + klik objek), plus bukti tambahan `r3-1-proyek.png`, `r3-2-cv.png`, `r3-1-en.png`, `r3-1-lost.png`, `r3-1-reduced.png`.

Cara bangun ulang: `python3 docs/mockup/r3-src/build_r3.py <dir_keluar>` → 6 HTML. Sumber konten (nama, ringkasan, Prima Karya, 6 proyek + URL repo, 5 kartu sertifikat/6 PDF, pendidikan, bahasa) ada di `build_r3.py` dan sama dengan CV r2-3+.

---

## 9. Batasan jujur & utang sebelum produksi

1. **Three.js masih dari CDN (r169).** Kartu mengizinkan untuk mockup; ADR-12 & riset-r3 minta **tanpa CDN saat runtime** → sebelum merge: vendor `three@0.188.0`, tree-shake (esbuild) entri yang dipakai + `RoundedBoxGeometry`/`RoomEnvironment`, ganti `import('three')` → `import('../assets/vendor/three-bundle.js')`, ukur ulang gzip terhadap G-09.
2. **Byte desktop 300–302 KB tanpa kompresi.** Dengan gzip/br ≈207 KB (lulus target 250 KB). Syarat: nginx mengirim gzip/br untuk HTML (font base64 ikut terkompresi). Jika tidak, target G-09 meleset.
3. **GPU nyata belum diukur.** Semua angka render dari SwiftShader (CPU). Draw call/tris di bawah anggaran, tetapi FPS di laptop/ponsel harus diuji di perangkat nyata; tier kualitas otomatis (3 langkah ala skill) belum dibuat.
4. **Fallback = SVG, bukan poster render.** Lebih kecil & tematik, tetapi tidak memperlihatkan material/bayangan 3D. Teks sekunder SVG ≈8 px pada 390 px (label utama ≈11 px).
5. **Label r3-2 bertumpuk.** Di overview 6 dari 7 label tampil; label host (`Proxmox VE`) disembunyikan saat bertumpuk dengan VM 2 (by design: urut jarak kamera). Jalur tetap: klik node atau daftar 7 titik.
6. **Tiga tautan inline < 44 px** (mail + 2 footer) — bukan tombol, tidak diubah.
7. **`?record=1` / poster MP4** tidak dibuat; tangkapan diambil dari Chromium headless.
8. **K1 check**: r3-2 adalah gelap-topologi. Pembeda dari K1 yang dicabut: tanpa Lenis, three diunduh dinamis (0 KB di ponsel/reduced), 1 kanvas tanpa scroll virtual, fallback SVG. Kalau Sir menilai ini tetap terlalu dekat K1, pilih r3-1 atau r3-3.

---

## 10. Satu baris pembeda tiap kandidat

- **r3-1 RAK** — Rak 12U prosedural di studio gading: enam unit = enam bagian CV, kamera turun rak saat scroll, klik unit → sorot + kartu peran.
- **r3-2 TITIK** — Topologi ruang NOC malam: 32 paket berjalan di 8 kabel, scroll mengikuti alur pengunjung → edge → VM → host → lapangan, klik node → kamera terbang.
- **r3-3 CETAK BIRU** — Tumpukan homelab explodable di kertas gambar: scroll merakit L0→L3, klik lapisan mengisolasi dan meredupkan sisanya.
