# Copy KALIBER v2 — judul, pembuka seksi, dan petunjuk di layar (ID + EN)

**Kartu:** `t_a71e48f7` (rupa) · **Repo:** `/home/liinz/projects/portofolio` (VM103), branch `main`, dasar `7b6a260`
**Cakupan:** seluruh teks judul/pembuka/petunjuk yang dilihat pengunjung di 6 halaman + 6 halaman error.
**Bukan cakupan:** nama/deskripsi proyek, tech stack, sertifikat, nomor, tanggal, bullet pengalaman, ringkasan CV, kontak — tidak diubah satu karakter (daftar di §6).
**Penerap:** kartu `t_2c705865` (laras). Dokumen ini hanya copy; tidak ada perubahan kode di commit ini selain berkas ini.

Prinsip yang dipakai: judul dan pembuka menjawab **siapa / apa**, bukan cara kerja metafora. Metafora jam tetap hidup di visual (dial, roda gigi, rubis, `CAL. DSR-01`). Tidak ada kalimat yang menjelaskan konsep.

---

## 0. Ringkasan

| | jumlah |
|---|---|
| baris keputusan di §1 | 93 |
| slot **diganti** teksnya | 86 |
| slot **diganti** tetapi hanya atribut aria (tidak terlihat mata) | 3 |
| slot **dihapus** (elemen/pembungkus ikut hilang) | 4 |
| halaman tersentuh | 6 halaman + 6 error |

Yang paling terasa: h1 hero, kicker + h2 + lead tujuh seksi beranda, lead halaman Proyek/CV, dan tiga blok instruksi (`dialhint`, `wind-p`, `er-note`) yang dihapus total.

---

## 1. Tabel keputusan

Kolom **baru ID / baru EN** sudah berisi entity HTML apa adanya (siap masuk ke `L('…','…')`). Untuk markup yang berubah, lihat §3.

### 1.1 Kepala, judul tab, footer

| no | file/slot | lama ID | baru ID | baru EN | aksi | alasan |
|---|---|---|---|---|---|---|
| 1 | `tools/gen.py` PAGES[0] `<title>`/og home | Muhammad Dasril Asdar — Kaliber DSR-01 | Muhammad Dasril Asdar — Teknisi Jaringan &amp; Infrastruktur | Muhammad Dasril Asdar — Network &amp; Infrastructure Technician | ganti | hasil pencarian harus menyebut nama + profesi, bukan nama kaliber |
| 2 | PAGES[2] `<title>` proyek | Proyek — Kaliber DSR-01 · Muhammad Dasril Asdar | Proyek — Muhammad Dasril Asdar | Projects — Muhammad Dasril Asdar | ganti | judul tab: halaman + nama |
| 3 | PAGES[4] `<title>` CV | CV — Fiche technique · Muhammad Dasril Asdar | CV — Muhammad Dasril Asdar | CV — Muhammad Dasril Asdar | ganti | "fiche technique" tidak memberi informasi di tab browser |
| 4 | header `#palBtn` aria-label + `data-ai`/`data-ae` | Cari indeks kaliber (Ctrl+K) | Cari di situs (Ctrl+K) | Search the site (Ctrl+K) | ganti (aria) | "indeks kaliber" tidak dikenal pembaca layar |
| 5 | header `#crownBtn` aria-label + `data-ai`/`data-ae` | Mahkota — seret naik/turun untuk memutar halaman, atau panah atas/bawah saat fokus | Mahkota — gulir halaman dengan panah atas/bawah | Crown — scroll the page with arrow up/down | ganti (aria) | satu baris pendek; instruksi panjang pindah ke aria saja |
| 6 | overlay `.pal-box` aria-label | Indeks kaliber / Calibre index | Pencarian situs / Site search | Pencarian situs / Site search | ganti (aria) | nama fungsi apa adanya |
| 7 | overlay `#palIn` aria-label + `data-ai`/`data-ae` + placeholder/`data-pi`/`data-pe` | Cari di indeks kaliber · Cari bagian, komplikasi, keahlian, sertifikat… | Cari di situs · Cari bagian, proyek, keahlian, sertifikat… | Search the site · Search sections, projects, skills, certificates… | ganti | "komplikasi" diganti "proyek" agar cocok dengan yang tampil |
| 8 | footer `.ftr-in .sp` (2 tempat: `footer_html` + `error_doc`) | KALIBER FIKTIF — BAGIAN DARI KONSEP DESAIN | KALIBER FIKTIF | FICTIONAL CALIBRE | ganti | disklaimer tetap ada, penjelasan konsep dibuang |

### 1.2 Hero

| no | file/slot | lama ID | baru ID | baru EN | aksi | alasan |
|---|---|---|---|---|---|---|
| 9 | `.hero .h1` | Mesin yang tidak berhenti. | Teknisi jaringan, <em>penulis kode.</em> | Network tech, <em>code writer.</em> | ganti | dua baris, langsung menyebut siapa dia; `<em>` pindah ke bagian kedua |
| 10 | `.hero .lead` | Muhammad Dasril Asdar — teknisi jaringan &amp; infrastruktur di Makassar. Merawat 100+ titik CCTV, 20–40 kasus PC, dan homelab yang menyala 24/7: setiap bagian mengunci bagian lain, seperti roda gigi dalam satu kaliber. | Muhammad Dasril Asdar — teknisi jaringan &amp; infrastruktur di Makassar. 100+ titik CCTV terpasang, 20–40 kasus PC ditangani, dan homelab sendiri yang menyala 24/7. | Muhammad Dasril Asdar — network &amp; infrastructure technician in Makassar. 100+ CCTV endpoints installed, 20–40 PC repair cases handled, and a homelab that runs 24/7. | ganti | klausa "seperti roda gigi dalam satu kaliber" dibuang; angka tidak berubah |
| 11 | `.hero-cta` tombol 1 | Lihat komplikasi | Lihat proyek | See projects | ganti | tombol menyebut tujuannya |
| 12 | `.hero-cta` tombol 2 | Fiche CV | Lihat CV | View CV | ganti | sejajar dengan tombol 1 |
| 13 | `.dialhint` | Seret mahkota di header (kanan atas) naik atau turun untuk memutar halaman — atau ↑ ↓ saat mahkota difokus. | — | — | **hapus** | instruksi 2 baris; mahkota tetap ada + aria-label (baris 5) |
| 14 | STATS S-03 tautan | ke roda gigi | ke keahlian | to skills | ganti | tautan menunjuk seksi Keahlian |

### 1.3 Seksi 01 — Angka

| no | file/slot | lama ID | baru ID | baru EN | aksi | alasan |
|---|---|---|---|---|---|---|
| 15 | `#s-subdial .sh-k` | SUBDIAL · EMPAT REGISTER | ANGKA KUNCI | KEY FIGURES | ganti | label fungsional, tanpa nama bagian jam |
| 16 | `#s-subdial .h2` | Empat angka, empat register. | Empat angka untuk rekruter. | Four numbers for recruiters. | ganti | menyebut untuk siapa blok ini |
| 17 | `#s-subdial .sh-lead` | Setiap angka punya skalanya sendiri — dibaca seperti subdial: jarumnya penuh, angkanya nyata. | CCTV, perbaikan PC, IPK, dan sertifikasi MTCNA. Tiap angka menaut ke bagian rincinya. | CCTV, PC repairs, GPA, and MTCNA certification. Each figure links to the section behind it. | ganti | isi angkanya, bukan cara membaca subdial |

