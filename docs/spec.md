# Spec — Situs Portofolio Muhammad Dasril Asdar

| | |
|---|---|
| Versi | v1.1 — 2026-12-22 (v1: 2026-12-22) |
| Penulis | karta (kartu kanban `t_33571316`) |
| Repo | `LIinz27/portfolio` (publik, GitHub) |
| Folder kerja | `~/projects/portofolio` di VM103 (`dev-server`, 192.168.11.103) |
| Sumber fakta | CV `/home/liinz/vault/Projects/karier/cv/cv-dasril-2026-11.md` (status draf, 2026-12-03); `gh repo list LIinz27` (2026-12-22) |

Dokumen ini sumber kebenaran untuk kartu desain (`t_ca658ba8`), implementasi (`t_b846d28c`), deploy (`t_c4c37952`), dan audit (`t_7e6f020f`). Keputusan teknis beserta alternatifnya ada di [`adr.md`](adr.md). Keputusan visual (warna, tipografi, layout) **bukan** di sini — itu `design.md`.

---

## 1. Discovery

**Pemakai utama: perekrut.** Dua jenis, dengan kebutuhan berbeda:

| Pembaca | Yang dicari dalam 10–30 detik | Implikasi untuk situs |
|---|---|---|
| HRD / recruiter non-teknis | Nama, posisi yang dilamar, lokasi, bisa dihubungi, CV bisa diunduh | Identitas + niche satu baris + tombol CV di atas layar pertama; tanpa jargon yang tidak dijelaskan |
| Recruiter teknis / lead IT & infra | Bukti nyata: sertifikasi, angka pekerjaan lapangan, proyek yang jalan | Angka dari CV apa adanya (100+ titik CCTV, 20–40 kasus PC, MTCNA), proyek dengan tautan repo |
| Manajer yang membuka dari HP | Halaman cepat, tidak berantakan | Statis, ringan, responsif 360 px ke atas, terbaca tanpa JS |

Tugas utama pembaca: memutuskan dalam hitungan detik apakah layak diwawancarai, lalu mengunduh CV atau menghubungi. Situs ini **bukan** produk; tidak ada pengguna yang perlu diajari. Nilai jualnya: bukti bahwa pemilik bisa menangani jaringan/infrastruktur **dan** menulis kode, sekaligus bukti bahwa ia bisa mengoperasikan server sendiri (situs ini di-host di homelabnya).

Batasan nyata: satu orang mengerjakan dan merawat; konten berbahasa Indonesia dan Inggris; fotografi belum tersedia; server rumah bisa mati.

---

## 2. PRD ringkas

Perilaku yang diminta, bukan niat. L1 = wajib untuk rilis publik pertama. L2 = nilai jual, dikerjakan hanya kalau L1 sudah lulus gerbang angka.

| ID | Level | Fitur | Perilaku yang diharapkan |
|---|---|---|---|
| F-01 | L1 | Beranda | Nama, niche satu baris, lokasi "Makassar, Indonesia", ringkasan profil 2–3 kalimat, tautan CV dan proyek, kontak (email, GitHub) |
| F-02 | L1 | Halaman CV | Seluruh isi CV sebagai HTML: ringkasan, keahlian, pengalaman, proyek, sertifikasi, pendidikan, bahasa — plus tautan unduh PDF |
| F-03 | L1 | Halaman proyek | 4–6 kartu proyek terkurasi: judul, tahun, peran, 2–4 poin hasil, stack, tautan repo **publik** bila ada |
| F-04 | L1 | Bilingual | Setiap halaman punya padanan penuh ID dan EN; default ID di `/`; pemilih bahasa berupa tautan biasa; halaman EN setara isi, bukan ringkasan |
| F-05 | L1 | Kontak | Email (`mailto:`) dan profil GitHub di beranda + footer semua halaman; tanpa form |
| F-06 | L1 | Responsif & tanpa JS | Semua konten terbaca dengan JavaScript dimatikan; tidak ada overflow horizontal 360–1920 px |
| F-07 | L1 | SEO dasar | `<title>` + meta description per halaman, atribut `lang`, `hreflang`, Open Graph minimal, `robots.txt`, `sitemap.xml` |
| F-08 | L1 | Tanpa pihak ketiga | Nol request ke domain luar saat halaman dimuat: tanpa Google Fonts, CDN, analytics, widget |
| F-09 | L2 | Bukti angka di beranda | Angka dari CV (100+ titik CCTV, 20–40 kasus PC, MTCNA) ditampilkan sebagai ringkasan terukur |
| F-10 | L2 | Studi kasus 2 proyek | Masalah → yang dikerjakan → hasil terukur (hanya angka yang ada di CV) |
| F-11 | L2 | Diagram jaringan homelab | Gambar SVG statis skema VM/host, sebagai bukti niche infra |
| F-12 | L2 | Print CSS CV | Ctrl+P halaman CV menghasilkan ≤ 2 halaman A4 yang tidak terpotong |
| F-13 | L2 | Halaman 404 kustom | Satu halaman 404 berbahasa ID dengan tautan kembali ke beranda |

