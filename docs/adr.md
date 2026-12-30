# ADR — Situs Portofolio Muhammad Dasril Asdar

| | |
|---|---|
| Versi | v1.6 — 2026-12-30 (v1.5: 2026-12-28; v1.4: 2026-12-28; v1.3: 2026-12-22; v1.2: 2026-12-22; v1.1: 2026-12-22; v1: 2026-12-22) |
| Penulis | karta (kartu kanban `t_33571316`; amandemen v1.2 `t_20d9b960`; v1.3 `t_985415aa`; v1.4 `t_7ec1c1a6`; v1.5 `t_8077826e`; v1.6 `t_ad1da3b5`) |
| Status | Diterima (semua ADR di bawah), kecuali yang ditandai **Digantikan** / **Usang** |
| Revisi v1.6 | **ADR-15**: desain **r5-3 KALIBER** dipilih Sir 2026-12-30 menggantikan r2-3+ TERANG CAIR+ (menggantikan ADR-14; kandidat yang tidak dipilih: r4 KONSOL SHIFT, r5-2 PETA PELAYARAN) — gelap saja, **0 library JS** (vanilla + rAF + SVG + CSS), tanpa build step; **ADR-12 ditandai usang** (`assets/vendor/`, `tools/build-vendor.sh` dihapus). **Sanitasi P2-4 audit `aaac491`**: 4 baris ADR-02/06 (baris 51, 57, 70, 173) yang cocok gate `docs/desain-r3-sanitasi.md` §2 diganti istilah generik (tunnel VPN mesh). Angka CV tidak disentuh. |
| Revisi v1.5 | **ADR-14**: desain **r2-3+ TERANG CAIR+** dipilih Sir menggantikan K1 (menggantikan ADR-10) — terang saja, satu palet gading + kanvas medan cair teal/amber, 20 interaksi, GSAP trio (Lenis + Three dilepas). ADR-10 ditandai digantikan; ADR-12 dicatat sebagian (daftar library); ADR-13 tidak berubah (tetap 6 kode; aksen traceroute kini 5 hop). Angka CV tidak disentuh. |
| Revisi v1.4 | Empat ADR baru: **ADR-10** K1 KONSTELASI HOP dipilih menggantikan P1/P4 dua-mode (menggantikan ADR-09, mode gelap saja, toggle dilepas); **ADR-11** pencabutan batasan lama (Sir, 24 Des 2026); **ADR-12** vendor library GSAP/Lenis/Three + build step esbuild (menggantikan ADR-08, sebagian ADR-07); **ADR-13** halaman error via nginx `error_page` + batas Cloudflare Free. Semua **Diterima**, tanggal 2026-12-28 (rentang kartu 28–29 Des 2026). Angka CV tidak disentuh. |
| Revisi v1.3 | Dua mode terang/gelap jadi keputusan desain final (keputusan Sir 2026-12-22: terang = P1 Editorial Ivory, gelap = P4 Charcoal Ivory). **ADR-09** ditambahkan: satu set token semantik dengan dua palet + satu toggle + skrip pra-paint, bukan dua situs/CSS terpisah. ADR-01 dan ADR-03 diberi catatan silang; ADR-07 diberi catatan P5 (13 animasi yang sama, jalan di dua mode), ADR-08 tidak berubah. Rujukan implementasi pindah dari P4 ke `mockup/premium-5.html`. **Angka CV dan arah visual tidak disentuh.** |
| Revisi v1.2 | Animasi jadi fitur (keputusan Sir 2026-12-22, desain mewah dengan beragam animasi): **ADR-07** (animasi tanpa library — JS vanilla) dan **ADR-08** (tetap statis tanpa framework meski beranimasi) ditambahkan. ADR-01 opsi 1, keputusan, dan alasan diperbarui: JS bukan lagi "minimal" saja, tapi mesin animasi progressive enhancement. Angka CV dan keputusan visual tidak disentuh. |
| Revisi v1.1 | Nilai IP publik rumah dihapus dari dokumen publik (repo ini publik; IP juga dinamis — dua pengukuran ±7 menit terpisah menghasilkan nilai berbeda). Jumlah repo dikoreksi: `gh repo list LIinz27 --limit 100` → **14 publik** (13 non-fork + 1 fork) dan **8 privat**, total 22. |

Format tiap ADR: **Konteks → Opsi → Keputusan → Alasan → Alternatif yang ditolak**. Keputusan visual (warna, tipografi, layout) sengaja tidak ada di sini; itu `design.md`.

---

## ADR-01: Situs statis HTML/CSS vs framework

**Status:** Diterima.

**Konteks.** Isinya 6 halaman teks (beranda, CV, proyek × 2 bahasa), tanpa data pengguna, tanpa state, diubah beberapa kali setahun oleh satu orang. Harus tetap terbaca 6 bulan ke depan tanpa disentuh, cepat dibuka dari HP perekrut, dan bisa diaudit dengan `grep`/`curl`.

**Opsi.**
1. HTML tulisan tangan + satu file CSS (token semantik dua mode, ADR-09) + satu file JS vanilla (mesin animasi progressive enhancement, ADR-07; toggle tema, ADR-09; tutup menu di HP).
2. Astro / Eleventy (static site generator).
3. React + Vite (seperti repo lama `Portofolio`).
4. Next.js.

**Keputusan.** Opsi 1: HTML statis + CSS + JS vanilla, tanpa framework JS. File keluaran = file sumber; tidak ada build step wajib. JS hanya lapisan: konten terbaca utuh tanpa JS (F-06, G-03, G-13). *Catatan v1.4: build step untuk mem-bundle library vendor diatur ADR-12 (hasil build ikut repo; runtime tetap statis tanpa Node).*

**Alasan.**
- Paling sedikit bagian yang bisa rusak: tanpa `node_modules`, tanpa lockfile yang basi, tanpa hydration.
- Bisa diverifikasi langsung: `curl`, `grep`, dan hitungan elemen bekerja pada file yang dikirim, bukan pada hasil build.
- Cepat di HP perekrut secara desain (G-09 ≤ 250 KB, G-10 Lighthouse ≥ 95).
- Animasi yang diminta Sir (v1.2) tidak mengubah keputusan ini: mesin animasi tetap satu file JS vanilla (IntersectionObserver + rAF + matchMedia), tanpa build step dan tanpa dependensi (ADR-07, ADR-08).
- Mode terang/gelap (v1.3) juga tidak: palet kedua = beberapa baris nilai token di CSS yang sama, toggle + skrip pra-paint menyatu di `site.js` / `<head>` (ADR-09).
- Bilingual dua halaman per bahasa (ADR-03) adalah pekerjaan menyalin teks, yang tetap bisa dijaga gerbang paritas tanpa generator.

**Alternatif yang ditolak.**
- **Astro/Eleventy:** menambah toolchain dan dependensi untuk menghemat penulisan ulang HTML. Pemicu meninjau ulang: drift bahasa ditemukan 2× di audit (backlog spec §6).
- **React + Vite:** halaman tanpa state tidak butuh SPA. Bukti: repo lama `Portofolio` (Create React App, React 19) berhenti dirawat sejak commit `ce0af92` 2025-06-27.
- **Next.js:** membawa model server/render yang tidak dipakai; melanggar non-goal "tanpa backend/server aplikasi".

---

## ADR-02: Hosting homelab VM app + Cloudflare Tunnel vs port forward vs Vercel/GitHub Pages

**Status:** Diterima.