### 1.4 Seksi 02 — Pengalaman

| no | file/slot | lama ID | baru ID | baru EN | aksi | alasan |
|---|---|---|---|---|---|---|
| 18 | `#s-pengalaman .sh-k` | MOUVEMENT · JEMBATAN &amp; RODA GIGI | PENGALAMAN | EXPERIENCE | ganti | judul seksi = isi seksi |
| 19 | `#s-pengalaman .h2` | Dua jembatan, dua posisi. | Pengalaman kerja. | Work experience. | ganti | — |
| 20 | `#s-pengalaman .sh-lead` | Jembatan menahan poros roda gigi. Angkat jembatannya — tiap posisi menampilkan beban yang ditahan. | Dua posisi di Makassar: Prima Karya sejak Des 2025, dan PT Sinar Galesong Pratama (Okt–Des 2024). | Two roles in Makassar: Prima Karya since Dec 2025, and PT Sinar Galesong Pratama (Oct–Dec 2024). | ganti | fakta dari kartu di bawahnya, tanpa cara kerja jembatan |
| 21 | `.mv-cap` | MOUVEMENT CAL. DSR-01 · 4 ROUES | CAL. DSR-01 · 4 RODA | CAL. DSR-01 · 4 WHEELS | ganti | caption teknis; "roues" Prancis → kata yang dibaca |

### 1.5 Seksi 03 — Keahlian

| no | file/slot | lama ID | baru ID | baru EN | aksi | alasan |
|---|---|---|---|---|---|---|
| 22 | `#s-keahlian .sh-k` | ROUAGE &amp; RUBIS · RODA GIGI &amp; PERMATA | KEAHLIAN | SKILLS | ganti | — |
| 23 | `#s-keahlian .h2` | Satu rubis untuk tiap keahlian. | Keahlian teknis. | Technical skills. | ganti | — |
| 24 | `#s-keahlian .sh-lead` | 19 rubis, 4 roda. Pilih rubisnya — komplikasi dan jembatan yang memakai keahlian itu ikut tersorot. | 19 keahlian dalam 4 kelompok: IT support, server &amp; jaringan, pemrograman, dan database. | 19 skills in four groups: IT support, servers &amp; networking, programming, and databases. | ganti | instruksi "pilih rubisnya" pindah ke baris status (§2 baris 30) |
| 25 | `.grp-n` (4 grup) | 06 RUBIS | 06 KEAHLIAN | 06 SKILLS | ganti | angka yang sama, satuan yang dibaca |
| 26 | `.sk-cap` | 4 roda · 19 rubis = 19 keahlian | 19 keahlian | 19 skills | ganti | persamaan 4 roda = 4 kelompok tidak perlu diulang di caption |
| 27 | `#skillStat` kosong (`kaliber.js` `skillStatus`) | Pilih satu rubis untuk menyorot komplikasi &amp; jembatan yang memakainya | Klik keahlian untuk menyorot proyek yang memakainya | Click a skill to highlight the projects that use it | ganti | satu baris; istilah "rubis/jembatan" → yang benar-benar disorot |
| 28 | `#skillStat` terisi (`kaliber.js` `skillStatus`) | … komplikasi · … jembatan disorot | … proyek · … pengalaman kerja | … projects · … work experience | ganti | sama: sebut yang disorot |

### 1.6 Seksi 04 — Proyek

| no | file/slot | lama ID | baru ID | baru EN | aksi | alasan |
|---|---|---|---|---|---|---|
| 29 | `#s-komplikasi .sh-k` | COMPLICATIONS · ENAM PROYEK | PROYEK | PROJECTS | ganti | — |
| 30 | `#s-komplikasi .h2` | Enam komplikasi. | Enam proyek. | Six projects. | ganti | — |
| 31 | `#s-komplikasi .sh-lead` | Setiap proyek menambah fungsi, bukan hiasan — seperti komplikasi pada movement. Pilih kelompoknya, lalu buka lembarnya. | POS resto, pemantau PC, keuangan Android, telemetri F1, detektor kemiripan kode, dan situs ini. Keenamnya punya repo publik. | Restaurant POS, PC monitor, Android finance, F1 telemetry, code similarity, and this site. All six have public repos. | ganti | daftar isi nyata; klaim "bukan hiasan" dan instruksi filter dibuang |
| 32 | `.flt-l` (2 tempat) | FILTRE | FILTER | FILTER | ganti | ejaan Inggris yang sama untuk kedua bahasa |
| 33 | `.flt-status` (`gen.py` ×2 + `kaliber.js`) | 6 komplikasi ditampilkan · filter Semua | 6 proyek ditampilkan · filter Semua | 6 projects shown · filter All | ganti | — |
| 34 | `.pc-f` tombol | Lembar | Detail | Details | ganti | "lembar" istilah internal; tombol = buka detail |
| 35 | loupe hover (`kaliber.js` `lpHTML`) | Klik untuk membuka lembar | Klik untuk membuka detail | Click to open details | ganti | — |

### 1.7 Seksi 05 — Sertifikat

| no | file/slot | lama ID | baru ID | baru EN | aksi | alasan |
|---|---|---|---|---|---|---|
| 36 | `#s-sertifikat .sh-k` | CERTIFICATS · SERTIFIKAT KEASLIAN | SERTIFIKAT | CERTIFICATES | ganti | — |
| 37 | `#s-sertifikat .h2` | Bernomor seri, bisa diperiksa. | Lima sertifikat, semua ada PDF-nya. | Five certificates, all with PDFs. | ganti | angka + fakta yang bisa langsung dicek |
| 38 | `#s-sertifikat .sh-lead` | Nomor seri hanya ditulis kalau memang ada — MTCNA 2602NA6309. Sisanya menyebut berkas PDF-nya apa adanya. | MTCNA 2602NA6309, EF SET C1 (66/100), Oracle Academy, Digitalent VSGA, dan Prokerna. | MTCNA 2602NA6309, EF SET C1 (66/100), Oracle Academy, Digitalent VSGA, and Prokerna. | ganti | menyebut kelima sertifikatnya; penjelasan aturan nomor seri dibuang |
| 39 | `.cert-k .cert-tp` (5 kartu) | SERTIFIKAT KEASLIAN | SERTIFIKAT | CERTIFICATE | ganti | — |
| 40 | `dt` kartu sertifikat | SÉRIE | SERIAL | SERIAL | ganti | sama untuk kedua bahasa (markup bersama) |
| 41 | `dt` kartu sertifikat | BERKAS | BERKAS | FILE | ganti | pakai `L('BERKAS','FILE')` (lihat §3.4) |

### 1.8 Seksi 06 — Pendidikan &amp; bahasa

