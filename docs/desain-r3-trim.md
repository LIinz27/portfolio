# Saring gimmick ronde 3 — tabel SIMPAN / PANGKAS / KURANGI

| | |
|---|---|
| Versi | v1 — 2026-12-29 (WITA) |
| Penulis | rupa (kartu `t_28c2ab26`) |
| Status | **LOKAL saja** — branch `r3-3d`, belum merge ke `main`, belum deploy |
| Input | kritik Sir: "buat apa kalau yang Interactive dan ada animasi cuma gimmik?" → lanjut 3D tapi disaring; kandidat r3 commit `7ce9d4a` |
| Dasar | `docs/desain-r3.md` §Animasi tiap kandidat |
| Diterapkan ke | `docs/mockup/r3-1.html`, `r3-2.html`, `r3-3.html` (dibangun ulang dari `docs/mockup/r3-src/scene1.js`, `scene2.js`, `scene3.js`) |
| Tangkapan | `docs/mockup/shots/r3-{1,2,3}-{desktop,mobile,active}.png` (9 PNG ditimpa) |

**Brief, 8 baris.** (1) Setiap interaksi/animasi/efek di 3 kandidat r3 diuji dengan satu kriteria harfiah: dihapus → pengunjung kehilangan informasi atau fungsi? (2) Kalau tidak → hiasan → PANGKAS. (3) Material/cahaya/bayangan/gaya visual tetap, yang dipangkas hanya gerak hiasan. (4) Keputusan ditulis satu baris per item (SIMPAN/PANGKAS/KURANGI) di tabel ini. (5) Terapkan ke 3 mockup lewat sumber `r3-src` lalu build ulang — token/warna/desain tidak disentuh. (6) Render ulang desktop/mobile/active ke `shots/`, cek vision + angka. (7) Commit + push ke `r3-3d`, jangan sentuh `main`/live. (8) Laporkan jumlah interaksi sebelum vs sesudah, daftar dipangkas, path, hash.

---

## 1. Tabel keputusan

Kriteria uji dipakai harfiah: **LAYAK** bila setelah dihapus pengunjung kehilangan informasi atau fungsi (navigasi, menemukan, membandingkan, membuktikan, membaca isi CV). Kalau bisa dihapus tanpa kehilangan itu = **hiasan → PANGKAS**. Kolom "Uji" menyebut kehilangannya; "—" berarti tidak ada yang hilang.

### 1.1 Interaksi/animasi yang sama di ketiga kandidat