**Konteks.** VM app (Ubuntu 24.04.3 LTS, Docker aktif) milik Sir. Saat dicek 2026-12-22: tidak ada listener di port 80/443, `cloudflared` belum terpasang. Koneksi internet rumah memakai IP publik dinamis — terukur 2026-12-22 dari VM app dan VM otak, nilainya sengaja tidak dicatat di dokumen publik ini dan berubah antar pengukuran (dua pembacaan ±7 menit terpisah, oktet terakhir berbeda); status CGNAT tidak diverifikasi. Membuka port ke rumah adalah risiko tersendiri. Domain menyusul. Membuat situs ini hidup di homelab sekaligus **membuktikan** niche "network & infra". Catatan desain sebelumnya (2026-12-21): tunnel publik dari penyedia VPN mesh (mode Funnel) + domain sendiri menghasilkan sertifikat TLS yang tidak cocok.

**Opsi.**
1. Homelab VM app di belakang **Cloudflare Tunnel** (`cloudflared`, outbound saja).
2. Port forward router → VM app:80/443.
3. Vercel / GitHub Pages.
4. Tunnel publik dari penyedia VPN mesh (mode Funnel) + domain sendiri.

**Keputusan.** Opsi 1. Situs disajikan web server statis di VM app (nginx/caddy, diputuskan di kartu deploy), diakses lewat Cloudflare Tunnel ke domain.

**Alasan.**
- Tidak ada port yang dibuka di router: `cloudflared` membuat koneksi keluar, jadi tidak ada listener publik dari rumah.
- TLS dan cache ditangani Cloudflare; domain bisa menyusul tanpa mengubah arsitektur.
- Situs ini jadi bukti langsung kemampuan infra (pembaca bisa melihat catatan homelab di proyek).
- Port 80/443 masih kosong di VM app, jadi tidak bentrok dengan stack media yang sudah jalan (diverifikasi `ss -ltnp`).

**Alternatif yang ditolak.**
- **Port forward:** mengekspos VM app ke internet, bergantung pada IP dinamis, dan memindahkan beban TLS/keamanan ke rumah. Ditambah lagi stack media lain berbagi host yang sama.
- **Vercel/GitHub Pages:** gratis dan andal, tapi tidak menunjukkan kemampuan infra dan memakai pihak ketiga untuk hal yang bisa dikerjakan sendiri. Juga bertentangan dengan niat memakai homelab. (Mirror ke Cloudflare Pages tetap di backlog sebagai jaring pengaman dengan pemicu "homelab mati > 24 jam dua kali dalam 30 hari".)
- **Tunnel publik dari penyedia VPN mesh (mode Funnel) + domain sendiri:** sertifikat TLS tidak cocok untuk domain kustom (catatan 2026-12-21).

**Risiko yang diterima.** Situs mati kalau listrik/internet rumah mati. Mitigasi: `cloudflared` sebagai systemd service (`enable`), halaman statis kecil sehingga cepat pulih, dan mirror di backlog dengan pemicu uptime.

---

## ADR-03: Bilingual — dua halaman statis per bahasa vs toggle JS

**Status:** Diterima.

**Konteks.** Isi harus tersedia ID dan EN, default ID. Pembaca bisa datang dari CV berbahasa Indonesia atau lamaran berbahasa Inggris. Situs tanpa backend, tanpa framework (ADR-01).

**Opsi.**
1. Dua halaman statis per bahasa: `/` (ID) dan `/en/` (EN), pemilih bahasa berupa tautan.
2. Toggle JS: satu halaman, dua kamus teks, `data-i18n`.
3. Subdomain (`en.domain.tld`) atau parameter `?lang=en`.

**Keputusan.** Opsi 1.

**Alasan.**
- Setiap bahasa punya URL sendiri yang bisa dibagikan/di-bookmark dan diindeks mesin pencari (`hreflang`).
- Tetap berfungsi penuh tanpa JS (G-03), tidak ada kedipan bahasa salah.
- Tidak ada dependensi i18n.
- Penerjemahan jadi pekerjaan penulisan ulang yang bisa diaudit baris per baris.

**Alternatif yang ditolak.**
- **Toggle JS:** butuh JS untuk membaca bahasa kedua, URL tidak menunjuk bahasa, dan isi EN tidak terindeks.
- **Subdomain:** satu domain saja belum ada; menambah subdomain memperumit TLS dan deploy.
- **Parameter `?lang=en`:** konten EN tetap tidak terindeks terpisah dan bergantung pada JS atau server yang membaca query.

**Konsekuensi.** HTML ID dan EN duplikat. Dijaga G-01 (paritas: selisih section/tautan/kartu = 0). Kalau drift muncul 2× di audit, ditinjau ulang ke generator (backlog). Catatan v1.3: mode terang/gelap **bukan** bahasa — itu satu toggle + `localStorage` di satu halaman (ADR-09); dua halaman per bahasa tetap berlaku.

---

## ADR-04: Menampilkan proyek GitHub — kurasi manual vs API

**Status:** Diterima.

**Konteks.** Akun `LIinz27` punya 14 repo publik (13 non-fork + 1 fork) dan 8 privat — total 22 per `gh repo list LIinz27 --limit 100`, dicek 2026-12-22. Tidak semua repo publik layak tampil: ada fork orang lain, repo dengan NIM di nama, template CRA kosong, dan repo yang URL-nya memuat merek pihak lain. Perekrut akan mengklik tautan yang dipasang.

**Opsi.**
1. Kurasi manual: daftar proyek ditulis di HTML dengan tautan ke repo publik tertentu.
2. GitHub REST API saat runtime (fetch dari browser).
3. GitHub API saat build + cache JSON.
4. Widget pihak ketiga (mis. github-readme-stats).

**Keputusan.** Opsi 1.

**Alasan.**
- Zero request eksternal saat load (G-02, non-goal analytics/pihak ketiga).
- Tidak bergantung pada rate limit API tanpa token (60 request/jam) yang bisa membuat bagian proyek kosong saat perekrut membuka.
- Deskripsi bisa ditulis dua bahasa dan disesuaikan konteks lamaran, bukan hanya deskripsi repo.
- Bisa menyembunyikan repo yang tidak layak tanpa mengubah pengaturan GitHub.

**Alternatif yang ditolak.**
- **API runtime:** rate limit, bocor ke pihak ketiga, dan bagian kosong kalau gagal.
- **API build-time:** butuh token di environment build dan pipeline tambahan; manfaatnya hanya otomatis saat repo baru ditambah, padahal proyek berubah beberapa kali setahun.
- **Widget pihak ketiga:** request eksternal + tidak bisa dikurasi.

**Konsekuensi.** Daftar harus dirawat manual. Dijaga G-07: setiap tautan diuji `curl` → 200, dan status repo dicek publik saat audit. Repo privat tidak ditautkan; dokumen publik ini tidak menyebut namanya.

---

## ADR-05: Sumber CV — PDF statis vs halaman HTML

**Status:** Diterima.

**Konteks.** CV final ada sebagai `.md`, `.html`, dan `.pdf` 1 halaman A4 (68.819 byte per 2026-12-03) di vault, status draf, satu bahasa Indonesia. Perekrut sering meminta berkas untuk ATS, tapi membuka PDF di HP juga sering merepotkan dan isinya tidak terindeks.

**Opsi.**
1. Hanya menautkan PDF yang ada.
2. Halaman HTML CV di situs, tanpa PDF.
3. Keduanya: halaman HTML sebagai tampilan utama + tautan PDF untuk diunduh.
4. Embed Google Docs.

**Keputusan.** Opsi 3.