| no | file/slot | lama ID | baru ID | baru EN | aksi | alasan |
|---|---|---|---|---|---|---|
| 42 | `#s-pelat .sh-k` | PLATINES · PELAT GRAFIT | PENDIDIKAN &amp; BAHASA | EDUCATION &amp; LANGUAGES | ganti | — |
| 43 | `#s-pelat .h2` | Terukir di pelat. | Pendidikan dan bahasa. | Education and languages. | ganti | — |
| 44 | `#s-pelat .sh-lead` | Pendidikan dan bahasa: dua baris yang tidak berubah sejak awal. | S1 Informatika, IPK 3.61. Inggris C1, skor EF SET 66/100. | Bachelor of Informatics, GPA 3.61. English C1, EF SET score 66/100. | ganti | angka nyata, bukan komentar tentang baris yang tidak berubah |
| 45 | `.plate-k` pelat 1 | FORMASI | PENDIDIKAN | EDUCATION | ganti | — |
| 46 | `.plate-k` pelat 2 | LANGUES | BAHASA | LANGUAGES | ganti | tadinya Prancis, satu bahasa untuk dua halaman |

### 1.9 Seksi 07 — Kontak

| no | file/slot | lama ID | baru ID | baru EN | aksi | alasan |
|---|---|---|---|---|---|---|
| 47 | `#s-kontak .sh-k` | REGISTRE &amp; REMONTOIR · KONTAK | KONTAK | CONTACT | ganti | — |
| 48 | `#s-kontak .h2` | Kartu registrasi &amp; angin. | Email, CV, dan GitHub. | Email, CV, and GitHub. | ganti | menyebut isi panel di bawahnya |
| 49 | `#s-kontak .sh-lead` | Kartu jaminan untuk pekerjaan IT support, jaringan, dan pengembangan web. Réserve di kanan = posisi gulirmu — diputar oleh mahkota di kanan atas. | Terbuka untuk pekerjaan on-call dan proyek. Makassar, Sulawesi Selatan. | Open to on-call work and projects. Makassar, South Sulawesi. | ganti | status + lokasi; instruksi gulir dibuang |
| 50 | `.regc-k` | CARTE DE REGISTRE · DSR-01 | KARTU KONTAK · DSR-01 | CONTACT CARD · DSR-01 | ganti | — |
| 51 | `regc-d dt` | CODE | GITHUB | GITHUB | ganti | nilainya tautan GitHub |
| 52 | `regc-d dt` | LIEU | LOKASI | LOCATION | ganti | pakai `L()` |
| 53 | `regc-d dt` | STATUT | STATUS | STATUS | ganti | ejaan |
| 54 | `.wind-k` | REMONTOIR · RÉSERVE | POSISI GULIR | SCROLL POSITION | ganti | panel ini memang penunjuk posisi gulir |
| 55 | `.wind-p` | Réserve = posisi gulir halaman ini. Mahkota di kanan atas memutar halaman (seret naik/turun, atau panah atas/bawah saat fokus). Tombol di bawah: jalur sentuh &amp; tanpa gerak. | — | — | **hapus** | blok instruksi 2–3 baris; label + angka % + tombol sudah menjelaskan diri |
| 56 | `.wind-a` tombol 1 | Putar +10% | Gulir +10% | Scroll +10% | ganti | "putar" → aksi yang benar-benar terjadi |

### 1.10 Halaman Proyek (`/proyek/`, `/en/projects/`)

| no | file/slot | lama ID | baru ID | baru EN | aksi | alasan |
|---|---|---|---|---|---|---|
| 57 | `.vhead .kicker` | FICHE TECHNIQUE · COMPLICATIONS | DAFTAR PROYEK | PROJECT LIST | ganti | — |
| 58 | `.vhead .h1` | Enam komplikasi. | Enam proyek. | Six projects. | ganti | — |
| 59 | `.vhead .lead` | Daftar lengkap seperti lembar spesifikasi movement: setiap proyek adalah komplikasi yang menambah fungsi, bukan hiasan. Filter untuk memilih kelompoknya, lalu buka lembar tiap proyek. | Dari aplikasi kasir sampai situs ini sendiri. Klik nama proyek untuk membuka detailnya. | From a cashier app to this site itself. Click a project name to open its details. | ganti | satu baris instruksi karena nama proyek berupa tombol |
| 60 | `th` kolom tabel | Komplikasi / Proyek | Proyek | Project | ganti | — |
| 61 | `td data-th` (mobile) | Komplikasi / Complication | Proyek / Project | Proyek / Project | ganti | — |

### 1.11 Halaman CV (`/cv/`, `/en/cv/`)

| no | file/slot | lama ID | baru ID | baru EN | aksi | alasan |
|---|---|---|---|---|---|---|
| 62 | `.vhead .kicker` | FICHE TECHNIQUE · CAL. DSR-01 | CAL. DSR-01 | CAL. DSR-01 | ganti | label teknis tinggal; tidak mengulang h1 |
| 63 | `.vhead .h1` | Spesifikasi kaliber. | Curriculum vitae. | Curriculum vitae. | ganti | — |
| 64 | `.vhead .lead` | Satu halaman, setara lembar CV: identitas, pengalaman, komplikasi terpilih, sertifikat, pelat pendidikan, dan kontak. | Identitas, pengalaman, proyek, sertifikat, pendidikan, dan kontak dalam satu halaman. | Identity, experience, projects, certificates, education, and contact on one page. | ganti | — |
| 65 | `cvspec dt` | CALIBRE | NAMA | NAME | ganti | label Prancis → yang dibaca perekrut |
| 66 | `cvspec dt` | FONCTION | PERAN | ROLE | ganti | — |
| 67 | `cvspec dt` | RUBIS | KEAHLIAN | SKILLS | ganti | nilainya 19 = jumlah keahlian |
| 68 | `cvspec` baris `FRÉQUENCE / 28 800 A/h · 4 Hz` | FRÉQUENCE · 28 800 A/h · 4 Hz | — | — | **hapus** | satu-satunya baris tanpa padanan fakta di CV |
| 69 | `cvspec dt` | CERTIFICATION | SERTIFIKASI | CERTIFICATION | ganti | — |
| 70 | `cvspec dt` | GARANTIE | BERLAKU | VALID | ganti | nilainya masa berlaku MTCNA |
| 71 | `cvspec dt` | FORMATION | PENDIDIKAN | EDUCATION | ganti | — |
| 72 | `cvspec dt` | ORIGINE | LOKASI | LOCATION | ganti | — |
| 73 | `cvspec dt` | CONTACT | KONTAK | CONTACT | ganti | — |
| 74 | `h2` bagian proyek | Komplikasi terpilih | Proyek terpilih | Selected projects | ganti | — |
| 75 | `cv` baris seri sertifikat | · SÉRIE 2602NA6309 | · SERI 2602NA6309 | · SERIAL 2602NA6309 | ganti | pakai `L()` |

### 1.12 Palette pencarian (`pdata`)

| no | file/slot | lama ID | baru ID | baru EN | aksi | alasan |
|---|---|---|---|---|---|---|
| 76 | label view CV | Fiche CV | CV | CV | ganti | cocok dengan menu |
| 77 | label seksi palette (7 entri) | Subdial — 4 angka · Jembatan &amp; roda gigi — pengalaman · Rubis — keahlian · Komplikasi — proyek · Sertifikat keaslian · Pelat grafit — pendidikan, bahasa · Registre &amp; remontoir — kontak | Angka kunci · Pengalaman kerja · Keahlian · Proyek · Sertifikat · Pendidikan &amp; bahasa · Kontak | Key figures · Work experience · Skills · Projects · Certificates · Education &amp; languages · Contact | ganti | hasil pencarian harus memakai kata yang ada di halaman |