| Nama | Kandidat | Apa yang dilakukan | Uji: info/fungsi yang hilang bila dihapus | Keputusan | Alasan (1 baris) | Didapat pengunjung (bila SIMPAN) |
|---|---|---|---|---|---|---|
| Drag orbit | r3-1 · r3-2 · r3-3 | Pointer drag mengubah yaw/pitch kamera mengelilingi objek (tanpa wheel; inersia damping 0,9) | Tidak bisa melihat sisi belakang/atas objek — rak dari sisi lain, kabel & tumpukan dari sudut lain | **SIMPAN** | Satu-satunya cara memeriksa objek 3D dari sudut lain | Inspeksi objek bebas; objek benar-benar 3D, bukan gambar datar |
| Kursor grab/pointer | r3-1 · r3-2 · r3-3 | `canvas.style.cursor` jadi `pointer` saat raycast kena objek, `grab` saat kosong | Tidak ada tanda bahwa objek bisa diklik/diputar (afordans hilang) | **SIMPAN** | Umpan balik target, bukan hiasan | Tahu bagian mana yang bisa dipilih sebelum mengeklik |
| Hover raycast → kartu info | r3-1 · r3-2 · r3-3 | Pointer di atas unit/node/lapisan mengganti kartu `#info` + menyorot objek (rincian per kandidat di §1.2) | Peran tiap bagian tidak terbaca tanpa klik (membaca isi CV jadi 2 langkah) | **SIMPAN** | Membawa data CV (peran unit/node/lapisan) | Membaca peran 6 perangkat / 7 node / 4 lapisan cukup dengan menunjuk |
| Klik pilih objek | r3-1 · r3-2 · r3-3 | Klik objek mengunci pilihan (`selected`), mengisi kartu info, menandai tombol daftar `aria-pressed`; klik ulang/kosong melepas | Pilihan tidak bisa dikunci/dibandingkan dengan tenang; jalur keyboard ke objek lewat daftar tidak sinkron | **SIMPAN** | Fungsi inti: memilih lalu membaca | Isolasi/fokus pada satu bagian + kartu info tetap terbuka |
| Daftar indeks (`.idx-item`) | r3-1 · r3-2 · r3-3 | 6 / 7 / 4 tombol daftar memanggil hover/pilih yang sama (keyboard, `aria-pressed`, fokus terlihat) | Pengunjung tanpa pointer/3D (keyboard, screen reader) tidak bisa memilih bagian | **SIMPAN** | Jalur akses non-pointer ke data yang sama | Navigasi keyboard + alternatif saat 3D mati |
| Transisi UI hover/fokus 160 ms | r3-1 · r3-2 · r3-3 | `transition` nav, tombol, `.idx-item`, `.node-label`, toast | Umpan balik status hover/fokus/aktif hilang (state ambigu) | **SIMPAN** | State feedback a11y, bukan ornamen | Tahu apa yang sedang disentuh/difokuskan |
| Ganti view Home/Proyek/CV | r3-1 · r3-2 · r3-3 | `html[data-view]` + hash; 3D di-dispose saat keluar Home, boot lagi saat kembali | Halaman Proyek & CV (isi CV, 6 proyek, sertifikat) tidak bisa dibuka | **SIMPAN** | Navigasi utama | Membaca CV, proyek, sertifikat |
| Ganti bahasa ID/EN | r3-1 · r3-2 · r3-3 | `html[data-lang]`; kartu info, label node, judul ikut berganti | Versi bahasa Inggris hilang | **SIMPAN** | Isi CV dwibahasa | Membaca CV dalam dua bahasa |
| Salin email + toast | r3-1 · r3-2 · r3-3 | Klik `.copy` menyalin alamat email, toast muncul 1,9 s lalu hilang | Tidak bisa menyalin email sekali klik | **SIMPAN** | Fungsi kontak | Email tersalin + konfirmasi |
| Fallback & pemulihan | r3-1 · r3-2 · r3-3 | `prefers-reduced-motion` / ≤760 px / WebGL gagal → SVG statis + flag + "Coba 3D"; `webglcontextlost` → SVG + "Muat ulang"; rAF berhenti saat stage di luar viewport | Pengunjung ponsel/reduced-motion/WebGL mati kehilangan seluruh isi objek; konteks hilang = layar beku | **SIMPAN** | Akses + fungsi pemulihan | Semua tetap terbaca di perangkat tanpa 3D; bisa opt-in 3D |

### 1.2 Animasi/efek khas tiap kandidat

