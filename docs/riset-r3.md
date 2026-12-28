# Riset Putaran 3 — Desain 3D-first: 17 Situs, Katalog Pola, Lima Arah

| | |
|---|---|
| Versi | v1 — 2026-12-29 (WITA) |
| Penulis | nara (kartu `t_ee635f59`) |
| Pembaca | direktur, lalu `rupa` (kandidat + mockup) — **belum ada mockup** |
| Repo | `LIinz27/portfolio`, file ini `docs/riset-r3.md`, branch `r3-3d` (belum di-merge ke `main`, belum deploy) |
| Masukan | `docs/riset-r2.md` §3.2 (3D/WebGL art direction), `docs/riset-interaktif.md` §11 (library + ukuran), `docs/adr.md` (ADR-10 K1, ADR-14), `docs/spec.md` v1.5, `docs/desain-r2-plus.md` |
| Data mentah | `measure2.jsonl` (19 URL, desktop + ponsel), `measure.jsonl` (run 1), `measure_lib.py`, `shots/*.png` — di workspace kartu `t_ee635f59`, **tidak di-commit** |
| Tanggal akses semua situs | **2026-12-29** |
| Lingkup | RISET saja — tidak ada kode situs diubah, tidak ada mockup, tidak deploy |

**Cara baca.** **[T]** = diukur langsung 2026-12-29 dari VM100. **[K]** = klaim pihak lain (ditulis siapa). **[D]** = dugaan/penilaian saya.
Situs di dokumen ini **tidak** dipakai di `riset-r2.md` / `riset-interaktif.md` (lusion.co, basement.studio, activetheory, bruno-simon, unseen.co, utsubo, monogrid, obys, minhpham, mengto, jhey, henryheffernan, locomotive — tidak diukur ulang; yang relevan disebut sebagai pembanding).

---

## 0. Inti temuan (sebelum detail)

1. **3D-first itu mahal, dan yang paling mahal bukan yang paling "3D".** Dari 16 situs yang angkanya lengkap: median **5.471 KB** desktop, rata-rata 7.095 KB, **7 dari 16 di atas 7 MB**, tertinggi `ten.375.studio` **27.343 KB** (audio OGG 2–3 MB per bab) [T]. Situs dengan byte paling kecil justru yang paling "3D": `aircord.co.jp` **371 KB** (1 kanvas WebGL2 1170×655, gsap) dan `katiasmet.com` **568 KB** [T].
2. **Ponsel hampir tidak diringankan.** **11 dari 16** situs memuat ≥90 % byte desktop di 390 px (igloo **12.088 = 12.088**, emotion 10.451 → 10.454, ten.375 27.343 → 25.304, hubtown 13.722 → 11.673) [T]. Hanya oryzo yang memotong serius (10.840 → 3.785) dan aircord (371 → 217) [T]. Fallback ponsel yang umum **bukan** versi ringan, melainkan *poster* / tier kualitas (Shopify: "no 3D in 9 s, 2,0 MB" di ponsel [K: dappasol, 2026-11-10]).
3. **Library yang terlihat: three.js menang telak.** Terdeteksi di **11 dari 17** situs (string `three`/`WebGPURenderer`/`OrbitControls` di bundel JS same-origin) [T], termasuk `WebGPURenderer` di **8 situs** (igloo, hubtown, colombel, jesper, ivress, messenger, emotion, drone) [T]. `react-three-fiber` di 2 (ten.375, drone) [T]. **Babylon dan Spline: 0** di sampel ini [T — deteksi terbatas URL + teks JS same-origin]. Rive (2D overlay) di 4 situs (oryzo, landonorris, drone, shopify) [T].
4. **Jumlah `<canvas>` menyesatkan.** `crosswire.unseen.co` punya **18** `<canvas>` tapi hanya **1** konteks WebGL; `landonorris.com` **21** `<canvas>`, **2** GL (sisanya Rive 2D); `limestud.io` 7 `<canvas>` semuanya WebGL [T]. Yang menentukan ongkos GPU adalah jumlah draw call per frame, bukan jumlah tag.
5. **Yang membuat 3D jadi "bintang" (bukan latar):** (i) objek tunggal yang = subjeknya (`oryzo` coaster, `landonorris` helm), (ii) dunia yang di-scroll dengan kamera (`igloo`, `hubtown`, `ten.375`), (iii) data yang menggerakkan posisi objek (`eyes.nasa.gov` dari data misi; `drone.riotters` terrain LiDAR + hotspot). Sisanya (pelat cermin `aircord`, blok `crosswire`, 7 kanvas `limestud`) — indah, tapi bisa dicap dekoratif (§6).
6. **Tidak ada satu pun** dari 17 situs yang memakai metafora **literal** infrastruktur (rak server, kabel, paket). Terdekat: `crosswire` (blok logam abstrak, tema keamanan identitas), `drone.riotters` (terrain LiDAR + hotspot), `eyes.nasa.gov` (orbit dari data). Ini **lubang pasar** untuk niche kita — dan kebetulan yang paling murah dibangun prosedural (§4).