**Peta halaman (6 file HTML L1):**

| Halaman ID | Halaman EN | Isi |
|---|---|---|
| `/` | `/en/` | Beranda (F-01, F-05, F-09) |
| `/cv/` | `/en/cv/` | CV HTML + unduh PDF (F-02, F-12) |
| `/proyek/` | `/en/projects/` | Proyek terkurasi (F-03, F-10) |

Aset bersama: `assets/css/site.css`, `assets/img/`, `assets/cv/cv-dasril-2026-11.pdf`, `robots.txt`, `sitemap.xml`, `404.html`.

**Positioning (boleh dipakai, penyuntingan akhir di kartu desain):**
- ID: "Teknisi jaringan & infrastruktur yang juga menulis kode."
- EN: "Network & infrastructure technician who also writes code."

**Kandidat proyek** (semua berstatus publik per `gh repo list`, 2026-12-22): `Code-Turnitin` (Detektor Kemiripan Kode, skripsi), `flask-email-app` (Aplikasi Email Berbasis Web), `Mclaren_F1_Flutter`, `f1-point`, `react-chess`, `wdc-prediction`, `Email`, `ReginaSouls`. Repo publik yang **tidak** layak tampil: `next-dashboard` (fork orang lain), satu repo yang namanya memuat NIM (NIM sengaja tidak ditulis di dokumen publik ini), `Portofolio` (template Create React App tanpa isi karya), dan dua repo berisi materi produk lain — bukan portofolio pribadi (tidak disebut namanya di sini; sebagian mengarah ke repo privat). `Code-Turnitin` ditampilkan sebagai kartu **tanpa tautan repo** sampai namanya diganti (URL memuat merek pihak lain; keputusan yang sama sudah diambil untuk CV). Pilihan akhir 4–6 proyek: **Sir**.

---

## 3. Non-goals

| Bukan | Alasan (berdiri sendiri) |
|---|---|
| Blog / catatan tulisan | Belum ada artikel tertulis; tiga halaman yang ada sudah memenuhi tugas utama pembaca. Menambah blog berarti menambah tanggung jawab menulis rutin. Pemicu di §6. |
| Backend, database, server aplikasi | Isinya teks yang berubah beberapa kali setahun; file statis sudah cukup. Tidak ada data pengguna yang perlu disimpan. |
| Form kontak yang menyimpan pesan | Tanpa backend tidak ada tempat menyimpan; `mailto:` dan GitHub sudah jadi kanal yang bisa dipakai perekrut. |
| Analytics pihak ketiga (Google Analytics, Meta pixel, dsb.) | Privasi pembaca dan tidak ada pertanyaan yang perlu dijawab sekarang. Catatan jujur: Cloudflare sebagai CDN/tunnel tetap mencatat request di sisi edge-nya, di luar kendali situs. |
| Cookie dan cookie banner | Konsekuensi langsung dari tidak adanya analytics/tracker. Kalau nanti ada analytics, banner ditinjau ulang. |
| CMS, admin, login | Satu penulis, konten diubah lewat git. Panel admin menambah permukaan serangan tanpa manfaat. |
| Framework JS / SPA (React, Next, Vue) | Halaman statis tanpa state; framework menambah build, dependensi, dan risiko basi. Bandingkan repo lama `Portofolio` (Create React App, commit terakhir 2025-06-27) yang berhenti dirawat. |
| Library i18n runtime | Dua bahasa bisa diselesaikan dengan dua file per halaman (ADR-03). |
| Bahasa selain Indonesia & Inggris | Tidak ada permintaan; setiap bahasa tambahan menggandakan pekerjaan menjaga isi tetap sama. |
| Tautan atau isi repo privat | Repo privat memberi 404 ke perekrut dan bisa membocorkan pekerjaan klien. Dokumen publik ini juga sengaja tidak menyebut nama repo privat. |
| Klaim yang tidak bisa ditunjuk sumbernya (angka karangan, testimoni) | Perekrut bisa memverifikasi; satu klaim palsu merusak seluruh halaman. Semua angka harus ada di CV. |
| Foto/avatar dulu | Belum ada foto berizin. Pemicu di §6. |
| Halaman LinkedIn | Sir memutuskan tidak memakai LinkedIn (2026-12-03). |
| Regenerasi PDF CV | PDF final sudah ada dan terverifikasi 1 halaman A4; PDF bahasa Inggris belum ada (pemicu di §6). |
| Halaman jualan jasa / penawaran | Tujuan situs ini lamaran kerja, bukan akuisisi klien. |
| Animasi berat, video, autoplay | Menambah ukuran dan gangguan; tidak membantu pembaca memutuskan. |
| Dark mode toggle | Bukan kebutuhan awal; desain memilih satu tema yang kontrasnya lulus gerbang. Pemicu di §6. |