### 1.13 Halaman error 403–503

Judul (`ti`), paragraf (`pi`), dan deskripsi jarum (`si`/`se`) diganti; angka dan mekanik jam tidak.

| no | file/slot | lama ID | baru ID | baru EN | aksi | alasan |
|---|---|---|---|---|---|---|
| 78 | `ERR_CODES` 404 | Kaliber tidak ditemukan. · Alamat yang kamu buka tidak ada di katalog kaliber. Jarum berhenti di detik yang tidak pernah terpasang. | Tidak ditemukan. · Alamat ini tidak ada di situs. Mungkin salah ketik, atau halamannya sudah pindah. | Page not found. · This address is not on the site. It may be a typo, or the page has moved. | ganti | h1 satu baris di 390 (batas ±24 karakter) |
| 79 | `ERR_CODES` 403 | Kaca terkunci. · Kaliber ini ada di katalog, tetapi tidak dibuka untukmu. Memutar mahkota tidak akan menolong. | Akses ditolak. · Halaman ini ada, tapi tidak dibuka untuk umum. | Access denied. · This page exists, but it is not open to the public. | ganti | — |
| 80 | `ERR_CODES` 410 | Kaliber ditarik dari katalog. · Halaman ini pernah dibuat, lalu ditarik dari katalog dan tidak diproduksi lagi. | Halaman sudah dihapus. · Halaman ini pernah ada dan sekarang sudah dihapus permanen. | Page removed. · This page used to exist and has now been removed for good. | ganti | — |
| 81 | `ERR_CODES` 500 | Roda keseimbangan pecah. · Permintaanmu sampai ke situs, tetapi mesin di dalam gagal menyelesaikan satu beat pun. | Kesalahan di server. · Permintaanmu sampai ke situs, tapi server gagal memprosesnya. Coba lagi sebentar lagi. | Server error. · Your request reached the site, but the server failed to process it. Try again in a moment. | ganti | — |
| 82 | `ERR_CODES` 502 | Jembatan tidak menjawab. · Situs menerima permintaan, tetapi tidak ada jawaban dari bagian di belakangnya. | Server tidak menjawab. · Situs menerima permintaan, tapi layanan di belakangnya tidak memberi jawaban. | Server not responding. · The site received the request, but the service behind it gave no answer. | ganti | — |
| 83 | `ERR_CODES` 503 | Mainspring kendor. · Situs sedang dirawat atau kelebihan muatan. Coba lagi beberapa menit. | Situs tidak tersedia. · Situs sedang dirawat atau kelebihan beban. Coba lagi beberapa menit. | Site unavailable. · The site is under maintenance or overloaded. Try again in a few minutes. | ganti | "Situs sedang tidak tersedia." gagal 1 baris di 390; dipendekkan |
| 84 | `ERR_CODES` `si`/`se` | jarum detik berhenti di nol · kaca terkunci rapat · ditarik dari katalog · roda keseimbangan pecah · jembatan diam · angin habis | jarum detik berhenti di nol · kaca terkunci rapat · ditarik dari katalog · mesin berhenti mendadak · tidak ada jawaban · mesin kehabisan tenaga | second hand stops at zero · caseback locked shut · withdrawn from the catalogue · movement stopped dead · no answer · movement out of power | ganti | baris status `#erState` tetap menyebut keadaan mesin, tanpa istilah yang tidak dikenal |
| 85 | `#replay` tombol | Putar ulang mesin | Putar ulang animasi | Replay animation | ganti | tombol ini memutar ulang animasi, bukan mesin |
| 86 | `.er-note` | Satu templat untuk 403, 404, 410, 500, 502, 503 — pilih kodenya di atas atau pakai ?code=404. | — | — | **hapus** | catatan pengembang, bukan untuk pengunjung |
| 87 | footer error `SHEET 00 · …` | GALAT KALIBER | HALAMAN GALAT | ERROR PAGE | ganti | — |
| 88 | `kaliber-err.js` `stateText` awalan | macet di beat 0X/08 | berhenti di langkah 0X/08 | stopped at step 0X/08 | ganti | "beat" → "langkah" |
| 89 | `kaliber-err.js` saat replay | memutar ulang mesin… | menjalankan ulang… | restarting… | ganti | — |

### 1.14 JavaScript lain (`assets/js/kaliber.js`)

| no | file/slot | lama ID | baru ID | baru EN | aksi | alasan |
|---|---|---|---|---|---|---|
| 90 | `#resMini` di header (`scrollFx`) | RÉS 0% | 0% | 0% | ganti | angka persen saja; labelnya sudah ada di panel §2 baris 54 |
| 91 | `.flt-status` dinamis (`applyFilter`) | 6 komplikasi ditampilkan · filter Semua | 6 proyek ditampilkan · filter Semua | 6 projects shown · filter All | ganti | sama dengan baris 33 |
| 92 | `data-copymsg` dialog proyek | Tautan lembar disalin | Tautan disalin | Link copied | ganti | — |
| 93 | dialog sertifikat (`openCert`) | sertifikat terdaftar | sertifikat | certificate | ganti | — |

---

## 2. String siap tempel — `tools/gen.py`

Semua entri memakai helper `L('id','en')` yang sudah ada. Teks di bawah **persis** seperti yang harus masuk (entity apa adanya).

### 2.1 PAGES (judul tab, baris 40–65)

```python
    ("index.html", "id", "home",
     "Muhammad Dasril Asdar — Teknisi Jaringan & Infrastruktur",
     ...
    ("en/index.html", "en", "home",
     "Muhammad Dasril Asdar — Network & Infrastructure Technician",
     ...
    ("proyek/index.html", "id", "proyek",
     "Proyek — Muhammad Dasril Asdar",
     ...
    ("en/projects/index.html", "en", "proyek",
     "Projects — Muhammad Dasril Asdar",
     ...
    ("cv/index.html", "id", "cv",
     "CV — Muhammad Dasril Asdar",
     ...
    ("en/cv/index.html", "en", "cv",
     "CV — Muhammad Dasril Asdar",
```

### 2.2 header (`header_html`, baris 577 & 582)

```html
data-ai="Cari di situs (Ctrl+K)" data-ae="Search the site (Ctrl+K)" aria-label="Cari di situs (Ctrl+K)"
```
```html
data-ai="Mahkota &mdash; gulir halaman dengan panah atas/bawah" data-ae="Crown &mdash; scroll the page with arrow up/down" aria-label="Mahkota &mdash; gulir halaman dengan panah atas/bawah"
```

### 2.3 hero (`hero_html`)