---

## 1. Metode, dan yang tidak bisa dipastikan

**Satu lapis ukur, 2026-12-29 dari VM100.** Chromium **Chrome for Testing 145.0.7632.6** headless (via browser-use), GPU = **SwiftShader** (rasterizer CPU, bukan GPU), cache dimatikan (`Network.setCacheDisabled` + `clearBrowserCache`), tunggu **8 dtk** setelah navigasi, tidak menggulir. Dua viewport:
- **desktop 780×437** (viewport bawaan browser-use — lebih kecil dari 1280×800 yang dipakai `riset-r2.md`; angka byte tidak bisa dibandingkan lintas dokumen),
- **ponsel 390×844**, DPR 2, `mobile=true`.

Yang dibaca: `performance.getEntriesByType('resource')` → jumlah respons + **jumlah `transferSize`** (KB = byte jaringan saat dimuat pertama tanpa cache); jumlah `<canvas>`; apakah `<canvas>` punya konteks WebGL2 (`getContext('webgl2')` → versi + renderer); pola nama berkas (ktx2, draco, basis, lenis, rive); teks halaman 240 karakter; `grep` bundel JS same-origin (≤12 berkas) untuk `REVISION`, `WebGPURenderer`, `OrbitControls`, `ScrollTrigger`, `@react-three`; tangkapan layar untuk 8 situs, dilihat langsung.

**Yang tidak bisa saya pastikan**

- **FPS/GPU nyata tidak terukur.** SwiftShader di VM100 memberi 1–6 fps pada semua situs 3D — angka itu hanya mencerminkan rasterizer CPU, **bukan** ponsel/laptop mana pun, jadi tidak saya laporkan sebagai bukti performa. Tidak ada uji baterai, tidak ada uji thermal.
- **Byte = muat pertama 8 dtk tanpa gulir.** Konten lazy di bawah lipatan, model GLB yang diunduh setelah scroll, dan audio yang belum diputar **tidak** terhitung → angka adalah batas bawah.
- **WebGPU tidak terbukti jalan di headless ini.** Sebagian situs WebGPU (ivress, colombel di ponsel) memberi `gl=[]` (kanvas ada, konteks WebGL tidak), dan beberapa memberi **0 `<canvas>` di light DOM** (igloo, messenger, shopify). Screen-shot igloo tetap menunjukkan igloo → kanvasnya ada di shadow DOM / dibuat setelah gerbang; `querySelectorAll` tidak melihatnya.
- **Gerbang klik.** `brand.ivress.co.jp` ("CLICK TO START"), `emotion-agency.com` ("Enter with audio / without"), `ten.375.studio` ("click anywhere to start") diukur **sebelum** masuk; yang terukur adalah layar gerbang/loader.
- **Versi three.js** hanya berhasil dibaca untuk `messenger` (**r180**, dari `REVISION` di chunk `App3D-*.js`) [T]; sisanya kosong. Versi situs lain di bawah ini [K] dari tabel dappasol (2026-11-10) — tidak saya konfirmasi ulang.
- **`landonorris.com`** melaporkan 178 KB total → source worker/cache-nya menutupi angka; [K] dappasol menyebut 5,5 MB. Saya tandai **tidak lengkap**, tidak dipakai di median.
- **Interaksi tidak diuji.** Klaim "drag", "hover", "raycast" berasal dari tangkapan layar/tulisan pihak lain [K], bukan dari uji pointer saya (pelajaran `riset-r2.md` §1: uji pointer sintetis sering tidak memicu handler).

**Label bukti**: [T] terverifikasi · [K] klaim pihak lain · [D] dugaan.

---

## 2. Tujuh belas situs 3D-first

Semua diakses **2026-12-29**. KB = desktop 780×437 / ponsel 390×844. Pola = kode di §3. Bukti: [T] ukur, [K] sumber pihak ketiga.

### 2.1 Tabel angka