**Alasan.**
- HTML terbaca langsung di HP, bisa dicari mesin pencari, dan bisa punya pasangan EN.
- PDF tetap disediakan karena banyak alur lamaran/ATS meminta berkas.
- Satu sumber teks (CV `.md` di vault) → tidak mengarang angka baru; G-08 membandingkan setiap angka di halaman CV dengan sumbernya.
- PDF tidak diregenerasi di proyek ini: file yang ada disalin apa adanya, jadi tidak ada risiko format cetak rusak.

**Alternatif yang ditolak.**
- **PDF saja:** tidak bilingual, tidak terindeks, satu klik ekstra untuk setiap pembaca.
- **HTML saja:** perekrut yang butuh berkas tidak punya berkas.
- **Google Docs embed:** request pihak ketiga, bergantung pada akun, tidak bisa ditata.

**Konsekuensi.** Halaman CV HTML dan PDF bisa berbeda isi kalau CV diubah. Aturan: setiap kali CV diperbarui, halaman CV diperbarui di commit yang sama; G-08 gagal kalau tidak.

---

## ADR-06: Alamat publik menunggu domain tetap

**Status:** Diterima (bergantung pada keputusan Sir soal domain).

**Konteks.** Cloudflare Tunnel bernama butuh zone/domain di Cloudflare. Belum ada domain (2026-12-22).

**Opsi.**
1. Quick tunnel (`*.trycloudflare.com`) sekarang, pindah nanti.
2. Beli/daftar domain dulu, baru deploy publik.
3. Deploy tanpa domain via IP lokal saja (hanya untuk uji internal).

**Keputusan.** Opsi 3 untuk uji internal (VM app diakses dari LAN dan VPN mesh internal), lalu Opsi 2 untuk publik. Situs tidak dicantumkan di lamaran sebelum domain tetap aktif.

**Alasan.**
- URL `trycloudflare` bersifat sementara dan tidak layak dicetak di CV atau lamaran.
- IP lokal tidak bisa diakses perekrut, cukup untuk verifikasi internal.

**Alternatif yang ditolak.** Opsi 1: sia-sia karena alamatnya akan diganti; layar perekrut tidak boleh menampilkan URL acak yang mati nanti.

---

## ADR-07: Animasi tanpa library (JS vanilla) vs library animasi

**Status:** Diterima (2026-12-22, revisi v1.2) — **digantikan ADR-11 & ADR-12 (2026-12-28)**.

**Konteks.** Sir menolak 3 varian desain v1 ("terlalu template") dan meminta desain mewah dengan beragam animasi (2026-12-22). `design.md` v2 §4 menetapkan matriks 14 animasi (A1–A14): hero staggered reveal, stroke-draw diagram topologi, scroll reveal, garis aturan menggambar, counter angka, parallax halus, tilt kartu proyek, underline tautan, marquee pita stack, progress bar baca, spotlight kursor, jam WITA, segel berputar, drift glow. Varian P4 (pilihan Sir di v1.2) memakai 13 di antaranya (A1–A12 + A14); P5 (pilihan Sir di v1.3, dua mode) memakai 13 yang sama dan menjalankannya identik di dua mode. Batas yang tetap berlaku: nol request ke domain luar saat muat (F-08, G-02), konten terbaca tanpa JS (F-06, G-03, G-13), `prefers-reduced-motion` wajib (G-14), berat beranda dijaga (G-09; baseline mockup P4 = 132.071 B, P5 = 136.312 B).

**Opsi.**
1. CSS + JS vanilla, satu file: `IntersectionObserver` + `requestAnimationFrame` + `matchMedia('(prefers-reduced-motion: reduce)')` — seperti `ENGINE_JS` di mockup v2.
2. Library animasi (GSAP, AOS, Lottie), di-vendor atau lewat CDN.
3. Video hero autoplay (MP4/WebM) untuk gerak utama.

**Keputusan.** Opsi 1: mesin animasi = satu file `assets/js/site.js` vanilla, tanpa library pihak ketiga.

**Alasan.**
- Semua animasi di matriks §4 bisa ditulis dengan primitif bawaan browser: transisi/animasi CSS + `IntersectionObserver` (trigger saat masuk viewport) + `rAF` (counter, parallax, progress bar, spotlight) + `matchMedia` (reduced-motion). Tidak ada yang butuh timeline kompleks atau fisika.
- G-02 (nol request pihak ketiga) tetap terjaga tanpa perlu mem-vendor library — vendoring menambah file yang ikut dihitung G-09 dan harus dirawat.
- Satu tempat mematikan gerak: blok `@media (prefers-reduced-motion: reduce)` di CSS + guard `matchMedia` di JS → G-14 bisa diuji dengan satu skrip.
- Tidak ada lockfile/versi library yang basi di proyek satu orang yang jarang disentuh — alasan yang sama dengan ADR-01.

**Alternatif yang ditolak.**
- **GSAP:** timeline dan plugin jauh di luar kebutuhan; CDN melanggar G-02, vendoring menambah file + lisensi yang harus dicek.
- **AOS:** animasinya satu pola fade/slide; matriks butuh stroke-draw, counter, tilt, marquee yang tetap harus ditulis sendiri, sementara CSS-nya juga harus di-vendor.
- **Lottie:** butuh file JSON + player untuk animasi vektor yang sudah bisa dikerjakan SVG + CSS (`stroke-dashoffset`); dua artefak tambahan tanpa manfaat.
- **Video hero autoplay:** rekaman mockup 720p 16–17 dtk = 1,29–1,40 MB per file (`design.md` v2 §6.4) — melipatgandakan G-09, teks di dalamnya tidak terbaca mesin pencari, dan reduced-motion tidak bisa dipenuhi tanpa kontrol tambahan. Tetap non-goal (spec §3).

**Konsekuensi.** Mesin animasi ikut diuji: G-13 (tanpa JS) dan G-14 (reduced-motion). Animasi baru wajib masuk matriks `design.md` §4 dan lulus G-13/G-14 sebelum di-commit. Batasnya jelas: bila nanti ada animasi yang benar-benar butuh timeline berurutan kompleks lintas elemen, ADR ini ditinjau ulang lebih dulu — bukan langsung pasang library.

---

## ADR-08: Tetap statis tanpa framework meski beranimasi

**Status:** Diterima (2026-12-22, revisi v1.2) — **digantikan ADR-12 (2026-12-28)**.

**Konteks.** Animasi biasanya jadi alasan memakai framework (React + Framer Motion, Vue, atau Astro + islands) agar state animasi terkelola. Situs ini tetap 6 halaman teks (ADR-01, ADR-03) dengan keputusan visual P4 · Charcoal Ivory (`design.md` v2) dan 13 animasi (ADR-07). Pertanyaannya: apakah animasi mengubah keputusan "statis tanpa framework"?

**Opsi.**
1. Tetap statis: HTML + CSS + satu file JS vanilla (tanpa framework, tanpa build step wajib).
2. React + Vite (+ Framer Motion), seperti repo lama `Portofolio`.
3. Astro (SSG) + island animasi.
4. Tetap statis, tapi tambah build step (esbuild) untuk mem-bundle `site.js`.

**Keputusan.** Opsi 1: tetap statis, tanpa framework dan tanpa build step. Satu-satunya tambahan dari v1.1: file `assets/js/site.js` (ADR-07).

**Alasan.**
- Animasi di matriks §4 tidak punya state data: pemicunya posisi scroll, pointer, atau waktu — semuanya DOM-local. Tidak ada alasan menambah model komponen + hydration untuk itu.
- Keluaran tetap sama dengan sumber → bisa diaudit `grep`/`curl` pada file yang dikirim (alasan ADR-01 tetap berlaku).
- Kegagalan JS terbatas: tanpa JS halaman tetap utuh (F-06, G-03, G-13). Pada situs ber-framework, hydration yang gagal bisa membuat isi ikut kosong.
- Nol dependensi build → tidak ada `node_modules`, lockfile, atau pipeline yang basi.

