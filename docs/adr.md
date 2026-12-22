# ADR — Situs Portofolio Muhammad Dasril Asdar

| | |
|---|---|
| Versi | v1.1 — 2026-12-22 (v1: 2026-12-22) |
| Penulis | karta (kartu kanban `t_33571316`) |
| Status | Diterima (semua ADR di bawah), kecuali yang ditandai |
| Revisi v1.1 | Nilai IP publik rumah dihapus dari dokumen publik (repo ini publik; IP juga dinamis — dua pengukuran ±7 menit terpisah menghasilkan nilai berbeda). Jumlah repo dikoreksi: `gh repo list LIinz27 --limit 100` → **14 publik** (13 non-fork + 1 fork) dan **8 privat**, total 22. |

Format tiap ADR: **Konteks → Opsi → Keputusan → Alasan → Alternatif yang ditolak**. Keputusan visual (warna, tipografi, layout) sengaja tidak ada di sini; itu `design.md`.

---

## ADR-01: Situs statis HTML/CSS vs framework

**Status:** Diterima.

**Konteks.** Isinya 6 halaman teks (beranda, CV, proyek × 2 bahasa), tanpa data pengguna, tanpa state, diubah beberapa kali setahun oleh satu orang. Harus tetap terbaca 6 bulan ke depan tanpa disentuh, cepat dibuka dari HP perekrut, dan bisa diaudit dengan `grep`/`curl`.

**Opsi.**
1. HTML tulisan tangan + satu file CSS, JS minimal (tutup menu di HP).
2. Astro / Eleventy (static site generator).
3. React + Vite (seperti repo lama `Portofolio`).
4. Next.js.

**Keputusan.** Opsi 1: HTML statis + CSS, tanpa framework JS. File keluaran = file sumber; tidak ada build step wajib.

**Alasan.**
- Paling sedikit bagian yang bisa rusak: tanpa `node_modules`, tanpa lockfile yang basi, tanpa hydration.
- Bisa diverifikasi langsung: `curl`, `grep`, dan hitungan elemen bekerja pada file yang dikirim, bukan pada hasil build.
- Cepat di HP perekrut secara desain (G-09 ≤ 250 KB, G-10 Lighthouse ≥ 95).
- Bilingual dua halaman per bahasa (ADR-03) adalah pekerjaan menyalin teks, yang tetap bisa dijaga gerbang paritas tanpa generator.

**Alternatif yang ditolak.**
- **Astro/Eleventy:** menambah toolchain dan dependensi untuk menghemat penulisan ulang HTML. Pemicu meninjau ulang: drift bahasa ditemukan 2× di audit (backlog spec §6).
- **React + Vite:** halaman tanpa state tidak butuh SPA. Bukti: repo lama `Portofolio` (Create React App, React 19) berhenti dirawat sejak commit `ce0af92` 2025-06-27.
- **Next.js:** membawa model server/render yang tidak dipakai; melanggar non-goal "tanpa backend/server aplikasi".

---

## ADR-02: Hosting homelab VM101 + Cloudflare Tunnel vs port forward vs Vercel/GitHub Pages

**Status:** Diterima.

**Konteks.** VM101 `app-server` (192.168.11.101, Ubuntu 24.04.3 LTS, Docker aktif) milik Sir. Saat dicek 2026-12-22: tidak ada listener di port 80/443, `cloudflared` belum terpasang. Koneksi internet rumah memakai IP publik dinamis — terukur 2026-12-22 dari VM101 dan VM100, nilainya sengaja tidak dicatat di dokumen publik ini dan berubah antar pengukuran (dua pembacaan ±7 menit terpisah, oktet terakhir berbeda); status CGNAT tidak diverifikasi. Membuka port ke rumah adalah risiko tersendiri. Domain menyusul. Membuat situs ini hidup di homelab sekaligus **membuktikan** niche "network & infra". Catatan desain sebelumnya (2026-12-21): Tailscale Funnel + domain sendiri menghasilkan sertifikat TLS yang tidak cocok.

**Opsi.**
1. Homelab VM101 di belakang **Cloudflare Tunnel** (`cloudflared`, outbound saja).
2. Port forward router → VM101:80/443.
3. Vercel / GitHub Pages.
4. Tailscale Funnel + domain sendiri.

**Keputusan.** Opsi 1. Situs disajikan web server statis di VM101 (nginx/caddy, diputuskan di kartu deploy), diakses lewat Cloudflare Tunnel ke domain.

**Alasan.**
- Tidak ada port yang dibuka di router: `cloudflared` membuat koneksi keluar, jadi tidak ada listener publik dari rumah.
- TLS dan cache ditangani Cloudflare; domain bisa menyusul tanpa mengubah arsitektur.
- Situs ini jadi bukti langsung kemampuan infra (pembaca bisa melihat catatan homelab di proyek).
- Port 80/443 masih kosong di VM101, jadi tidak bentrok dengan stack media yang sudah jalan (diverifikasi `ss -ltnp`).

**Alternatif yang ditolak.**
- **Port forward:** mengekspos VM101 ke internet, bergantung pada IP dinamis, dan memindahkan beban TLS/keamanan ke rumah. Ditambah lagi stack media lain berbagi host yang sama.
- **Vercel/GitHub Pages:** gratis dan andal, tapi tidak menunjukkan kemampuan infra dan memakai pihak ketiga untuk hal yang bisa dikerjakan sendiri. Juga bertentangan dengan niat memakai homelab. (Mirror ke Cloudflare Pages tetap di backlog sebagai jaring pengaman dengan pemicu "homelab mati > 24 jam dua kali dalam 30 hari".)
- **Tailscale Funnel + domain sendiri:** sertifikat TLS tidak cocok untuk domain kustom (catatan 2026-12-21).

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

**Konsekuensi.** HTML ID dan EN duplikat. Dijaga G-01 (paritas: selisih section/tautan/kartu = 0). Kalau drift muncul 2× di audit, ditinjau ulang ke generator (backlog).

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

**Keputusan.** Opsi 3 untuk uji internal (VM101 diakses dari LAN/Tailscale), lalu Opsi 2 untuk publik. Situs tidak dicantumkan di lamaran sebelum domain tetap aktif.

**Alasan.**
- URL `trycloudflare` bersifat sementara dan tidak layak dicetak di CV atau lamaran.
- IP lokal tidak bisa diakses perekrut, cukup untuk verifikasi internal.

**Alternatif yang ditolak.** Opsi 1: sia-sia karena alamatnya akan diganti; layar perekrut tidak boleh menampilkan URL acak yang mati nanti.