| # | Situs | Kategori | 3D-nya mengerjakan apa | Pola | Pustaka terlihat | KB / 390 px | canvas (GL) | Bukti |
|---|---|---|---|---|---|---|---|---|
| 1 | `oryzo.ai` | Produk (Lusion) | Satu objek pahlawan di atas meja; gulir memindah kamera di sumbu Z; layer editor/wireframe oranye di layar awal | a, b | three + OrbitControls; Rive ×4 | **10.840 / 3.785** | 6 (1) | [T]; [K] utsubo: SOTM Apr 2026, "inertia" |
| 2 | `igloo.inc` | Brand (Abeto) | Dunia es: igloo balok bercelah cahaya, kabut, salju; gulir = kamera | b, f | three + WebGPURenderer + ScrollTrigger; KTX2 ×45 | **12.088 / 12.088** | 0 di light DOM | [T] ukur + layar; [K] r165 |
| 3 | `hubtown.co.in` | Real estat (Unseen) | Monolit 3D + mouse-reveal; gulir = kamera | b, g | three + WebGPURenderer + ScrollTrigger*; KTX2 ×19, GLB terbesar 1,9 MB, WAV 1,4 MB | **13.722 / 11.673** | 1 (1) | [T]; loader masih di layar setelah 8 dtk |
| 4 | `guillaumecolombel.fr` | Portofolio | Batu pecah → serpih saat pindah proyek, lanskap WebGPU; teks MSDF | a, e, f | WebGPURenderer + ScrollTrigger; `integral-msdf.png` 198 KB | **1.223 / 1.224** | 2 (1) | [T]; [K] save.design |
| 5 | `katiasmet.com` | Portofolio | Satu bunga 3D per proyek; drag → bunga meledak, proyek berikut | a, d, g | kanvas WebGL2 (**nama library tidak terbaca**); chunk Scene 118 KB | **568 / 582†** | 1 (1) | [T]; [K] save.design |
| 6 | `jesperlandberg.com` | Portofolio | Karusel WebGL + black hole (lensing) saat buka Profile | a, d | three + WebGPURenderer + ScrollTrigger; KTX2 ×44 | **8.527 / 5.936** | 1 (1) | [T]; [K] save.design |
| 7 | `brand.ivress.co.jp` | Brand (Utsubo) | Pengalaman sinematik satu kanvas; gerbang "CLICK TO START" | b | WebGPURenderer + ScrollTrigger + OrbitControls; opus audio | **5.207 / 5.207** | 1 (0 GL) | [T]; [K] utsubo: TSL WebGPU+WebGL |
| 8 | `landonorris.com` | Atlet | Helm 3D di-gulir; 21 canvas (Rive ×11) | a, b | three r174 [K]; Rive ×11; KTX2 ×26, Draco ×4 | **tidak lengkap** (178, SW) | 21 (2) | [T]; [K] dappasol |
| 9 | `messenger.abeto.co` | Game/brand (Abeto) | Planet kecil, pemain jalan sebagai kurir | — (game) | **three r180** + WebGPURenderer; Draco planet, OGG 2,3 MB | **5.734 / 5.734** | 0 (WebGPU) | [T]; [K] dappasol |
| 10 | `crosswire.unseen.co` | Keamanan (Unseen) | Blok logam-kaca gradasi pastel — "identity OS" | a, g | three + ScrollTrigger + OrbitControls; `animation.png` 5,3 MB | **7.217 / 7.154** | 18 (1) | [T] ukur + layar |
| 11 | `shopify.com/editions/spring2026` | Produk | Kanvas penuh di belakang halaman; gulir = kamera; 4 tier kualitas | b, d | `TierResolver` JS 232 KB; Lenis; KTX2, Rive | **1.571 / 1.349** | 0 (iframe 1) | [T]; [K] codrops |
| 12 | `ten.375.studio/en` | Studio (10 thn) | Komik 10 bab di ruang R3F; kamera melintasi panel | b | react-three-fiber + three + ScrollTrigger; OGG 2,8/2,5/2,2 MB | **27.343 / 25.304** | 1 (1) | [T]; [K] codrops |
| 13 | `emotion-agency.com` | Agensi | Gunung, rumput, partikel; gerbang audio | b, d | three + WebGPURenderer + ScrollTrigger; `office.glb` 3,0 MB; Draco/KTX2 | **10.451 / 10.454** | 10 (1) | [T]; [K] raresites |
| 14 | `aircord.co.jp` | Studio | Pelat cermin hitam memantulkan ruang dengan layar sian | a | gsap global; 1 kanvas **1170×655** WebGL2 | **371 / 217** | 1 (1) | [T] ukur + layar |
| 15 | `eyes.nasa.gov/apps/solar-system` | Sains | Tata surya dari data misi NASA; terbang ke objek | — (data) | three r185 [K]; `vendors.js` 640 KB | **3.856 / 4.027** | 1 (1) | [T] |
| 16 | `drone.riotters.com` | Drone inspeksi LiDAR | Medan 3D + hotspot → kamera terbang ke titik | b, g | r3f + three + WebGPURenderer; GLB 1,6 MB; Rive WASM 811 KB | **3.209 / 3.209** | 3 (1) | [T]; [K] save.design |
| 17 | `limestud.io` | Studio | 7 kanvas WebGL; logo krom mengikuti kursor [K] | a, g | Lenis; chunk Framer; 7 GL | **1.599 / 1.599** | 7 (7) | [T]; [K] save.design |

\* `hubtown` hanya run-1 yang berhasil membaca `infer` (three + WebGPURenderer + ScrollTrigger); run-2 `infer` time out di halaman yang berat — tiga tanda tersebut dari run-1 [T].
† `katiasmet` ponsel = run-1 (582 KB, 1 canvas); run-2 ponsel putus websocket.
**Median 16 situs (tanpa landonorris): desktop 5.471 KB; ponsel 4.617 KB.** 7/16 > 7 MB. 11/16 ponsel ≥ 90 % desktop. [T]

### 2.2 Yang "3D jadi bintang" — 4 resep dari sampel