| Nama | Kandidat | Apa yang dilakukan | Uji: info/fungsi yang hilang bila dihapus | Keputusan | Alasan (1 baris) | Didapat pengunjung (bila SIMPAN) |
|---|---|---|---|---|---|---|
| Sorot unit (veil + garis tepi) | r3-1 | Veil teal 0→0,2 dan garis tepi 0→0,9 di-lerp (`dt×10`) saat hover/pilih | Tidak jelas unit mana yang sedang dijelaskan kartu info | **SIMPAN** | Penghubung visual kartu info ↔ unit | Menunjuk unit = langsung tahu unit mana yang dijelaskan |
| Fokus kamera ke unit | r3-1 | Tween 550 ms (`easeInOutCubic`): target y ke unit, radius 1,92→1,02 m; lepas 500 ms | Kamera tidak mendekat; unit di rak 12U terlalu kecil untuk diperiksa detailnya | **SIMPAN** | Fungsi "mendekat ke bagian" | Unit terpilih membesar dan terpusat |
| Scroll menurunkan kamera | r3-1 | `scrollP` → target y 0,555→0,240 m, radius 1,92→1,48 m, azimut −0,32→+0,42 rad (smoothstep) | Tidak ada yang mengungkap susunan rak dari atas ke bawah saat halaman dibaca | **SIMPAN** | Scroll mengungkap struktur rak, bukan hiasan | Rak dibaca bertahap seiring halaman digulir |
| **LED berkedip** | r3-1 | 60 LED `emissiveIntensity` = base × (0,62–1,0) sinus 1,0–2,6 s, fase acak | — (LED tetap menyala statis; tidak ada data yang bergantung pada kedipan) | **PANGKAS** | Idle shimmer tanpa info | — |
| **Kamera idle breath** | r3-1 | Azimut drum: `sin(t·0,22) × 0,012 rad` saat diam | — (objek diam pun tetap terbaca penuh) | **PANGKAS** | Gerak hiasan saat pengunjung tidak berbuat apa-apa | — |
| Paket di 8 kabel | r3-2 | 32 sphere (InstancedMesh) berjalan di 8 `CatmullRomCurve3`; speed 0,14–0,30/s per alur, warna amber/teal | Jalur & arah aliran pengunjung→edge→VM→lapangan tidak terbaca (kabel hanya garis statis) | **SIMPAN** | Penanda paket = penunjuk jalur (contoh layak) | Melihat ke mana request mengalir dan node mana yang terhubung |
| Kamera vantage ikut scroll | r3-2 | `scrollP` 0–0,5: V0→V1 (overview→host), 0,5–1: V1→V2 (host→lapangan) | Tidak bisa mengikuti alur paket dari overview ke host lalu ke lapangan | **SIMPAN** | Scroll menuntun pembacaan topologi | Urutan baca: 7 titik → Proxmox + 3 VM → Prima Karya |
| Label node proyeksi + anti-tumpang | r3-2 | 7 `button.node-label` diproyeksikan tiap frame di atas node; disembunyikan bila keluar margin/bertumpuk | Nama node hilang di kanvas; pengunjung harus menebak bulatan mana dan mengandalkan daftar saja | **SIMPAN** | Mengenali node langsung di kanvas | Nama node terbaca di tempatnya, bisa diklik |
| Sorot node (emissive ×1,6) | r3-2 | `emissiveIntensity` naik ×(1+1,6) saat hover/pilih | Tidak jelas node mana yang dijelaskan kartu info | **SIMPAN** | Penghubung kartu info ↔ node | Node yang ditunjuk menyala, langsung terhubung ke kartu |
| **Napas emissive** | r3-2 | `+0,12·sin(t·3+m.id)` pada emissive semua node, terus-menerus | — (emissive tetap menyala statis) | **PANGKAS** | Idle shimmer tanpa info | — |
| **Skala hover 1,035** | r3-2 | Semua node membesar 3,5% saat hover/pilih (lerp `dt×9`) | — (emissive + label `.is-on` + kartu info sudah menandai node) | **PANGKAS** | Zoom dekoratif, mubazir dengan sorot | — |
| Fokus kamera terbang ke node | r3-2 | Tween 700 ms (`easeInOutCubic`) ke vantage 1,25 m dari node setinggi +0,55 m | Node di topologi 3D tidak bisa diperiksa dari dekat setelah dipilih | **SIMPAN** | Fungsi "mendekat ke node" | Node terpilih dibawa ke depan mata |
| Rakit tumpukan (gap) | r3-3 | `scrollP` → `gap` 0,70→0,055 m (`smoother`, respons `dt·6`) | Tumpukan tetap terurai; hubungan "di atas/di bawah" tidak berubah jadi satu rakitan utuh | **SIMPAN** | Scroll mengungkap struktur exploded→rakit | Melihat lapisan menyatu menjadi satu mesin |
| Kamera ikut scroll | r3-3 | Jarak 10,2→7,4 m, target y 1,5→0,48 m mengikuti `smoother(scrollP)` | Komposisi tidak menyesuaikan saat lapisan merapat (bagian atas terpotong/terlalu jauh) | **SIMPAN** | Menjaga rakitan tetap terbaca saat merapat | Tumpukan tetap utuh di layar dari terurai ke rakit |
| Klik isolasi lapisan | r3-3 | Pilih → lapisan naik 0,26 m, material + garis lapisan lain redup ke opacity 0,26/0,3 (`dt·8`) | Tidak bisa memisahkan satu lapisan dari tumpukan untuk dibaca perannya | **SIMPAN** | Fungsi isolasi (inti arah CETAK BIRU) | Satu lapisan menonjol, sisanya memudar; kartu info lapisan terbuka |
| Hover angkat + sorot garis | r3-3 | Hover → naik 0,1 m (lerp `dt·8`), garis tinta lebih tebal (×1,35) | Tidak jelas lapisan mana yang sedang dijelaskan kartu info | **SIMPAN** | Penghubung kartu info ↔ lapisan | Menunjuk lapisan = langsung tahu lapisan mana yang dibaca |
| **Napas lapisan** | r3-3 | Semua lapisan `+sin(t·0,6+k)·0,004 m` saat diam | — (posisi diam sudah terbaca; tidak ada data pada gerakan 4 mm) | **PANGKAS** | Idle bob tanpa info | — |
| Paket turun di kolom nginx | r3-3 | 18 kubus (InstancedMesh) turun dari L3 edge ke L0 host di kolom x −0,88 (paket lintas lapisan) | Arah trafik edge→layanan (nginx) tidak terbaca dari garis putus-putus saja | **SIMPAN** | Penanda jalur lintas lapisan (contoh layak) | Melihat request turun dari edge ke nginx di lapisan bawah |