---

## 4. Konten & data

Tidak ada state yang dipersist. Situs = himpunan file statis; "state" hanya UI kecil (mis. menu mobile terbuka) yang tidak disimpan.

Sumber kebenaran tiap fakta:

| Fakta | Sumber | Aturan |
|---|---|---|
| Identitas, pengalaman, sertifikasi, pendidikan, bahasa, IPK | `cv-dasril-2026-11.md` | Disalin apa adanya; angka tidak dibulatkan/diperbesar |
| Proyek yang tampil | `gh repo list LIinz27` + kurasi Sir | Hanya repo publik; tautan dicek 200 |
| Kontak | CV (email, GitHub) | Nomor HP tidak wajib di situs |

Bentuk entri proyek (ditulis sebagai teks di HTML; bentuk ini dipakai kalau nanti ada generator):

```
{ nama, tahun, peran, ringkas_id, ringkas_en, poin[2..4], stack[], repo_url (publik) | null, demo_url | null }
```

---

## 5. ADR

Ringkas: ADR-01 statis tanpa framework · ADR-02 homelab VM101 + Cloudflare Tunnel · ADR-03 dua halaman per bahasa · ADR-04 proyek dikurasi manual · ADR-05 CV HTML + PDF statis · ADR-06 alamat publik menunggu domain tetap. Uraian lengkap: [`adr.md`](adr.md).

---

## 6. Backlog + pemicu

| Item | Alasan ditunda | Pemicu dikerjakan |
|---|---|---|
| Domain tetap + named tunnel Cloudflare | Domain belum ada; tunnel bernama butuh zone di Cloudflare | Sir membeli/memilih domain |
| Foto profil | Belum ada foto berizin | Sir memberi file foto dan izin tayang |
| PDF CV bahasa Inggris | PDF sekarang hanya Indonesia | Ada lamaran berbahasa Inggris yang minta berkas |
| Rename `Code-Turnitin` → nama netral, lalu tautkan | URL memuat merek pihak lain | Sir setuju rename |
| Studi kasus per proyek | 3 halaman cukup untuk rilis pertama | ≥ 2 perekrut minta detail, atau ≥ 3 lowongan minta portofolio detail |
| Blog | Tidak ada isi | ≥ 2 artikel siap tayang dan ada alasan menulis (mis. perekrut minta tulisan) |
| Analytics self-hosted (Umami/GoatCounter di homelab) | Tidak ada pertanyaan yang perlu dijawab | Ada kebutuhan berulang tahu jumlah pengunjung |
| Form kontak ber-backend | `mailto:` cukup | Terbukti email tidak sampai (bounce) ≥ 2× atau diminta perekrut |
| Dark mode | Bukan kebutuhan awal | Ada permintaan dari Sir atau pembaca |
| Mirror ke Cloudflare Pages | Homelab cukup andal selama belum terbukti sebaliknya | Homelab mati > 24 jam dua kali dalam 30 hari |
| Generator konten kecil (satu sumber → dua bahasa) | Duplikasi masih bisa dijaga gerbang paritas | Drift bahasa ditemukan 2× di audit |
| Halaman 404 kustom | Kecil, L2 | Sebelum rilis publik |
| Print CSS CV | L2 | Perekrut minta versi cetak |
| Arsipkan repo lama `Portofolio` | Jangan disentuh tanpa izin; masih publik | Situs baru live dan Sir setuju diarsipkan |