1. **Satu objek = subjeknya** (oryzo, landonorris, aircord, colombel): kamera mengorbit/masuk, material satu jenis yang dirawat (kaca/cermin/logam), gulir = dolly. Paling mudah dijual: satu objek, satu cerita.
2. **Dunia yang ditembus gulir** (igloo, hubtown, ten.375, emotion, jesper): kamera di-jalankan sepanjang jalur; bobot byte 8–27 MB; gerbang klik/loader menjadi bagian pengalaman.
3. **Data yang menggerakkan objek** (eyes.nasa.gov, drone.riotters): posisi objek = data nyata, klik/hotspot → kamera terbang. Paling dekat dengan "infrastruktur yang bisa dijelaskan".
4. **Alat/gadget** (katia drag-kelopak, ivress sinematik, messenger game, shopify editions): 3D sebagai mekanik interaksi (drag/klik/main), bukan sebagai latar.

### 2.3 Dicoba, tidak masuk hitungan

- `endurosat.com` → **403 Forbidden** ke headless (0 KB) [T] — tidak bisa diukur.
- `exploreprimland.com` → **DNS tidak resolve** 2026-12-29 [T] (di daftar [K] utsubo/dappasol sebagai flythrough lanskap).
- `clipo.one` → redirect `hello.clipo.one`: 180 KB, 14 canvas tapi hanya 1 GL, chunk Framer — 3D-nya belum terbukti jadi bintang [D].
- `lusion.co`, `bruno-simon.com`, `activetheory.net`, `unseen.co` dst. → sudah di `riset-r2.md`/`riset-interaktif.md` §11.3, tidak diukur ulang.

---

## 3. Katalog pola 3D — (a)–(g)

Semua kolom "contoh" merujuk situs §2.1 (angka [T]) atau sumber [K]. Ongkos byte = **tambahan di atas HTML/CSS/JS halaman**; anchor-nya: Three.js 0.188.0 tree-shake minimal **134,8 KB gzip** (pasangan `three.core.js` + bundel esbuild 0.28.2, `riset-interaktif.md` §11.1, 2026-12-28) [T]; modul penuh via jsDelivr 420,4 KB gzip [K: ADR-12].

| Pola | Contoh terukur | Ongkos byte | Ongkos GPU | Fallback ponsel | A11y |
|---|---|---|---|---|---|
| **(a) Objek pahlawan tunggal berputar + drag orbit** | oryzo 10,8 MB; colombel 1,2 MB; aircord 371 KB; limestud 1,6 MB | three 134,8 KB + GLB 0,3–3 MB + KTX2 1–6 MB (kalau model); prosedural = 0 byte model → ±150–200 KB total [D] | 1 scene, ±15–50 draw call; loop rAF kontinu | poster still (WebP/AVIF 1 frame komposisi sama, ≤150 KB [D]); `pointer:coarse` → drag satu jari, auto-rotate mati; DPR ≤2 | kanvas `aria-hidden` + teks judul di DOM; tombol "putar/lewati" keyboard; `prefers-reduced-motion` → frame diam |
| **(b) Dunia/ruang yang di-scroll (kamera dolly)** | igloo 12,1 MB; hubtown 13,7 MB; ten.375 27,3 MB; emotion 10,5 MB; shopify 1,6 MB tanpa kanvas ≤8 dtk | **8–27 MB**; KTX2 19–45 berkas; audio OGG 2–3 MB/bab (ten.375) | paling berat: seluruh dunia dimuat; puluhan–ratusan draw call; bloom/AO menambah pass | 11/16 tidak meringankan di 390 px; Shopify punya tier "tanpa 3D" (no 3D in 9 s di ponsel [K]); igloo 12.088 = 12.088 [T] | scroll-driven = risiko scroll-jacking; sediakan anchor per bab; `reduced-motion` → **lompat** antar vantage (skill `flyTo` → jump, bukan terbang); progress tidak boleh satu-satunya penanda posisi |
| **(c) Metafora infrastruktur 3D nyata (rack, topologi ruang, kabel, paket)** | **0 literal** di 17 situs. Terdekat: crosswire (blok logam), drone.riotters (terrain LiDAR + hotspot), eyes.nasa (orbit data) | prosedural 0 byte model: `sweep` (profil disapu) untuk kabel, `lathe` untuk konektor, `Kit`/InstancedMesh untuk unit rak → ±150–200 KB gzip total termasuk three [D] | ringan–sedang: 1 draw call per bagian rak; 1 InstancedMesh untuk semua unit/paket | aman kalau prosedural & ≤1 scene | label tiap rak/node/port **di DOM** (bukan di kanvas); navigasi keyboard antar "objek" |
| **(d) Partikel / instanced** | emotion (rumput, partikel [K]); shopify (point cloud [K]); oryzo Rive dust? | ±0 byte tambahan kalau prosedural; 1 InstancedMesh = 1 draw call | vertex-bound; ratusan ribu instance = GPU naik; jumlah instance = satu-satunya tuas | turunkan jumlah instance per tier (`fast`); atau matikan partikel, sisakan objek | dekoratif → `aria-hidden`; jangan membawa informasi |
| **(e) Teks 3D** | colombel `integral-msdf.png` **198 KB** [T] (atlas MSDF); label material "wireframe/clay/transmission/normals/beauty" di halaman [T] | atlas MSDF ±0,2 MB; teks ekstrusi = 0 byte [D] | setara teks 2D; MSDF = 1 shader | atlas di-cache; di ponsel ganti teks HTML biasa | teks 3D **tidak terbaca** pembaca layar → wajib salinan HTML (heading asli) |
| **(f) Objek pecah/tersusun (explode/assemble)** | colombel (batu → serpih [K]); igloo (`igloo_exploded_color.ktx2` — versi "exploded" [T]); hubtown monolit | 0 byte tambahan (mesh/tekstur sudah ada); kalau serpih = mesh terpisah, byte naik 0 | banyak mesh → draw call naik; solusi: InstancedMesh atau morph target | pra-render 3–6 still, atau lompat langsung ke keadaan utuh | sediakan "lewati"; jangan jadikan satu-satunya jalan ke konten; jangan kaitkan ke scroll tanpa tombol |
| **(g) Kursor → raycast highlight** | hubtown (mouse-reveal [K]); katia (drag [K]); limestud (logo krom ikut kursor [K]); jesper (klik Profile [K]) | ±0 byte; `Raycaster` ±30–60 baris JS [D]; BVH kalau mesh besar | kecil: 1 raycast per `pointermove` | tidak ada hover → **tap/pilih**; sorot di klik, bukan melayang | info hover harus tersedia juga sebagai teks statis (tidak boleh hover-only) |