**Alternatif yang ditolak.**
- **React + Vite:** halaman tanpa state; animasi DOM-local tidak butuh Framer Motion. Bukti penolakan sama dengan ADR-01 (repo lama `Portofolio` berbasis Create React App berhenti dirawat sejak 2025-06-27).
- **Astro + island:** toolchain + dependensi untuk menghemat penulisan HTML; pemicu tinjau ulang tetap backlog spec §6 (drift bahasa 2× di audit), bukan animasi.
- **Build step (esbuild) untuk `site.js`:** satu file JS tanpa dependensi tidak perlu bundler; menambah langkah build berarti file sumber ≠ file yang dikirim.

**Konsekuensi.** `site.js` sekarang bagian dari kode yang dirawat: wajib lolos G-13/G-14 dan tidak boleh menambah request luar (G-02). Batas ukuran tetap G-09. Bila pemicu backlog "generator konten" atau "drift bahasa 2×" terpenuhi, ADR ini dan ADR-01 ditinjau ulang bersama — bukan otomatis pindah framework.

## ADR-09: Dua mode dengan token semantik + toggle, bukan dua situs terpisah

**Status:** Diterima (2026-12-22, revisi v1.3) — **digantikan ADR-10 (2026-12-28)**.

**Konteks.** Keputusan Sir 2026-12-22 (setelah melihat rekaman scroll P1): situs final memakai **dua mode dari satu desain** — mode terang = palet P1 Editorial Ivory (`#F3EFE6` / `#191612` / `#8E4F22`), mode gelap = palet P4 Charcoal Ivory (`#0C0B09` / `#F3EDE1` / `#DCA96E`). Struktur, grid, tipografi, dan 13 animasi diambil dari P4 (ADR-07, ADR-08). Mockup rujukan: `docs/mockup/premium-5.html` (136.312 B) + `docs/mockup/build_p5.py`; keputusan visual: `design.md` §1.3, §2.1, §6.1b. Batas yang tetap berlaku: 6 halaman statis (ADR-01, ADR-03), nol request ke domain luar (F-08, G-02), konten terbaca tanpa JS (F-06, G-03, G-13), `prefers-reduced-motion` wajib (G-14), berat beranda dijaga (G-09).

**Opsi.**
1. Satu set token semantik dengan dua palet (nilai token berganti lewat `data-theme` di `<html>`) + satu tombol toggle + skrip kecil sebelum paint; default ikut `prefers-color-scheme`.
2. Dua situs terpisah / dua CSS terpisah (`site-light.css`, `site-dark.css`) yang dipilih lewat path, subdomain, atau halaman kedua.
3. Hanya `@media (prefers-color-scheme)` tanpa toggle — mode ikut OS, pengguna tidak bisa memilih.
4. Toggle dengan dua set aturan komponen per mode (`.dark .card { … }`) tanpa token semantik.
5. Hanya satu mode (keputusan v1.2: P4 saja).

**Keputusan.** Opsi 1.

**Alasan.**
- Satu sumber tata letak: struktur, grid, tipografi, dan 13 animasi tidak digandakan, jadi tidak ada dua versi yang bisa menyimpang. Yang berganti hanya nilai token warna.
- Satu CSS untuk dua mode: tidak ada request tambahan, tidak ada flash CSS yang salah (G-02 tetap 0, G-09 tidak bertambah karena palet kedua hanya beberapa baris variabel).
- Tanpa JS mode tetap benar: salinan blok gelap yang sama di `@media (prefers-color-scheme: dark)` untuk `:root:not([data-theme])` — tanpa itu pengguna mode gelap yang JS-nya mati akan melihat latar terang (gagal F-14 dan G-13).
- Pilihan pengguna diingat di `localStorage` dan menang atas preferensi OS; skrip inline di `<head>` memasang `data-theme` sebelum isi dicat → tidak ada kilatan warna salah saat muat (diukur: `themeAtBodyCreated=dark`).
- `prefers-color-scheme` sudah tersedia tanpa biaya: tidak perlu mendeteksi perangkat atau menyimpan preferensi di server.
- Kontras terukur di dua mode tanpa ambang diturunkan: teks terendah 4.85:1 (terang) / 6.94:1 (gelap); elemen grafis terendah 4.51:1 / 4.91:1 (`--stroke` di `--surface`).

**Alternatif yang ditolak.**
- **Dua situs / dua CSS terpisah:** dua sumber kebenaran untuk satu isi; setiap perubahan tata letak harus ditulis dua kali dan bisa menyimpang. Golongan yang sama dengan alasan ADR-03 menolak kamus i18n (isi digandakan, diaudit dua kali). Untuk bahasa dua halaman tetap masuk akal karena tiap bahasa punya URL sendiri yang diindeks (`hreflang`); untuk mode, URL yang berbeda justru merugikan — tautan yang dibagikan akan membawa mode pengirim, bukan preferensi pembaca.
- **Hanya `@media` tanpa toggle:** menghormati OS tetapi pengguna tidak bisa memilih; pembaca yang OS-nya terang tidak bisa melihat mode gelap sama sekali (dan sebaliknya). Keputusan Sir eksplisit: satu tombol toggle.
- **Toggle tanpa token semantik (aturan per mode):** setiap komponen butuh dua deklarasi; warna baru (glow, grain, stroke) mudah terlupa di satu mode → G-15 gagal per elemen, bukan per token. Token semantik membuat pemeriksaan cukup di tingkat token + pengukuran akhir di DOM.
- **Satu mode saja (P4):** keputusan v1.2 sudah digantikan Sir 2026-12-22.

**Konsekuensi.**
- Token semantik jadi kontrak: komponen tidak boleh memuat hex khusus mode; warna baru wajib jadi token dengan nilai di dua palet (`design.md` §2.1).
- Dua salinan palet gelap (`[data-theme="dark"]` dan blok `@media`) harus identik; dibangkitkan dari satu sumber (`build_p5.py`) atau diuji G-15 (0 beda nilai).
- Satu kunci `localStorage` saja (mockup: `premium-theme`), nilai `light`/`dark`, tanpa cookie, tanpa pengiriman ke server. Storage yang diblokir tidak boleh membuat halaman gagal (skrip dibungkus `try/catch`; jatuh ke `prefers-color-scheme`).
- Toggle adalah tombol 44×44 px dengan `aria-pressed`; tanpa JS tombol disembunyikan karena tidak bisa bekerja (F-14).
- `color-scheme` diikutkan supaya scrollbar dan kontrol bawaan browser mengikuti mode.
- `--stroke` jadi token terpisah dari `--rule`/`--rule-2`: garis informasional (stroke diagram, underline tautan, border kontrol) wajib ≥ 3:1, garis dekoratif boleh lebih rendah. Tanpa pemisahan ini, stroke `.topo` dan border kontrol gagal 3:1 di dua mode.
- Mode tidak menggandakan bahasa: bahasa tetap dua halaman per bahasa (ADR-03); toggle tema hanya mengganti nilai token.
- Diuji G-15 (kontras dua mode), G-13 (tanpa JS — termasuk mode `@media`), G-14 (reduced-motion — termasuk transisi ganti mode 180 ms). Bila menambah mode ketiga (mis. kontras tinggi), ADR ini ditinjau ulang lebih dulu (non-goal spec §3).

---