### 1.3 Efek statis — **TETAP** (identitas visual, bukan animasi)

| Nama | Kandidat | Apa yang dilakukan | Keputusan | Alasan |
|---|---|---|---|---|
| Material PBR, tata cahaya, bayangan, environment, glow/halo statis, kabel & garis tinta, tekstur kertas | r3-1 · r3-2 · r3-3 | Material `MeshStandardMaterial`, directional+fill+rim/point light, shadow PCFSoft, `RoomEnvironment` (r3-1/r3-2), sprite halo statis (r3-2), `EdgesGeometry` tinta (r3-3), tekstur kertas kanvas (r3-3) | **TETAP** | Identitas visual 3 kandidat; tidak ada di antaranya yang berupa gerak. Yang dipangkas hanya gerak hiasan. |

---

## 2. Ringkasan angka

Hitungan = baris interaksi/animasi (tabel §1.1 + §1.2); efek statis §1.3 tidak dihitung.

| | r3-1 RAK | r3-2 TITIK | r3-3 CETAK BIRU |
|---|---|---|---|
| Interaksi/animasi bersama (§1.1) | 10 | 10 | 10 |
| Animasi khas sebelum (§1.2) | 5 | 7 | 6 |
| **Total sebelum** | **15** | **17** | **16** |
| PANGKAS | 2 | 2 | 1 |
| KURANGI | 0 | 0 | 0 |
| **Total sesudah** | **13** | **15** | **15** |
| Tersisa (SIMPAN) | 13 | 15 | 15 |

Tidak ada keputusan KURANGI: semua yang lolos uji boleh tetap pada intensitas penuh, semua yang gagal dihapus utuh (tidak ada setengah-setengah).

## 3. Daftar yang dipangkas

| # | Kandidat | Yang dipangkas | Di kode (`docs/mockup/r3-src/`) |
|---|---|---|---|
| 1 | r3-1 | LED berkedip (60 LED, sinus fase acak) | `scene1.js` — array `leds` + loop `emissiveIntensity` dihapus; LED tetap emissive 2,2 |
| 2 | r3-1 | Kamera idle breath `sin(t·0,22)×0,012 rad` | `scene1.js` — suku sinus di `az` dihapus; variabel `t` tak terpakai ikut dibuang |
| 3 | r3-2 | Napas emissive `+0,12·sin(t·3+m.id)` | `scene2.js` — suku sinus dihapus; emissive hanya naik saat hover/pilih |
| 4 | r3-2 | Skala hover/pilih 1,035 | `scene2.js` — blok lerp `root.scale` dihapus |
| 5 | r3-3 | Napas lapisan `sin(t·0,6+k)·0,004 m` | `scene3.js` — suku sinus dihapus dari `L.g.position.y` |