**Catatan lintas pola.**

- **Ponsel tidak otomatis mematikan 3D.** Bukti: 11/16 situs byte ponselnya ≥90 % desktop, kanvas tetap 1–7 di 390 px (igloo, emotion, ten.375, hubtown) [T]. Satu-satunya yang benar-benar deviasi: oryzo (10.840 → 3.785) dan aircord (371 → 217).
- **Gerbang klik** jadi bagian pengalaman di 3 situs (ivress, emotion, ten.375) [T] — untuk situs portofolio risiko: perekrut yang tidak klik/loader lama tidak melihat apa-apa (hubtown masih loader setelah 8 dtk di headless).
- **A11y paling rapuh** di (b), (e), (f): kamera yang dikendalikan scroll tanpa anchor, teks yang hanya ada di kanvas, dan urutan yang wajib ditonton sampai habis.

---

## 4. Apa yang bisa dibangun dengan skill `threejs-scene` + Three.js 0.188

**Skill.** `threejs-scene` **tidak** ada di profil `nara`; ada di `~/.hermes/profiles/laras/skills/threejs-scene/` dan `~/.hermes/profiles/rupa/skills/threejs-scene/` (saya baca dari salinan laras). Isi: `SKILL.md`, `references/{geometry,lighting,performance,shaders}.md`, `assets/starter/` = `index.html` + 4 JS total **33,3 KB** (`env.js` 9,2 · `kit.js` 5,5 · `main.js` 8,6 · `scene.js` 9,9).

| Bagian skill | Yang sudah ada di starter | Untuk arah kita |
|---|---|---|
| Geometri prosedural | `sweep(profile,path)` (profil disapu, sudut mitred), `lathe([[r,y]…])`, `Kit` → InstancedMesh per bagian, `canvasTex()` (tekstur digambar di kanvas, RNG bermuatan) | kabel (sweep tube), konektor/port (lathe), unit rak/chassis (Kit), label & pelat nama (canvasTex) — **tanpa file model** |
| Cahaya | langit + matahari PBR, PMREM image-based light, fog, 3 preset (pagi/golden/malam) yang bisa dicampur, bayangan 4096 dengan snap texel, ACES tone mapping, GTAO + bloom | rak logam di bawah sinar rendah (kesan mahal), emisi LED port di malam |
| Kamera | vantage bernama (posisi + look-at), `flyTo` yang melengkung & ease, OrbitControls dibatasi, `reduced-motion` → lompat | dolly di sepanjang kabel, terbang ke tiap rak, fokus port |
| Performa | quality tier `high`/`balanced`/`fast` (DPR 2/1,5/1, GTAO on/off, shadow 4096/2048), turun tier otomatis setelah 3 dtk frame lambat, DPR maks 2, tidak render saat diam | satu-satunya jalur membuat 3D aman di ponsel menengah |
| Rekaman | `?record=1` + `window.__recordFrame(t)` → MP4 lewat skill `frame-capture` | membuat **poster/still fallback** tanpa Photoshop |
| Anggaran skill | < 10 ms/frame, < 300 draw call, < 2 juta segitiga (laptop 1440×900) [K: SKILL.md] | pagar saat mockup |

**Yang TIDAK ada di skill (harus ditulis sendiri):** pemuat GLB/GLTF (skill sengaja "no model files"), raycast/hover/klik, teks MSDF, kamera yang diikat scroll (sambung ke ScrollTrigger GSAP 3.15.1 yang **sudah** di-vendor, 17,6 KB gzip [T §11]), fisika, WebGPU (starter WebGLRenderer; three 0.188 punya WebGPURenderer tapi skill tidak memakainya).