## ADR-10: Desain K1 KONSTELASI HOP dipilih — menggantikan P1/P4 dua-mode

**Status:** Diterima (2026-12-28) — **digantikan ADR-14 (2026-12-28)**.

**Konteks.** Sir meminta situs lebih *interaktif* (24 Des 2026) dan mencabut batasan lama (ADR-11). Riset `docs/riset-interaktif.md` v2 (`t_8b1dcb17`) dan tiga kandidat + mockup `docs/desain-interaktif.md` (`t_c1efbac8`, commit `20360b5`) dibuat; masing-masing kandidat punya desain semua halaman dan halaman error. Konteks yang berlaku saat itu: situs v1.3 dua mode (terang P1 / gelap P4, toggle, ADR-09). Sir memilih **Kandidat 1 KONSTELASI HOP** (28 Des 2026); implementasi `t_e761c8c2` commit `83597c0` + `2afd13c`.

**Opsi.**
1. **K1 KONSTELASI HOP** — gelap (P4 Charcoal Ivory), topologi 3D di kanvas WebGL, kursor mengarahkan kamera, gulir = pin 140% + hop 1→6, GSAP + ScrollTrigger + SplitText + Lenis + Three.js.
2. K2 TEROWONGAN PAKET — terang (P1), cerita gulir 5 bab, scrub horizontal, foto profil; GSAP 50,1 KB gzip.
3. K3 MEJA OPERATOR — terang (P1) + permukaan mesin, patch panel 6 port, drag kabel → drawer, audio WebAudio; GSAP core + ScrollTrigger.
4. P5 dua mode (status quo v1.3): terang P1 / gelap P4 dengan toggle.

**Keputusan.** Opsi 1: **K1 KONSTELASI HOP**, mode gelap saja. Toggle terang/gelap, `data-theme`, skrip pra-paint, dan `localStorage` **dilepas**; F-14 dicabut, F-15 ditambahkan (`spec.md` v1.4). ADR-09 digantikan.

**Alasan.**
- Kesimpulan Sir: K1 yang dipilih dari tiga kandidat yang dinilai dengan mockup, PNG, dan angka terukur (`desain-interaktif.md` §1, §7). Alasan penolakan K2/K3 oleh Sir **tidak dicatat** di dokumen; yang ada adalah risiko terukurnya (lihat Alternatif ditolak).
- Topologi = inti identitas "teknisi jaringan yang juga menulis kode" (alasan arah K1, `desain-interaktif.md` §2).
- K1 tidak membutuhkan foto (media utamanya topologi 3D); satu palet (P4) yang sudah terbukti lolos kontras di v1.3 (teks terendah 6,94:1 di mode gelap, `design.md` v2 §6.1b) — pengukuran ulang di K1 menunggu audit `t_8f0b0aec`.
- Mockup K1 149,9 KB (77,3 KB gzip) tanpa foto; dengan library di-vendor + bundle (ADR-12) total JS ±200 KB gzip, dibanding 477,5 KB gzip lewat CDN.

**Alternatif yang ditolak.**
- **K2 TEROWONGAN PAKET:** pin + scrub gulir menyita dua layar; butuh foto profil tayang; 49 KB JS library (tanpa WebGL) — risiko tercatat di `desain-interaktif.md` §1. Tidak dipilih Sir.
- **K3 MEJA OPERATOR:** banyak kontrol → permukaan a11y lebih besar; drag kabel butuh pointer (harus disediakan jalur klik/keyboard); audio butuh opt-in. Tidak dipilih Sir.
- **P5 dua mode (status quo):** dipertahankan berarti memelihara dua palet + toggle + skrip pra-paint + G-15 dua mode untuk desain yang tidak lagi dipakai; K1 hanya gelap. Digantikan.

**Konsekuensi.**
- Satu palet token P4; `color-scheme: dark`; tidak ada state yang dipersist (`spec.md` §4).
- G-15 disederhanakan jadi kontras satu mode gelap; F-14 dicabut; non-goal "toggle terang/gelap" dan "mode tambahan" dikunci ulang (`spec.md` §3).
- Penambahan mode terang di kemudian hari = ADR baru, bukan tambahan diam-diam.
- Dokumen `design.md` naik ke v3 (KONSTELASI HOP); detail desain lengkap di `desain-interaktif.md` §2.

---

## ADR-11: Pencabutan batasan lama (0 request eksternal, tanpa library/CDN, ≤100 KB, tanpa foto)

**Status:** Diterima (keputusan Sir 24 Des 2026; dicatat 2026-12-28).

**Konteks.** Batasan v1–v1.3: nol request ke domain luar saat muat (F-08, G-02), tanpa library/CDN (ADR-07), beranda ≤100 KB dan tanpa build step (ADR-08, G-09), tanpa foto (`spec.md` §3). Sir 24 Des 2026 meminta situs dibuat lebih interaktif dan **mencabut** batasan itu — tercatat di kartu riset `t_8b1dcb17` ("BATASAN LAMA SUDAH DILEPAS ATAS PERINTAH SIR (24 Des 2026)") dan kartu desain `t_c1efbac8`; catatan "dicabut" ditulis juga di `riset-interaktif.md` v2.

**Opsi.**
1. Cabut semua batasan lama; ongkos/berat dilaporkan sebagai informasi, bukan larangan; realitas teknis (hosting statis VM app + Cloudflare Tunnel) tetap.
2. Tetap memakai batasan lama (tanpa library, ≤100 KB) untuk desain baru.
3. Cabut tanpa batas sama sekali (tanpa target berat/reduced-motion sama sekali).

**Keputusan.** Opsi 1. Klausul lama → **"tidak wajib"** dengan tanggal & pelaku: 0 request eksternal, tanpa library, tanpa CDN, beranda ≤100 KB, tanpa foto — **dicabut Sir, 24 Des 2026**. Build step boleh. `spec.md` v1.4 §2 memuat tabel klausul, tanggal, pelaku, dan apa yang tetap dilakukan implementasi.

**Alasan.**
- Permintaan Sir: situs lebih interaktif; library animasi, kanvas/WebGL, dan font eksternal tidak lagi disaring.
- Ongkos byte jadi bahan keputusan (dilaporkan), bukan gerbang mutlak; target berat (G-09 ≤ 250 KB, batas keras 400 KB) tetap dicatat sebagai target supaya tetap bisa dipantau.
- Mengubah "tidak wajib" ≠ "dilarang memakainya": implementasi K1 tetap memilih hal yang lebih aman (vendor lokal, 0 CDN saat runtime, fallback reduced-motion) — itu keputusan implementasi, bukan kewajiban warisan.

**Alternatif yang ditolak.**
- **Tetap batasan lama:** menutup jalan 3D/GSAP yang justru diminta Sir; cabut justru pemicunya.
- **Cabut tanpa target:** situs bisa membengkak tanpa batas; G-09 dan G-13/G-14 tetap dipertahankan sebagai target/gerbang mutu.

**Konsekuensi.**
- ADR-07 (animasi tanpa library) dan ADR-08 (tanpa build step) **digantikan** oleh ADR-12; F-08 diganti maknanya menjadi "aset lokal" (implementasi K1 tetap 0 CDN runtime), non-goal "library animasi pihak ketiga" dicabut.
- Klausul "wajib `prefers-reduced-motion`" yang disebut dalam daftar kartu `t_8b1dcb17` ikut dicabut; implementasi K1 tetap memasangnya (F-06, G-14) — dicatat sebagai pilihan implementasi.
- Setiap dokumen lama yang mengutip batasan lama tetap berlaku sebagai sejarah; rujukan aktif = `spec.md` v1.4.

---