```python
    lead_i = ('Muhammad Dasril Asdar &mdash; teknisi jaringan &amp; infrastruktur di Makassar. 100+ titik CCTV terpasang, '
              '20&ndash;40 kasus PC ditangani, dan homelab sendiri yang menyala 24/7.')
    lead_e = ('Muhammad Dasril Asdar &mdash; network &amp; infrastructure technician in Makassar. 100+ CCTV endpoints installed, '
              '20&ndash;40 PC repair cases handled, and a homelab that runs 24/7.')
```
```html
<h1 class="h1 split">{L('Teknisi jaringan, <em>penulis kode.</em>', 'Network tech, <em>code writer.</em>')}</h1>
```
```html
<a class="btn btn-pri" href="#s-komplikasi">{L('Lihat proyek', 'See projects')} <span class="arr" aria-hidden="true">&rarr;</span></a>
<a class="btn" href="{page_url('cv', lang)}" data-goto="cv">{L('Lihat CV', 'View CV')}</a>
```
Hapus baris `<p class="dialhint">…</p>` seluruhnya.

### 2.4 kepala seksi (pola yang sama untuk 01–07)

```html
<!-- 01 -->
<p class="sh-k">{L('ANGKA KUNCI', 'KEY FIGURES')}</p>
<h2 class="h2 split">{L('Empat angka untuk rekruter.', 'Four numbers for recruiters.')}</h2>
<p class="sh-lead">{L('CCTV, perbaikan PC, IPK, dan sertifikasi MTCNA. Tiap angka menaut ke bagian rincinya.', 'CCTV, PC repairs, GPA, and MTCNA certification. Each figure links to the section behind it.')}</p>

<!-- 02 -->
<p class="sh-k">{L('PENGALAMAN', 'EXPERIENCE')}</p>
<h2 class="h2 split">{L('Pengalaman kerja.', 'Work experience.')}</h2>
<p class="sh-lead">{L('Dua posisi di Makassar: Prima Karya sejak Des 2025, dan PT Sinar Galesong Pratama (Okt&ndash;Des 2024).', 'Two roles in Makassar: Prima Karya since Dec 2025, and PT Sinar Galesong Pratama (Oct&ndash;Dec 2024).')}</p>

<!-- 03 -->
<p class="sh-k">{L('KEAHLIAN', 'SKILLS')}</p>
<h2 class="h2 split">{L('Keahlian teknis.', 'Technical skills.')}</h2>
<p class="sh-lead">{L('19 keahlian dalam 4 kelompok: IT support, server &amp; jaringan, pemrograman, dan database.', '19 skills in four groups: IT support, servers &amp; networking, programming, and databases.')}</p>

<!-- 04 -->
<p class="sh-k">{L('PROYEK', 'PROJECTS')}</p>
<h2 class="h2 split">{L('Enam proyek.', 'Six projects.')}</h2>
<p class="sh-lead">{L('POS resto, pemantau PC, keuangan Android, telemetri F1, detektor kemiripan kode, dan situs ini. Keenamnya punya repo publik.', 'Restaurant POS, PC monitor, Android finance, F1 telemetry, code similarity, and this site. All six have public repos.')}</p>

<!-- 05 -->
<p class="sh-k">{L('SERTIFIKAT', 'CERTIFICATES')}</p>
<h2 class="h2 split">{L('Lima sertifikat, semua ada PDF-nya.', 'Five certificates, all with PDFs.')}</h2>
<p class="sh-lead">{L('MTCNA 2602NA6309, EF SET C1 (66/100), Oracle Academy, Digitalent VSGA, dan Prokerna.', 'MTCNA 2602NA6309, EF SET C1 (66/100), Oracle Academy, Digitalent VSGA, and Prokerna.')}</p>

<!-- 06 -->
<p class="sh-k">{L('PENDIDIKAN &amp; BAHASA', 'EDUCATION &amp; LANGUAGES')}</p>
<h2 class="h2 split">{L('Pendidikan dan bahasa.', 'Education and languages.')}</h2>
<p class="sh-lead">{L('S1 Informatika, IPK 3.61. Inggris C1, skor EF SET 66/100.', 'Bachelor of Informatics, GPA 3.61. English C1, EF SET score 66/100.')}</p>

<!-- 07 -->
<p class="sh-k">{L('KONTAK', 'CONTACT')}</p>
<h2 class="h2 split">{L('Email, CV, dan GitHub.', 'Email, CV, and GitHub.')}</h2>
<p class="sh-lead">{L('Terbuka untuk pekerjaan on-call dan proyek. Makassar, Sulawesi Selatan.', 'Open to on-call work and projects. Makassar, South Sulawesi.')}</p>
```

### 2.5 seksi 02 — caption movement

```html
<p class="mv-cap"><span>CAL. DSR-01 &middot; {L('4 RODA', '4 WHEELS')}</span><b>01 &mdash; 02</b></p>
```

### 2.6 seksi 03 — grup &amp; caption

```html
<span class="grp-n tnum">{len(items):02d} {L('KEAHLIAN', 'SKILLS')}</span>
```
```html
<p class="sk-cap">{L('19 keahlian', '19 skills')}</p>
```

### 2.7 seksi 04 — filter, tombol kartu

```html
<span class="flt-l">FILTER</span>
```
```html
<span class="flt-status" role="status" aria-live="polite">{L('6 proyek ditampilkan &middot; filter Semua', '6 projects shown &middot; filter All')}</span>
```
```html
<button class="btn btn-sm" type="button" data-open="{p['slug']}">{L('Detail', 'Details')} <span class="arr" aria-hidden="true">&rarr;</span></button>
```

### 2.8 seksi 05 — kartu sertifikat

```html
<p class="cert-k"><span>{c['k']}</span><span class="cert-tp">{L('SERTIFIKAT', 'CERTIFICATE')}</span></p>
```
```python
        d = f'<div><dt>SERIAL</dt><dd class="tnum">{c["serial"]}</dd></div>' if c['serial'] else '<div><dt>SERIAL</dt><dd class="none">&mdash;</dd></div>'
        files = ' &middot; '.join(fn for fn, _a, _b in c['links'])
        d += f'<div><dt>{L("BERKAS", "FILE")}</dt><dd class="fn">{files}</dd></div>'
```

### 2.9 seksi 06 — pelat

```html
<p class="plate-k">{L('PENDIDIKAN', 'EDUCATION')}</p>
```
```html
<p class="plate-k">{L('BAHASA', 'LANGUAGES')}</p>
```

### 2.10 seksi 07 — kartu kontak &amp; panel gulir

```html
<p class="regc-k">{L('KARTU KONTAK', 'CONTACT CARD')} &middot; <span class="tnum">DSR-01</span></p>
```
```html
        <div><dt>GITHUB</dt><dd><a class="lnk" href="{GH}" target="_blank" rel="noopener">github.com/LIinz27 <span class="arr up" aria-hidden="true">&#8599;</span></a></dd></div>
        <div><dt>{L('LOKASI', 'LOCATION')}</dt><dd>{L('Makassar, Sulawesi Selatan', 'Makassar, South Sulawesi')}</dd></div>
        <div><dt>{L('STATUS', 'STATUS')}</dt><dd><i class="dot" aria-hidden="true"></i>{L('Tersedia &mdash; on-call &amp; proyek', 'Available &mdash; on-call &amp; projects')}</dd></div>
```
```html
<p class="wind-k">{L('POSISI GULIR', 'SCROLL POSITION')}</p>
```
Hapus baris `<p class="wind-p">…</p>` seluruhnya.