**Bug yang ditemukan saat menerapkan (diperbaiki, bukan desain baru):** redup lapisan r3-3 ("opacity 1→0,26" — sudah ada di `desain-r3.md` §4 dan diputuskan SIMPAN) ternyata tidak pernah terlihat karena `material.transparent` diubah saat runtime tanpa `material.needsUpdate = true` (three.js tidak mengganti program ke blended). Diperbaiki di `scene3.js`: `needsUpdate` dipasang hanya saat melewati ambang 0,99. Tanpa ini, "klik isolasi" hanya mengangkat lapisan tanpa meredupkan yang lain.

**Catatan jujur — selisih `desain-r3.md` vs kode `7ce9d4a` (tidak dihitung di tabel):** `desain-r3.md` §3 menyebut "Kamera idle ±0,012 rad" di r3-2 dan §4 menyebut "Fokus kamera 700 ms" di r3-3, serta §2 "Escape daftar" di r3-1 — tidak ada di kode. Tabel di atas menghitung yang **benar-benar ada** di kode `7ce9d4a` sebelum saring.

## 4. Bukti (diukur 2026-12-29, Chromium 145 headless, SwiftShader, `docs/mockup/r3-src/cdp_shot.mjs`)

| Uji | r3-1 | r3-2 | r3-3 |
|---|---|---|---|
| `body[data-gl]` desktop 1280×800 | `on` | `on` | `on` |
| Draw call / segitiga (tetap sama dengan `7ce9d4a`) | 243 / 17.072 | 53 / 16.032 | 86 / 6.170 |
| `scrollWidth − clientWidth` desktop 1280 | 0 | 0 | 0 |
| `scrollWidth − clientWidth` ponsel 390 | 0 | 0 | 0 |
| Ponsel 390×844 | `off` (SVG + flag), 0 resource three | `off` | `off` |
| Aksi aktif: drag + hover raycast + klik | hit (729,464) → 03/06 MikroTik Router, `.idx-item.is-on = 1` | hit (896,390) → `VM 1 · app (nginx)`, `is-on = 1` | hit (840,390) → `L2 · Layanan`, `is-on = 1`, lapisan lain redup (piksel gelap A→B: [31,5;88,7;81,7] → [89,8;122,4;115,6]) |
| Log konsol | 0 error (2 warning PMREM `sigmaRadians` bawaan `RoomEnvironment`) | 0 error (warning sama) | 0 error |
| Halaman error | byte-identik dengan `7ce9d4a` (sha256 sama, tidak dirender ulang) | idem | idem |

**Cek vision (vision_analyze, 9 PNG):** semua 9 gambar — 3 desktop, 3 mobile, 3 active — tidak ada teks tumpah/terpotong di dalam komponen (yang terpotong hanya paragraf yang memang di bawah lipatan viewport), 3D tampil di desktop/active, SVG + flag "Layar kecil" tampil di mobile. Cek khusus r3-3 active: lapisan L2 terangkat & lapisan lain pucat — terlihat setelah perbaikan `needsUpdate` di atas.

## 5. Berkas yang disentuh

| Berkas | Perubahan |
|---|---|
| `docs/desain-r3-trim.md` | dokumen ini (baru) |
| `docs/mockup/r3-src/scene1.js` | cabut LED berkedip + kamera idle breath |
| `docs/mockup/r3-src/scene2.js` | cabut napas emissive + skala hover |
| `docs/mockup/r3-src/scene3.js` | cabut napas lapisan; perbaiki toggle `transparent` (needsUpdate) untuk redup isolasi |
| `docs/mockup/r3-1.html`, `r3-2.html`, `r3-3.html` | dibangun ulang dari sumber (164.080 B / 165.549 B / 154.252 B) |
| `docs/mockup/shots/r3-{1,2,3}-{desktop,mobile,active}.png` | 9 PNG ditimpa (desktop 1280×800, mobile 390×844, active 1280×800) |
| `docs/mockup/r3-1-error.html` … `r3-3-error.html` | tidak berubah (sha256 sama) |

Tidak ada perubahan pada `base.css` (token, warna, tipografi, jarak), layout, konten, atau halaman error. Situs live/`main` tidak disentuh.