## ADR-12: Library vendor (GSAP, Lenis, Three.js) + build step esbuild

**Status:** **Usang (2026-12-30, ADR-15).** Diterima 2026-12-28; dicatat sebagian ADR-14 (Lenis 1.3.32 + Three.js 0.188.0 dilepas, GSAP trio + esbuild tetap). Sejak KALIBER live (`5a8eec0`) **tidak ada library JS sama sekali**: `assets/vendor/`, `tools/build-vendor.sh`, dan build step esbuild dihapus — tidak ada yang di-vendor, tidak ada yang di-bundle. Catatan ini dipertahankan sebagai sejarah.

**Konteks.** K1 butuh timeline/scroll (GSAP ScrollTrigger + SplitText), smooth scroll (Lenis), dan kanvas 3D (Three.js). Mockup memakai CDN jsDelivr: Three.js 0.188.0 di sana 420,4 KB gzip (modul penuh), tree-shake ±134,8 KB. Situs di-host statis di VM app di belakang Cloudflare Tunnel; `desain-interaktif.md` §9.2/§10 menyarankan vendor + bundle untuk produksi. Batasan lama sudah dicabut (ADR-11).

**Opsi.**
1. CDN runtime (jsDelivr) seperti mockup — versi dipin di URL.
2. Vendor file dari npm ke `assets/vendor/` + bundle Three.js dengan esbuild (tree-shake, entry sendiri).
3. Tulis sendiri (tanpa library) seperti v1.3.
4. Framework (React/Vite + Framer Motion).

**Keputusan.** Opsi 2. Di `assets/vendor/`: `gsap@3.15.1` (`gsap.min.js`, `ScrollTrigger.min.js`, `SplitText.min.js`), `lenis@1.3.32` (`lenis.min.js`), `three@0.188.0` di-bundle dari `tools/three-entry.js` oleh **esbuild 0.28.2** (IIFE, global `THREE`, minify, target es2020) → `three.topo.min.js`. Lisensi disalin: `LICENSE-gsap.txt` (Standard "no charge"), `LICENSE-lenis.txt` (MIT), `LICENSE-three.txt` (MIT). Hasil build **ikut repo**; `tools/build-vendor.sh` untuk membangun ulang (butuh Node + npm, hanya saat build); `tools/gen.py` (Python stdlib) menulis ulang 12 HTML.

**Alasan.**
- Tanpa CDN runtime: tidak bergantung pihak ketiga saat halaman dibuka; versi terpin di repo; bisa diaudit dengan `wc -c`.
- Tree-shake: Three 555.610 B mentah → 138.287 B gzip (dari 420,4 KB paket penuh CDN); total `assets/vendor/` 195.358 B gzip-9 (terukur 2026-12-28, VM dev).
- Hasil build ikut repo → deploy statis apa adanya, runtime tanpa Node; situs tetap bisa dibuka tanpa build (ADR-01).
- Satu sumber konten → 12 file dihasilkan `tools/gen.py`; mengubah teks tidak perlu menyunting 12 HTML.

**Alternatif yang ditolak.**
- **CDN runtime:** izin sudah ada (ADR-11), tetapi menambah ketergantungan luar & ukuran Three 420,4 KB gzip; tidak ada manfaat dibanding file lokal.
- **Tulis sendiri:** 3D + pin + SplitText setara butuh ribuan baris yang harus diuji; v1.3 sudah membuktikan batasnya.
- **Framework (React/Vite):** halaman tanpa state (ADR-01); tidak ada alasan menambah hydration.

**Konsekuensi.**
- Runtime punya build step untuk **aset vendor** (bukan untuk HTML; `gen.py` Python stdlib). ADR-08 ("tanpa build step") digantikan.
- Ukuran: total JS 200.333 B gzip (vendor 195.358 + `site.js` 4.975). Beranda ≥980 px ±267 KB transfer (hitungan file) — di atas target G-09 250 KB, di bawah batas keras 400 KB; angka final menunggu audit `t_8f0b0aec`.
- `three.topo.min.js` dimuat lazy hanya ≥980 px + tanpa reduced-motion + WebGL hidup; <980 px tidak mengunduh Three.
- Menambah/mengganti library wajib lewat `tools/build-vendor.sh` + versi terpin, bukan tempelan file; lisensi baru disalin ke `assets/vendor/LICENSE-*`.

---

## ADR-13: Halaman error HTTP via nginx `error_page` + batas Cloudflare Free

**Status:** Diterima (2026-12-28; rentang kartu 28–29 Des 2026).

**Konteks.** Sir meminta lingkup semua halaman mencakup **403, 404, 410, 500, 502, 503** dengan sistem desain yang sama dengan halaman utama (bukan konsep terpisah; 1 aksen). Situs statis di nginx (VM app) di belakang Cloudflare Tunnel; `error_page 404` sudah ada sejak sebelum K1. Riset `riset-interaktif.md` §12 mencatat: Cloudflare Free tidak bisa memakai halaman error sendiri untuk 502/503 yang lahir di edge (tunnel mati) — pengunjung melihat halaman Cloudflare 1033 (Error 1033), dan Error Pages Cloudflare tidak berlaku untuk 500/501/503/505. 3 dari 12 situs referensi salah soft-404 (404 mengembalikan 200).

**Opsi.**
1. Enam file statis di path akar, satu templat; nginx `error_page` memetakan tiap kode ke file-nya, `location` file-nya `internal`.
2. Pakai Cloudflare Error Pages (custom page) untuk semua kode.
3. Satu file `404.html` untuk semua kode error.
4. Halaman error dibuat JS-side (`history.pushState`) di SPA/router.

**Keputusan.** Opsi 1. File `403.html` `404.html` `410.html` `500.html` `502.html` `503.html` di root situs (dibuat `tools/gen.py`), satu templat, dua bahasa dalam satu file (ID default tanpa JS), `noindex`, aksen traceroute 6 hop, tombol "Matikan efek". Nginx:

```nginx
error_page 403 /403.html;
error_page 404 /404.html;
error_page 410 /410.html;
error_page 500 /500.html;
error_page 502 /502.html;
error_page 503 /503.html;
location ~ ^/(403|404|410|500|502|503)\.html$ { internal; }
```

Implementasi file: `83597c0` (`t_e761c8c2`); pemasangan nginx: kartu `t_54af6583` (bumi), commit `fcf8faa` — terpasang 2026-12-28, dicatat di `docs/DEPLOY.md`. Uji lokal: 403 9.150 B, 410 9.108 B, 500 9.204 B, 502 9.192 B, 503 9.232 B, status sesuai kode; akses langsung `/403.html` → 404. Uji edge: 403/410/500/503/404 lolos; **502 dari origin diganti halaman Cloudflare (16 B)**. Verifikasi independen: audit `t_8f0b0aec`.

**Alasan.**
- Tanpa JS; status HTTP benar (404 mengembalikan 404, bukan 200 — hindari soft-404); desain sama (token, font, header, footer, gerak).
- Nginx yang mengusulkan status; file statis apa adanya, tanpa backend.
- Tiap kode punya judul/paragraf/hop sendiri (tabel `desain-interaktif.md` §6) — satu file 404 untuk semua akan kehilangan itu.
- Batas Cloudflare Free diterima apa adanya: **502/503 yang lahir di edge Cloudflare (tunnel mati) bukan halaman kita** — pengunjung melihat halaman Cloudflare 1033; yang bisa memakai templat kita: 404/403/410, 500 (uji), 503 dari nginx sendiri (mis. `return 503`).