**Versi.** Starter mem-pin **three@0.169.0 dari jsDelivr** di `index.html` (`importmap`). Repo sekarang memakai **Three.js 0.188.0** (npm latest dicek 2026-12-29, `registry.npmjs.org/three/latest` → 0.188.0, MIT [T]) dan aturan repo: **tanpa CDN saat runtime** → three perlu di-vendor + di-bundle esbuild seperti ADR-12 dulu (`tools/build-vendor.sh` sekarang hanya GSAP; tambah entry three). Ongkos yang sudah terukur: **tree-shake minimal 134,8 KB gzip** (Scene, PerspectiveCamera, WebGLRenderer, Mesh, BufferGeometry, Line, Points, SphereGeometry, Raycaster) [T §11.1] — OrbitControls/addon menambah [D ±5–15 KB].

**Konsekuensi anggaran repo.** Beranda sekarang ±114 KB transfer [K: ADR-14]. + tiga 135 KB → **±250 KB**, tepat di target G-09 (≤250 KB target, ≤400 KB batas keras; `spec.md`). Artinya: **tidak ada ruang untuk KTX2 5 MB atau GLB 1,9 MB** — hanya **prosedural** yang masuk (0 byte model). Ini cocok dengan pola (c): rak/kabel/paket dibuat dari kode. Semua arah §5 saya batasi prosedural; verifikasi byte di mockup.

**Yang bisa dibangun < 1 hari dengan skill (dugaan [D], setelah three di-vendor):** satu rak 19" prosedural + 10–20 unit (sweep/lathe/Kit) · kabel = tube sweep · paket = InstancedMesh sphere bergerak di sepanjang `CatmullRomCurve3` · label = canvasTex · 3 vantage + flyTo · tier kualitas · poster hasil `?record=1`. Semua bagian itu ada resepnya di skill; yang baru: raycaster (30–60 baris) dan sambungan scroll→kamera.

---

## 5. Lima arah bernama untuk niche "Network & Infrastructure yang bisa koding"

Semua dibatasi **prosedural** (0 byte model), **1 kanvas**, **fallback poster**, **tanpa scroll-jacking**. Perkiraan byte [D] = three tree-shake 134,8 KB + skrip scene 10–30 KB + (tidak ada model) → **±150–220 KB gzip** di atas halaman.

### A. **RAK PINTU KACA** — terang
Satu rak 19" berdiri di ruang putih-abu seperti studio produk; pintu kaca menampilkan baris unit 1U yang tiap unitnya adalah satu proyek (satu unit = satu kartu proyek, label kanvas). Kamera mengorbit saat drag, gulir mendolly naik rak, klik/hover unit → raycast menyorot unit itu dan panel proyek muncul di HTML. Material: logam bubuk (roughness tinggi), kaca pintu (transmission), karet kabel (matte hitam), LED amber kecil (emissive).
**Ditolak:** palet gelap-neon, latar partikel, teks 3D, kubus mengambang tanpa makna, dunia penuh yang harus di-scroll.

### B. **JALUR KABEL** — terang (kertas teknik)
Kabel-kabel dari rak naik ke baki lalu menyeberang ruang; kamera dolly **pertama-orang** menyusuri satu kabel — gulir = perjalanan traceroute, tiap simpul = bab (tentang, keahlian, proyek, kontak), paket = kapsul instanced yang mendahului kamera. Material: sarung kabel glossy, baki logam matte, konektor kuningan; latar putih berkabut. Ide "traceroute" sudah ada di halaman error situs, jadi ini menyambung bahasa visual yang sudah dimiliki.
**Ditolak:** globe dunia, rak statis, shader medan penuh (itu r2-3+), teks 3D.

### C. **CHASSIS DIBONGKAR** — gelap
Satu switch 1U raksasa di ruang gelap; gulir/klik memecahnya: penutup, PCB, baris port, kipas, PSU terpisah ke tempatnya (explode) lalu tersusun lagi (assemble) — tiap langkah disertai satu kalimat tentang cara kerja infra (VLAN, port, uplink). Material: logam anodis gelap, PCB matte, akrilik transparan, cahaya volumetrik dari satu lampu atas; raycast pada port → sorot + detail proyek. Kamera makro mengorbit objek, bukan dunia.
**Ditolak:** dunia terbuka, pemandangan gunung, partikel awan, latar shader penuh, teks 3D (teks lewat MSDF hanya untuk label port, sisanya HTML).

### D. **JARING KAWAT** — gelap
Jaringan antar POP/site (Makassar, Jakarta, Singapura, rumah) sebagai graf 3D: node = titik emissive, edge = garis/kawat bercahaya (material line additive), gulir membangun edge satu per satu sementara paket instanced berjalan di sepanjang edge. Kamera orbit pelan mengelilingi graf; klik node → sorot tetangga (raycast) + panel HTML. Paling dekat ke "topologi", jadi paling dekat juga ke K1 yang sudah dicabut — makanya saya taruh kelima.
**Ditolak:** material PBR solid, model GLB, teks 3D, latar foto, kamera yang dikendalikan kursor (itu K1).