```html
        <button class="btn btn-sm" type="button" id="wind10">{L('Gulir +10%', 'Scroll +10%')}</button>
        <button class="btn btn-sm" type="button" id="windEnd">{L('Ke akhir', 'To the end')}</button>
        <button class="btn btn-sm" type="button" id="windTop">{L('Ke atas', 'To the top')}</button>
```

### 2.11 halaman Proyek (`proyek_view`)

```html
    <p class="kicker">{L('DAFTAR PROYEK', 'PROJECT LIST')}</p>
    <h1 class="h1 split">{L('Enam proyek.', 'Six projects.')}</h1>
    <p class="lead">{L('Dari aplikasi kasir sampai situs ini sendiri. Klik nama proyek untuk membuka detailnya.', 'From a cashier app to this site itself. Click a project name to open its details.')}</p>
```
```html
  <td data-th="Proyek / Project">…</td>
```
```html
<th>{L('Proyek', 'Project')}</th>
```

### 2.12 halaman CV (`cv_view`)

```html
    <p class="kicker">CAL. DSR-01</p>
    <h1 class="h1 split">{L('Curriculum vitae.', 'Curriculum vitae.')}</h1>
    <p class="lead">{L('Identitas, pengalaman, proyek, sertifikat, pendidikan, dan kontak dalam satu halaman.', 'Identity, experience, projects, certificates, education, and contact on one page.')}</p>
```
```html
        <div><dt>{L('NAMA', 'NAME')}</dt><dd>Muhammad Dasril Asdar</dd></div>
        <div><dt>{L('PERAN', 'ROLE')}</dt><dd>{L('Teknisi IT Support &amp; Jaringan', 'IT support &amp; network technician')}</dd></div>
        <div><dt>{L('KEAHLIAN', 'SKILLS')}</dt><dd>19</dd></div>
        <div><dt>{L('SERTIFIKASI', 'CERTIFICATION')}</dt><dd><span class="mono">MTCNA 2602NA6309</span></dd></div>
        <div><dt>{L('BERLAKU', 'VALID')}</dt><dd>{L('Feb 2026 &mdash; Feb 2029', 'Feb 2026 &mdash; Feb 2029')}</dd></div>
        <div><dt>{L('PENDIDIKAN', 'EDUCATION')}</dt><dd>{L('S1 Informatika &middot; IPK 3.61', 'Bachelor of Informatics &middot; GPA 3.61')}</dd></div>
        <div><dt>{L('LOKASI', 'LOCATION')}</dt><dd>Makassar</dd></div>
        <div><dt>{L('KONTAK', 'CONTACT')}</dt><dd><a class="mono" href="mailto:{MAIL}">{MAIL}</a></dd></div>
```
(baris `FR&Eacute;QUENCE / 28 800 A/h &middot; 4 Hz` dihapus — lihat §4)

```html
        <h2>{L('Proyek terpilih', 'Selected projects')}</h2>
```
```python
        ser = f'<span class="mono"> &middot; {L("SERI", "SERIAL")} {c["serial"]}</span>' if c['serial'] else ''
```

### 2.13 footer &amp; overlay

```html
    <span class="sp">{L('KALIBER FIKTIF', 'FICTIONAL CALIBRE')}</span>
```
```html
  <div class="pal-box" role="dialog" aria-modal="true" aria-label="Pencarian situs / Site search">
```
```html
             aria-label="Cari di situs" data-ai="Cari di situs" data-ae="Search the site"
             placeholder="Cari bagian, proyek, keahlian, sertifikat&hellip;" data-pi="Cari bagian, proyek, keahlian, sertifikat&hellip;" data-pe="Search sections, projects, skills, certificates&hellip;"
```

### 2.14 `pdata` (label palette)

```python
    for vid, ti, te in (('home', 'Beranda', 'Home'), ('proyek', 'Proyek', 'Projects'), ('cv', 'CV', 'CV')):
```
```python
    secs = [('s-subdial', 'Angka kunci', 'Key figures'),
            ('s-pengalaman', 'Pengalaman kerja', 'Work experience'),
            ('s-keahlian', 'Keahlian', 'Skills'),
            ('s-komplikasi', 'Proyek', 'Projects'),
            ('s-sertifikat', 'Sertifikat', 'Certificates'),
            ('s-pelat', 'Pendidikan & bahasa', 'Education & languages'),
            ('s-kontak', 'Kontak', 'Contact')]
```

### 2.15 `ERR_CODES` (halaman 403–503)

```python
ERR_CODES = [
    dict(code='404', ti='Tidak ditemukan.', te='Page not found.',
         pi='Alamat ini tidak ada di situs. Mungkin salah ketik, atau halamannya sudah pindah.',
         pe='This address is not on the site. It may be a typo, or the page has moved.',
         si='jarum detik berhenti di nol', se='second hand stops at zero',
         beat=0, secDeg=0, escDeg=0, forkDeg=-8),
    dict(code='403', ti='Akses ditolak.', te='Access denied.',
         pi='Halaman ini ada, tapi tidak dibuka untuk umum.',
         pe='This page exists, but it is not open to the public.',
         si='kaca terkunci rapat', se='caseback locked shut',
         beat=2, secDeg=42, escDeg=24, forkDeg=8),
    dict(code='410', ti='Halaman sudah dihapus.', te='Page removed.',
         pi='Halaman ini pernah ada dan sekarang sudah dihapus permanen.',
         pe='This page used to exist and has now been removed for good.',
         si='ditarik dari katalog', se='withdrawn from the catalogue',
         beat=3, secDeg=180, escDeg=36, forkDeg=-8),
    dict(code='500', ti='Kesalahan di server.', te='Server error.',
         pi='Permintaanmu sampai ke situs, tapi server gagal memprosesnya. Coba lagi sebentar lagi.',
         pe='Your request reached the site, but the server failed to process it. Try again in a moment.',
         si='mesin berhenti mendadak', se='movement stopped dead',
         beat=4, secDeg=90, escDeg=48, forkDeg=8),
    dict(code='502', ti='Server tidak menjawab.', te='Server not responding.',
         pi='Situs menerima permintaan, tapi layanan di belakangnya tidak memberi jawaban.',
         pe='The site received the request, but the service behind it gave no answer.',
         si='tidak ada jawaban', se='no answer',
         beat=5, secDeg=270, escDeg=60, forkDeg=-8),
    dict(code='503', ti='Situs tidak tersedia.', te='Site unavailable.',
         pi='Situs sedang dirawat atau kelebihan beban. Coba lagi beberapa menit.',
         pe='The site is under maintenance or overloaded. Try again in a few minutes.',
         si='mesin kehabisan tenaga', se='movement out of power',
         beat=6, secDeg=312, escDeg=72, forkDeg=8),
]
```
Perhatikan: `ti` dan `pi` masuk ke HTML **tanpa** escape (baris 1270–1271 `error_doc`), jadi jangan pakai `&`, `<`, atau apostrof mentah di dalamnya. Semua nilai di atas aman.

### 2.16 `error_doc`