**Alternatif yang ditolak.**
- **Cloudflare Error Pages:** paket Free tidak bisa mengganti halaman error edge untuk 502/503; Error Pages tidak berlaku untuk 500/501/503/505 (`riset-interaktif.md` §12).
- **Satu file 404 untuk semua kode:** kehilangan judul/paragraf/hop per kode; sulit menyatakan 410 vs 403 dengan jujur.
- **Error JS-side:** butuh JS, berisiko soft-404 (status 200), tidak terbaca mesin pencari.

**Konsekuensi.**
- 6 file error jadi bagian dari 12 HTML yang dihasilkan `tools/gen.py`; audit `t_8f0b0aec` memeriksa ada/tidak, `noindex`, status HTTP lewat nginx, tautan pulih.
- G-16 (baru) mengukur 6 kode + status benar; 502/503 edge Cloudflare tidak bisa diuji lewat situs sendiri — dicatat sebagai batas paket di `spec.md` §6 backlog.
- Naik ke paket Cloudflare berbayar = satu-satunya cara menampilkan halaman sendiri untuk 502/503 edge; keputusan itu belum diambil.
- Temuan uji 2026-12-28: lewat edge Cloudflare Free, **502 yang keluar dari origin pun** diganti halaman Cloudflare (16 B); hanya 403/410/500/503/404 yang menampilkan templat kita. Dicatat di `docs/DEPLOY.md`.

**Catatan (2026-12-30, ADR-15).** Sejak KALIBER (r5-3) templat halaman error menjadi **CALIBRE NOT FOUND**: dial berhenti, escape wheel macet di ring ruby putus-putus, chip 6 kode + `?code=`, tombol **Putar ulang mesin**; 6 kode, `noindex`, dan konfigurasi nginx `error_page` tidak berubah (file 18.438–18.485 B, tanpa JS tetap terbaca).

**Catatan (2026-12-28, ADR-14).** Sejak r2-3+ aksen traceroute di halaman error menjadi **5 hop** (peramban → edge Cloudflare → tunnel cloudflared → nginx (VM app) → berkas statis) + tombol **Putar ulang**; 6 kode dan konfigurasi nginx `error_page` tidak berubah. File error 6.169–6.278 B; hop berhenti per kode: 403→2, 404/410→4, 500/503→5, 502→3.

---

## ADR-14: Desain r2-3+ TERANG CAIR+ dipilih — menggantikan K1 KONSTELASI HOP

**Status:** Diterima (2026-12-28). **Menggantikan ADR-10.** — **digantikan ADR-15 (2026-12-30)**.

**Konteks.** Setelah K1 live (ADR-10), Sir meminta putaran desain baru. `docs/riset-r2.md` (nara, `t_63f204bb`) → tiga kandidat putaran 2 + mockup di `docs/desain-r2.md` (rupa, `t_9d3ec482`, commit `f898d7f`): r2-1 LEMBAR CETAK, r2-2 RUMAH GELAP, r2-3 TERANG CAIR. Sir memilih **r2-3 TERANG CAIR** lalu minta "tambahkan Interactive sebanyak mungkin" → perluasan r2-3+ (20 interaksi) di `docs/desain-r2-plus.md` (rupa, `t_19551498`, commit `2519319`). Implementasi ke situs live: laras `t_5629c306` (commit `5b4b2b2` + `dadb067` + `84e6ffc` + `47bbc11`).

**Opsi.**
1. **r2-3+ TERANG CAIR+** — terang (gading), satu kanvas WebGL medan cair teal/amber (WebGL mentah, bukan Three.js), 20 interaksi, GSAP 3.15.1 core + ScrollTrigger + SplitText, Space Grotesk + IBM Plex Mono, error traceroute 5 hop.
2. r2-1 LEMBAR CETAK — terang, cetak/riso, kode error raksasa dua pelat (biru + merah), memakai foto profil.
3. r2-2 RUMAH GELAP — gelap, safelight, lembar kontak film, memakai foto profil.
4. K1 KONSTELASI HOP (status quo, ADR-10) — gelap, topologi 3D Three.js, 12 animasi.

**Keputusan.** Opsi 1: **r2-3+ TERANG CAIR+**, terang saja, satu palet gading. ADR-10 digantikan. F-15 (tema gelap K1) dicabut dan diganti tema terang (`spec.md` v1.5).

**Alasan.**
- Sir memilih r2-3 dari tiga kandidat r2 setelah menilai mockup, PNG, dan angka; **alasan penolakan r2-1/r2-2 oleh Sir tidak dicatat** di dokumen — yang ada risiko terukurnya (`desain-r2.md` §8).
- Permintaan Sir "interactive sebanyak mungkin" dijawab r2-3+ dengan 20 interaksi yang tiap-tiapnya punya alasan fungsional (cari cepat, baca, bandingkan proyek), fallback `prefers-reduced-motion`/ponsel, dan atribut a11y (`desain-r2-plus.md` §2).
- Lebih ringan dari K1: shader WebGL mentah `fl.js` 5,3 KB menggantikan `three.topo.min.js` (138,3 KB gzip) dan Lenis (24,6 KB) dilepas → JS+CSS satu halaman konten 72.128 B gzip; transfer beranda ±114 KB (K1: ±267 KB), di bawah target G-09 250 KB.
- Tanpa foto: r2-3 tidak memakai foto (r2-1/r2-2 memakai), dan "tanpa foto" memang sudah dicabut sebagai kewajiban (ADR-11) — jadi ini pilihan desain, bukan batasan.

**Alternatif yang ditolak.**
- **r2-1 LEMBAR CETAK, r2-2 RUMAH GELAP:** tidak dipilih Sir. Keduanya memakai foto profil (19.559 B terpotong) dan aksen error masing-masing; risiko terukur ada di `desain-r2.md` §8.
- **Mempertahankan K1:** berarti merawat kode yang tidak lagi dipilih Sir (Three.js 138 KB, Lenis, pin 140%) dan desain gelap; digantikan.
- **Menambah mode gelap di r2-3+:** di luar lingkup; menggandakan palet, uji kontras, dan state (sama dengan alasan ADR-10 dulu). Rata-rata tema = ADR baru.

**Konsekuensi.**
- Tema: satu palet terang — `--bg #F6F4EE`, `--fg #14130E`, `--teal #1F6F6B`, `--amber #D79A3C`, `--accent-ink #F7F5EF`; `color-scheme: light`; tanpa toggle, tanpa `data-theme`, tanpa `localStorage` (`spec.md` §4).
- Library: GSAP 3.15.1 core + ScrollTrigger + SplitText di `assets/vendor/` (ADR-12 tetap berlaku untuk vendor lokal + esbuild); **Lenis 1.3.32 + Three.js 0.188.0 dihapus**; shader WebGL ditulis sendiri di `assets/js/fl.js`; font Space Grotesk variable + IBM Plex Mono 500 (dua file, 37.192 B, OFL).
- Halaman error tetap 6 kode + nginx `error_page` (ADR-13 berlaku); aksen traceroute berubah dari 6 hop → **5 hop** + tombol Putar ulang; file error 6.169–6.278 B.
- Konten: kartu proyek ke-6 — Hyundai MKS diganti **Situs Portofolio** (`portfolio`); Hyundai MKS tetap di CV sebagai pengalaman kerja. Angka CV tidak berubah.
- `design.md` naik ke **v4** (r2-3+; K1 turun ke §8 Sejarah); `spec.md` v1.5.
- Verifikasi independent: audit sela `t_550c430b` (laporan `docs/audit-r2-k1.md`).
- **Revisi (28 Des 2026, pasca-audit).** Interaksi **#17 kursor cincin dicabut** atas perintah Sir (commit `4d857d7`, kartu `t_ebcbbfa1`; commit menyebutnya "interaksi-12") — `#cur`/`initCursor()` dihapus, situs kembali ke kursor bawaan browser; r2-3+ live = **19 interaksi**. U-1 (`.skl` baris 44 px + gap 4 px) dan U-2 (`.prj.dim` .72 + token naik) pada `1191826`. Audit ulang `t_80f29b59` (`docs/audit-r2-k1-ulang.md`) **LULUS DENGAN CATATAN** (0 bloker, 2 catatan) atas fix `2ced028`; `spec.md` G-06 **LULUS**.