---

## 7. Gerbang angka

Diukur di mesin build (VM103) atau lewat tunnel, bukan diklaim dari ingatan. Ambang harus dipenuhi semua sebelum `LULUS`.

| # | Gerbang | Cara ukur | Ambang |
|---|---|---|---|
| G-01 | Paritas bahasa | Hitung `<section>`, tautan nav, dan kartu proyek di tiap pasangan halaman | Selisih = 0 untuk semua 3 pasang |
| G-02 | Tanpa request pihak ketiga | Buka halaman, kumpulkan `performance.getEntriesByType('resource')` | 0 origin selain origin situs |
| G-03 | Terbaca tanpa JS | Browser dengan JS dimatikan: semua teks CV/proyek/kontak ada; pemilih bahasa tetap berfungsi | 100% teks ada, 0 tautan rusak |
| G-04 | Tanpa overflow horizontal | `document.documentElement.scrollWidth === window.innerWidth` di 360, 390, 768, 1024, 1280, 1920 px | Lulus di 6 lebar |
| G-05 | Kontras | Ukur pasangan warna teks/latar yang benar-benar dipakai | Teks normal ≥ 4.5:1; teks besar ≥ 3:1 |
| G-06 | Target tap | Ukur elemen interaktif terkecil (di 390 px) | Semua ≥ 44×44 px |
| G-07 | Tautan keluar hidup | `curl -o /dev/null -w '%{http_code}'` untuk setiap URL di HTML | Semua 200; 0 tautan ke repo privat |
| G-08 | Angka CV jujur | Ekstrak semua angka dari halaman CV, bandingkan dengan `cv-dasril-2026-11.md` | Setiap angka ada di sumber; 0 angka baru. Wajib hadir: 100+, 20–40, 97, 10 ms, 3.61, 66/100, 2602NA6309 |
| G-09 | Berat halaman beranda | Jumlah transfer HTML+CSS+gambar (gzip) | ≤ 250 KB |
| G-10 | Lighthouse mobile (Chrome headless, 3× median) | Performance / Accessibility / Best Practices / SEO | Semua ≥ 95 |
| G-11 | Hidup dari luar | `curl -sI https://<domain>/` setelah deploy | HTTP 200, `content-type: text/html`, TLS valid, 3 halaman 200 |
| G-12 | Print CV | Cetak `/cv/` ke A4 | ≤ 2 halaman, tidak ada teks terpotong |

Gerbang L2 (F-10..F-13) hanya diukur kalau fiturnya dikerjakan; tidak boleh menurunkan ambang G-01..G-12.

---

## 8. Status jujur

| Hal | Status per 2026-12-22 |
|---|---|
| Repo `LIinz27/portfolio` | Ada (dibuat 2026-12-22, publik), commit awal `c3fc49c` "init: struktur repo portofolio + docs/" |
| `docs/` | `spec.md` + `adr.md` (dokumen ini); `design.md`, `plan.md`, `architecture.md` menyusul dari kartu lain |
| Kode situs | Belum ada |
| CV | Masih **draf** (vault, 2026-12-03), satu bahasa Indonesia; PDF 1 halaman sudah ada |
| VM101 app-server | Ubuntu 24.04.3 LTS, Docker aktif; **tidak ada** listener di port 80/443 saat dicek; `cloudflared` belum terpasang |
| Domain | Belum ada → belum ada URL publik tetap |
| Foto | Belum ada |
| Repo privat | 8 dari 22 repo di akun; tidak ditampilkan dan tidak disebut namanya di dokumen publik ini |

Kartu terkait: `t_70fd6e15` (init repo) · `t_ca658ba8` (desain) · `t_b846d28c` (implementasi) · `t_c4c37952` (deploy) · `t_7e6f020f` (audit).