```html
<button class="btn" type="button" id="replay">{ic('replay')}{L('Putar ulang animasi', 'Replay animation')}</button>
```
Hapus baris `<p class="er-note">…</p>` (baris 1283).

```html
<span><b>SHEET 00</b> &middot; {L('HALAMAN GALAT', 'ERROR PAGE')}</span>
```
```html
<span class="sp">{L('KALIBER FIKTIF', 'FICTIONAL CALIBRE')}</span>
```

---

## 3. String siap tempel — `assets/js/kaliber.js`

```js
// scrollFx() — baris 310
if (RMINI) RMINI.textContent = pct + '%';

// skillStatus() — baris 486–488
      st.innerHTML = '<i class="dot" aria-hidden="true"></i><span>' +
        (S.lang === 'id' ? 'Klik keahlian untuk menyorot proyek yang memakainya'
          : 'Click a skill to highlight the projects that use it') + '</span>';

// skillStatus() — baris 492–494
    st.innerHTML = '<i class="dot" aria-hidden="true"></i><span><b>' + m.p.length + '</b> ' +
      (S.lang === 'id' ? 'proyek' : 'projects') + ' \u00b7 <b>' + m.j.length + '</b> ' +
      (S.lang === 'id' ? 'pengalaman kerja' : 'work experience') + '</span>';

// applyFilter() — baris 472
      el.textContent = S.lang === 'id' ? (n + ' proyek ditampilkan \u00b7 filter ' + label) : (n + ' projects shown \u00b7 filter ' + label);

// lpHTML() — baris 411
      '<p class="lp-h">' + (L === 'id' ? 'Klik untuk membuka detail' : 'Click to open details') + ' \u2192</p></div>';

// openProj() — baris 549 (data-copymsg)
data-copymsg="' + (L === 'id' ? 'Tautan disalin' : 'Link copied') + '"

// openCert() — baris 571
      '<p class="d-k">' + c.k + ' \u00b7 ' + (L === 'id' ? 'sertifikat' : 'certificate') + '</p>' +
```

## 4. String siap tempel — `assets/js/kaliber-err.js`

```js
// stateText() — baris 44
    var pre = ST.lang === 'id' ? ('berhenti di langkah 0' + c.beat + '/08') : ('stopped at step 0' + c.beat + '/08');

// replay() — baris 57
    if (E.state) E.state.textContent = ST.lang === 'id' ? 'menjalankan ulang\u2026' : 'restarting\u2026';
```

---

## 5. Elemen / pembungkus yang ikut dihapus

| # | apa | di mana | catatan penerapan |
|---|---|---|---|
| D-1 | `<p class="dialhint">…</p>` | `gen.py` `hero_html` (baris 615) | tidak ada JS yang merujuk `.dialhint`; CSS `.dialhint` (baris 195) jadi yatim → boleh dihapus |
| D-2 | `<p class="wind-p">…</p>` | `gen.py` `sections_html` seksi 07 (baris 858) | tidak ada JS; CSS `.wind-p` (baris 436) yatim → boleh dihapus |
| D-3 | `<p class="er-note">…</p>` | `gen.py` `error_doc` (baris 1283) | ikut hilang dari 6 halaman error; CSS `.er-note` (baris 547) yatim → hapus |
| D-4 | baris `FR&Eacute;QUENCE / 28 800 A/h · 4 Hz` | `gen.py` `cv_view` (baris 949) | satu `<div>` di dalam `<dl class="cvspec">`; tidak ada JS |

**Efek samping tata letak yang harus diurus (1 baris CSS):** setelah `wind-p` hilang, kartu `.wind` (flex column) menyisakan ruang kosong di bawah tombol karena grid `.reg` menyamakan tinggi kartu. Tambahkan di `kaliber.css`:

```css
.wind-a{margin-top:auto;padding-top:14px}
```
(ganti `.wind-a{…margin-top:14px}` yang ada; tombol jadi menempel di dasar kartu). Alternatif: `.reg{align-items:start}` — kartu kanan tidak ikut melar. Pilihan pertama mempertahankan dua kartu sama tinggi.

**Tidak perlu diubah:** `#resMini` tetap ada di header, hanya isinya sekarang `0%` (lihat §1.14 no. 90).

---

## 6. String faktual yang TIDAK disentuh

Semua ini sengaja dibiarkan persis seperti di repo — jangan ikut "dirapikan":

- **Identitas**: Muhammad Dasril Asdar, Makassar, Sulawesi Selatan, `dasril.hasdar27@gmail.com`, `github.com/LIinz27`, `cv-dasril-2026-12.pdf`.
- **Hero `.facts`**: `MTCNA 2602NA6309`, `IPK 3.61 · S1 Informatika`, `MAKASSAR · aktif sejak Des 2025`.
- **STATS**: keempat kartu — angka (`100+`, `20–40`, `3.61`, `MTCNA`), kicker (`TITIK · CCTV`, `KASUS PC`, `IPK / 4.00`, `NO. 2602NA6309`), deskripsi, tautan (kecuali S-03, §1.2 no. 14).
- **JOBS**: `Prima Karya` (Des 2025 — sekarang, Makassar, AKTIF) dan `PT Sinar Galesong Pratama` (Okt — Des 2024, Makassar, SELESAI), peran, dan 5 bullet-nya.
- **SKILLS**: 4 nama grup, 19 nama keahlian, pemetaan `SKILL_MAP`.
- **PROJECTS**: nama, tahun, peran, deskripsi pendek (`si`/`se`), deskripsi panjang (`li`/`le`), `wi`/`we` (kalimat komplikasi), repo, stack, kategori, dan nama komplikasi (`comp`: *Réserve de marche*, *Chronographe*, *Quantième perpétuel*, *Foudroyante*, *Tourbillon*, *Répétition minutes*) — nama komplikasi tetap sebagai label mekanis kartu.
- **CERTS**: kelima sertifikat, nomor seri `2602NA6309`, tahun, nama berkas PDF, label tombol `Lihat PDF` / `View PDF`.
- **CV_SUM / CV_SUM_EN**, `CV_PROJ` (5 proyek + catatan), `JOBS` di CV, `S1 Informatika … IPK 3.61 / 4.00`, `SMK Muhammadiyah 2 Bontoala`, `Skripsi: Code-Turnitin`, `Indonesia 100`, `Inggris 66`, `EF SET C1 Advanced · 66/100 (2022)`.
- **FILTERS**: `Semua/Web/Python/Android/Infrastruktur` + jumlahnya.
- **Angka kaliber dekoratif**: `19 RUBIS`, `28 800 A/h`, `4 Hz`, `CAL. DSR-01`, `SHEET 00`, `ERR 404`, `STOP`, `WITA · MAKASSAR`, `DASRIL` di dial, `01 · PRIMA KARYA / DÉS 2025 · 6 RUBIS · AKTIF`, `02 · SINAR GALESONG / OKT — DES 2024 · 2 RUBIS`, `MESIN BERHENTI · GIGI MACET`, `CALIBRE NOT FOUND`, `aria-label` ilustrasi movement (`Movement DSR-01: dua jembatan…`).
- **Meta description** keenam halaman (`PAGES[i][4]`) — tidak diubah.
- **Kunci keyboard**: `Ctrl K`, `↑↓ pilih`, `Enter buka`, `Esc tutup`.
- **Tombol**: `Buka repo`, `Salin tautan`, `Unduh PDF`, `Kirim email`, `Unduh CV PDF`, `Kembali ke beranda`, `Back to home`, `Cari`.