---

## ADR-15: Desain KALIBER (r5-3) dipilih — menggantikan r2-3+ TERANG CAIR+

**Status:** Diterima (keputusan Sir 2026-12-30). **Menggantikan ADR-14. Menandai ADR-12 usang.**

**Konteks.** Setelah r2-3+ live (ADR-14, 2026-12-28), Sir meminta putaran desain baru. `docs/riset-r5.md` (nara, `t_d29e8c9e`) memilih dua arah yang belum pernah dipakai kandidat mana pun — **A PETA PELAYARAN** (terang) dan **B KALIBER** (gelap); `rupa` membuat kandidat r5-2 PETA PELAYARAN (`t_ec620613`, `docs/desain-r5-2.md`) dan r5-3 KALIBER (`t_4a90c876`, `docs/desain-r5-3.md`). Kandidat ketiga yang ikut dinilai: **r4 KONSOL SHIFT** (`t_e1b70050`, `docs/desain-r4.md` — hanya di branch `r4`, belum pernah ke `main`). Sir memilih **r5-3 KALIBER** (2026-12-30).

**Opsi.**
1. **r5-3 KALIBER** — gelap (obsidian + champagne + ruby); situs = movement jam mekanis fiktif `CAL. DSR-01`; 0 library JS; 21 interaksi; error CALIBRE NOT FOUND.
2. r5-2 PETA PELAYARAN — terang (vellum + indigo + kuningan); situs = peta laut; 0 library JS; 26 interaksi; mockup 313.168 B.
3. r4 KONSOL SHIFT — gelap; konsol operator hijau phosphor; GSAP 3.13.0 inline 72.435 B; 41 komponen.
4. Mempertahankan r2-3+ TERANG CAIR+ (status quo, ADR-14) — terang; kanvas medan cair WebGL; GSAP trio.

**Keputusan.** Opsi 1: **r5-3 KALIBER**, tema **gelap saja**. ADR-14 digantikan. Implementasi ke `main`: `5a8eec0` (`tools/gen.py` baru, `assets/css/kaliber.css`, `assets/js/kaliber.js` + `kaliber-err.js`, 6 halaman + 6 error; aset r2-3+ — GSAP, `fl.js`, `site.js`, `site.css`, `err.js`, `assets/vendor/`, `tools/build-vendor.sh` — dihapus), `ca853e3` (gerbang sanitasi r3 dibawa ke `main`), audit independen sela `aaac491` (`docs/audit-r5-kaliber.md`), perbaikan pasca-audit `1145196` (kartu `t_ef57d174`).

**Alasan.**
- Sir memilih r5-3 dari tiga kandidat (r4, r5-2, r5-3) setelah menilai mockup + PNG + angka; **alasan penolakan r4/r5-2 oleh Sir tidak dicatat** di dokumen — yang ada risiko terukurnya (`desain-r5-3.md` §1, `desain-r5-2.md` §1).
- Konsep mengikat semua permukaan, bukan ornamen: dial = waktu nyata (detik tersinkron WITA), mahkota = gulir berinersia + réserve, jembatan terangkat = pengalaman, 19 rubis = keahlian, 6 komplikasi = proyek (`desain-r5-3.md` §1–§2).
- **0 library JS**: semua gerak tercapai dengan vanilla + rAF + SVG `transform` + CSS — GSAP 3.15.1 core/ScrollTrigger/SplitText (50.106 B gzip-9, audit `t_550c430b`) dan shader `fl.js` tidak lagi diunduh; tanpa WebGL, tanpa CDN, tanpa build step.
- Berat di bawah anggaran desain (§8: 338.645 B / gzip 143.708 B beranda; 194.876 / 112.400 error): audit `aaac491` §4 → beranda **312.319 B mentah / 142.637 B setara-gzip**, error **164.568 / 110.263**. Setelah `1145196`: beranda 312.487 / 142.574 B.
- Audit `aaac491` (sela, 2026-12-30): **LULUS DENGAN CATATAN** — 0 P0, 1 P1, 4 P2. P1 (deskripsi proyek menyebut GSAP/Lenis/Three.js) + P2 script `kaliber-err.js` dimuat 2× ditutup `1145196`; 3 P2 lain (beacon RUM Cloudflare, cache edge `site.js`/`site.css`, 4 baris `docs/adr.md`) dicatat di dokumen publik, bukan cacat kode.

**Alternatif yang ditolak.**
- **r5-2 PETA PELAYARAN:** tidak dipilih Sir; tetap 0 library, tetapi sumbunya ruang dan terang — disimpan sebagai arsip kandidat (`docs/desain-r5-2.md`, ditandai kandidat tidak terpilih).
- **r4 KONSOL SHIFT:** tidak dipilih Sir; masih memakai GSAP inline 72.435 B dan hanya ada di branch `r4` (tidak pernah ke `main`).
- **Mempertahankan r2-3+:** berarti merawat GSAP trio + shader WebGL untuk desain yang tidak lagi dipilih; digantikan.
- **Menambah mode terang di KALIBER:** konsep terkunci gelap (`desain-r5-3.md` §1); rata-rata tema = ADR baru.

**Konsekuensi.**
- Tema: satu palet gelap — `--bg #0A0A0C` (obsidian), `--champagne #D4BC8B`, `--ruby #B4253B` (isi saja, bukan teks), `--fg #ECEAE4`; `color-scheme: dark`; tanpa toggle, tanpa `data-theme`, tanpa `localStorage` (`spec.md` §4).
- **ADR-12 usang**: tidak ada `assets/vendor/`, tidak ada `tools/build-vendor.sh`, tidak ada esbuild. Aset runtime = 1 CSS (`kaliber.css`) + 1 JS utama (`kaliber.js`) + 1 JS error (`kaliber-err.js`); `tools/gen.py` (Python stdlib) menulis ulang 12 HTML (`sitemap.xml` berkas statis terpisah).
- Font: 6 woff2 OFL di `assets/fonts/` (Bodoni Moda 400/600, Bodoni Moda SC, JetBrains Mono, Geist 400/500) + 4 lisensi `OFL-*.txt` = 93.992 B; `@font-face` 6, `font-display: swap`.
- Halaman error: 6 kode + nginx `error_page` tetap (ADR-13 berlaku); templat baru **CALIBRE NOT FOUND** (dial berhenti, chip 6 kode + `?code=`, tombol Putar ulang mesin), `noindex`.
- Interaksi: **21** baris di `desain-r5-3.md` §5; otomatis penuh hanya di `pointer:fine` (loupe) dan rail gear ≥1280 px; RM mematikan semua gerak.
- `design.md` naik ke **v5** (KALIBER; r2-3+ dan K1 di §8 Sejarah); `spec.md` **v1.6**.
- Catatan terbuka: beacon RUM Cloudflare disuntikkan zona di edge (bukan dari repo) — dicatat jujur di README §Stack dan `spec.md` F-08; aset lama `site.js`/`site.css` masih 200 dari cache edge sampai TTL/purge.