### E. **DENAH ISOMETRIK** — terang (biru-linen)
Diorama ruang server sebuah gedung: kamar, rak, baki kabel, pintu, koridor — semua kotak clay/orthographic, **kamera ortografis isometrik** (bukan perspektif), bergeser pan saat gulir dari ruang ke ruang; hover/klik ruang → raycast sorot + satu cerita pengalaman kerja. Material: matte clay/pastel, garis tipis blueprint; tanpa bayangan mahal.
**Ditolak:** perspektif dramatis, material PBR transmissive, partikel, 3D yang bergerak sendiri tanpa masukan.

| Arah | Palet | Material | Kamera | Objek | Pola §3 | Perkiraan byte [D] |
|---|---|---|---|---|---|---|
| A RAK PINTU KACA | terang (putih-abu, amber) | logam bubuk, kaca, karet | orbit + dolly naik rak | 1 rak 19", 10–20 unit | a, b, g | ±170–210 KB |
| B JALUR KABEL | terang kertas | kabel glossy, baki matte, kuningan | dolly pertama-orang di kabel | kabel + baki + paket | b, d | ±160–200 KB |
| C CHASSIS DIBONGKAR | gelap | logam anodis, PCB, akrilik, volumetrik | makro orbit, explode/assemble | 1 switch 1U | a, e, f, g | ±180–220 KB |
| D JARING KAWAT | gelap | line/kawat additive, node emissive | orbit pelan | graf node+edge | a, d, g | ±150–190 KB |
| E DENAH ISOMETRIK | terang biru-linen | clay matte + garis | ortografis isometrik, pan | diorama ruang server | b, g | ±160–200 KB |

---

## 6. Jujur — risiko, fallback, dan yang jatuh jadi gimmick

### 6.1 GPU & baterai ponsel
- **Byte bukan satu-satunya ongkos; loop rAF adalah ongkos yang tidak terlihat di jaringan.** Semua 17 situs menjalankan render kontinu saat terlihat; 11/16 memuat ≥90 % byte desktop di ponsel [T]. Ponsel kelas menengah dengan 1 scene + GTAO + shadow 4096 = frame time panjang → panas & baterai. Skill `threejs-scene` sudah punya jawabannya (tier, DPR ≤2, tidak render saat diam) — **wajib dipakai**, bukan opsional.
- **Saya tidak bisa mengukur fps/baterai di sini.** SwiftShader di VM100 memberi 1–6 fps untuk semua situs [T] — itu angka CPU rasterizer, bukan bukti tentang perangkat. Klaim "60 fps di ponsel" dari siapa pun harus diuji di perangkat nyata; saya hanya bisa memberi batas atas: anggaran skill (<10 ms/frame, <300 draw call, <2 juta segitiga) [K: SKILL.md].
- **Contoh mahal yang jujur:** `ten.375.studio` 25 MB di ponsel, `igloo.inc` 12 MB di ponsel tanpa pengurangan, `hubtown` 11,7 MB dengan loader >8 dtk di headless [T]; `Cartier` 64 MB di ponsel [K: dappasol].
- **Jalan tengah yang terbukti murah:** prosedural tanpa tekstur besar (`aircord` 371 KB, `katiasmet` 568 KB [T]) — dan ini yang cocok dengan arah §5.

### 6.2 Fallback statis apa
1. **Poster 1 frame** (WebP/AVIF, komposisi sama dengan kamera awal, ≤150 KB [D]) dirender lewat `?record=1` — dipakai saat: WebGL2 tidak ada, `prefers-reduced-motion: reduce`, lebar <768 px, atau `saveData`/koneksi lambat.
2. **Latar CSS** (gradien/token) bila poster gagal — sama seperti fallback r2-3+ sekarang.
3. **Tanpa JS**: tidak ada `<canvas>` di HTML (kanvas dibuat JS) → konten dan tautan tetap utuh (F-06 sekarang tetap terpenuhi).
4. **Tombol "lihat versi 3D"** alih-alih auto-muat di ponsel — ini yang **tidak** dilakukan 15 dari 16 situs [T], dan justru yang paling melindungi G-09/G-10.

### 6.3 Situs yang jatuh jadi gimmick (penilaian [D] dengan alasan terukur)
- **Kriteria:** 3D tidak menjawab pertanyaan pengunjung (siapa/sudah kerja apa/bisa apa), hanya menunda; isi tidak bisa dijangkau tanpa mengikuti animasi; objek dekoratif tanpa hubungan dengan subjek.
- **Paling dekat gimmick di sampel:** `aircord` (pelat cermin memantulkan ruang — indah, isi halaman tidak terkait), `crosswire` (blok pastel untuk perusahaan keamanan — tidak menjelaskan produk), `limestud` (7 konteks WebGL untuk studio brand), `shopify editions` (kanvas belum ada di 8 dtk headless → bagi banyak orang 3D-nya tak pernah terlihat).
- **Bertahan:** ketika objek = subjek (`oryzo` coaster, `landonorris` helm [K], `igloo` dunia es, `ten.375` komik) atau 3D = mekanik (`katia` drag, `messenger` main, `drone` hotspot).
- **Pelajaran K1:** Three.js + Lenis pernah dipilih lalu dicabut (ADR-14) karena berat (138,3 KB gzip three + 24,6 KB Lenis) dan desain gelap-topologi tidak dipilih Sir. Kembali ke Three.js harus membuktikan: 3D menjawab niche (bukan hiasan) dan byte tetap ≤ G-09.