---

## 7. Bukti ukur — wrap 1280 &amp; 390

Diukur dengan Chromium headless (Playwright 1.56, chromium-1259) pada salinan repo di VM103: halaman lama (sebelum patch) vs halaman setelah **seluruh** perubahan di atas diterapkan dan `tools/gen.py` dijalankan. 7 halaman (`/`, `/proyek/`, `/cv/`, `/en/`, `/en/projects/`, `/en/cv/`, `/404.html`) × 2 viewport (1280×800, 390×844) × 49 selector = **294 pengukuran slot**.

| metrik | hasil |
|---|---|
| overflow horizontal per slot (`scrollWidth > clientWidth`) | **0** dari 294 (lama: 0) |
| overflow horizontal dokumen | **0** di 14 kombinasi halaman×viewport |
| slot yang tingginya **naik** > 6 px | **3** (lihat di bawah) |
| slot yang tingginya **turun** > 6 px | 33 |
| tinggi dokumen | turun di 12 dari 14 kombinasi (mis. beranda 1280: 7602 → 7528 px; beranda 390: 12547 → 12202 px; `/en/cv/` 390: 4628 → 4521 px) |

Tiga slot yang naik (semuanya wrap paragraf/label, bukan teks terpotong):

| halaman | slot | lama | baru | kenapa |
|---|---|---|---|---|
| 1280 `/en/` | `#s-pengalaman .sh-lead` | 1 baris (25 px) | 2 baris (50 px) | versi EN menyebut kedua perusahaan + bulan; versi ID memang sudah 2 baris |
| 390 `/` | `.grp-h` grup 1 | 1 baris (27 px) | 2 baris (53 px) | "06 RUBIS" → "06 KEAHLIAN" lebih panjang; judul grup turun ke baris 2. Versi EN sudah 2 baris sejak sebelum perubahan |
| 390 `/en/` | `#s-pengalaman .sh-lead` | 2 baris | 3 baris | sama seperti baris pertama |

Batas karakter aman yang dipakai (terukur, bukan perkiraan):

| slot | lebar terukur | batas aman ID | batas aman EN | catatan |
|---|---|---|---|---|
| `.hero .h1` (1280) | 552 px, 66,5 px/baris | ≤ 2 baris; teks ≤ ~34 karakter | ≤ 2 baris; ≤ ~30 karakter | "Teknisi jaringan, penulis kode." (30) dan "Network tech, code writer." (29) → 2 baris di 1280 **dan** 390. "Network technician, code writer." (31) sudah jadi 3 baris → jangan dipakai |
| `.hero .h1` (390) | 346 px | 2 baris | 2 baris | `clamp(38px,11vw,50px)` → 42,9 px |
| `.er-t` (390) | 346 px, 30 px/baris | ≤ ~24 karakter → 1 baris | ≤ ~26 karakter | "Halaman tidak ditemukan." (25) dan "Situs sedang tidak tersedia." (27) gagal 1 baris → dipendekkan |
| `.sh-lead` (1280) | 637 px | 1 baris ≈ ≤ 62 karakter; 2 baris ≈ ≤ 130 | sama | semua lead baru ≤ 2 baris |
| `.grp-n` | — | `06 KEAHLIAN` | `06 SKILLS` | lihat catatan wrap di 390 |
| `.wind-k`, `.wind-a` | kartu 460 px | 1 baris | 1 baris | `POSISI GULIR`, `Gulir +10%` muat |

Cara reproduksi (VM103, butuh Playwright dari `~/projects/kedaiin/app/node_modules`):

```bash
# salinan lama & baru
cp -a /home/liinz/projects/portofolio /tmp/kaliber-v2
cp -a /tmp/kaliber-v2 /tmp/kaliber-v2-new   # lalu terapkan §2–§4 di sini + python3 tools/gen.py
(cd /tmp/kaliber-v2 && python3 -m http.server 8101 &)
(cd /tmp/kaliber-v2-new && python3 -m http.server 8102 &)
CHROME_EXE=$HOME/.cache/ms-playwright/chromium-1259/chrome-linux64/chrome node measure.js   # skrip pengukur, lihat lampiran kartu
```

Screenshot pembanding (lama vs baru) diambil untuk: hero 1280/390 (ID+EN), `#s-keahlian` 1280/390, `#s-pelat` 390, `#s-kontak` 1280, `.vhead` CV EN 1280, halaman Proyek 1280, 404 1280/390. Tidak ada teks terpotong, tidak ada scrollbar horizontal, tidak ada tabrakan dengan header sticky.

---

## 8. Catatan &amp; keputusan yang perlu diketahui

1. **Halaman error**: judul dipertahankan pendek (≤ 24 karakter) karena `clamp(30px,3.4vw,46px)` di 390 px hanya muat satu baris untuk teks sependek itu. Deskripsi jarum (`si`/`se`) tetap menyebut keadaan mesin — itu label visual, bukan penjelasan konsep.
2. **Nama komplikasi proyek** (`Réserve de marche`, `Chronographe`, …) **tidak diubah**. Itu label mekanis kartu, sejajar dengan glyph-nya. Kalau Sir mau bersih total, itu keputusan terpisah: kartu proyek akan kehilangan satu baris identitas dan `pc-top` jadi `N° 01 · 2026` saja.
3. **Panel `POSISI GULIR`** dipertahankan (angka %, bar, tiga tombol) karena itu jalur scroll untuk sentuh dan `prefers-reduced-motion`. Yang dihapus hanya paragraf instruksinya. Perlu satu baris CSS (§5) supaya tidak ada ruang kosong di bawah tombol.
4. **Instruksi yang tersisa** (semua satu baris, sengaja): `Klik keahlian untuk menyorot proyek yang memakainya` (baris status, hidup), `Klik nama proyek untuk membuka detailnya` (lead halaman Proyek), `Klik untuk membuka detail` (tooltip loupe), dan legenda tombol palette (`↑↓ pilih · Enter buka · Esc tutup`). Tidak ada lagi blok instruksi 2–3 baris.
5. **`#resMini`** di header sekarang hanya angka (`0%`), tidak lagi `RÉS 0%` — labelnya sudah ada di panel gulir.
6. **Judul tab** berubah dari "… — Kaliber DSR-01" menjadi "… — Teknisi Jaringan &amp; Infrastruktur". Kalau Sir ingin nama kaliber tetap muncul di judul tab, ganti baris 1 tabel §1.1 menjadi `Muhammad Dasril Asdar — Teknisi Jaringan & Infrastruktur · CAL. DSR-01` (67 karakter, masih aman untuk hasil pencarian).
7. **Tidak ada fakta yang salah** ditemukan saat menulis ulang: semua angka di lead baru diambil dari `STATS`, `JOBS`, `CERTS`, dan `CV_SUM` yang sudah ada. Satu-satunya klaim yang saya buang adalah klaim retoris ("bukan hiasan", "setiap bagian mengunci bagian lain").