---

## 7. Yang belum pasti & saran cek termurah

1. **Versi three per situs** — hanya messenger (r180) terbaca [T]. Cek: unduh bundel JS utama tiap situs, `grep -o 'REVISION[^,;]*'` (10 menit).
2. **Apakah 3D jalan di ponsel sungguhan** (tier/DPR) — cek: 1 ponsel Android + Chrome remote debugging, buka 3 situs, baca `gl.getParameter(MAX_TEXTURE_SIZE)` & 60 dtk fps.
3. **Apakah scroll benar-benar menggerakkan kamera** — belum diuji (tidak menggulir). Cek: headless scroll 5 × `window.scrollBy(0, 800)`, bandingkan 2 screenshot → kalau berbeda, terbukti [T].
4. **igloo/messenger/shopify 0 canvas** — cek: telusuri shadow DOM (`el.shadowRoot.querySelectorAll('canvas')`) & tunggu 20 dtk lagi; atau lihat `Network` untuk `renderer` di worker.
5. **landonorris byte** — cek: `Network.setBypassServiceWorker(true)` lalu ulang muat.
6. **Gerbang klik** (ivress, emotion, ten.375) — cek: klik "CLICK TO START" lalu hitung ulang byte + canvas.
7. **Ongkos nyata three 0.188 + OrbitControls di repo** — cek: tambah entry esbuild, ukur gzip hasil; bandingkan ke 134,8 KB [T §11] dan ke G-09.

---

## 8. Ringkasan 10 baris untuk direktur

1. Saya mengukur **17 situs 3D-first** (semua baru, 2026-12-29) di Chromium headless 145 — median **5.471 KB** desktop; **7 dari 16 > 7 MB**; tertinggi **27,3 MB** (ten.375) [T].
2. 3D jadi bintang kalau objek = subjek (oryzo, landonorris, igloo), dunia di-scroll (hubtown, ten.375), data menggerakkan objek (eyes.nasa.gov, drone.riotters), atau 3D = mekanik (katia drag, messenger main) [T/K].
3. **three.js menang**: terdeteksi di 11/17, `WebGPURenderer` di 8, R3F 2, **Babylon/Spline 0**; messenger terbaca `r180` [T]; tiga versi lain [K].
4. **Ponsel tidak diringankan**: 11/16 memuat ≥90 % byte desktop di 390 px (igloo 12.088 = 12.088) [T]. Yang murah = prosedural tanpa tekstur: aircord **371 KB**, katia **568 KB** [T].
5. **Lubang pasar:** 0 dari 17 situs memakai metafora infrastruktur literal (rak, kabel, paket) — padahal itu yang paling murah dibangun prosedural dengan skill `threejs-scene` (sweep/lathe/Kit, tanpa GLB) [T/D].
6. **Tiga arah terkuat: (C) CHASSIS DIBONGKAR** (gelap; satu switch 1U di-explode/assemble, raycast port, MSDF label; 1 objek = cerita, ongkos ±180–220 KB gzip [D]) — paling menjawab "infra yang bisa koding" dan paling kuat secara panggung.
7. **(B) JALUR KABEL** (terang kertas; kamera pertama-orang menyusuri kabel, gulir = traceroute, tiap simpul = bab, paket instanced) — paling murah & paling terang, menyambung motif traceroute yang sudah ada di halaman error.
8. **(A) RAK PINTU KACA** (terang studio; rak 19" + 10–20 unit = proyek, orbit + dolly + raycast) — paling mudah dibaca perekrut, paling literal ke niche, satu scene.
9. **Cadangan:** (D) JARING KAWAT dekat ke K1 yang sudah dicabut (risiko mengulang), (E) DENAH ISOMETRIK paling jinak tapi paling "mainan". **Jujur:** risiko utama = GPU/baterai ponsel (belum bisa diukur di sini, SwiftShader) → wajib tier kualitas + poster statis + tombol "lihat versi 3D", bukan auto-muat; dan jangan ulangi K1 (Three 138 KB pernah dibuang, ADR-14).
10. Saran untuk `rupa`: pilih 1 dari A/B/C, bangun **prosedural tanpa GLB**, 1 kanvas, fallback poster dari `?record=1`, ukur ulang gzip (three 0.188 tree-shake 134,8 KB + scene) terhadap G-09 (≤250 KB target, ≤400 KB keras), lalu mockup. Detail pola + angka di §2–§4; data mentah di workspace `t_ee635f59`.
