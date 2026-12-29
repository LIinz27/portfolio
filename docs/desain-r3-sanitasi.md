# Sanitasi r3 — apa yang dihapus dari mockup sebelum live

| | |
|---|---|
| Alasan | Sir: "kenapa kita expose arsitektur homelab kita?" — kandidat r3 memuat nomor VM, nama layanan, dan perangkat keras internal. Belum live (branch `r3-3d`), jadi disaring sekarang. |
| Lingkup | `docs/mockup/r3-{1,2,3}.html`, `r3-{1,2,3}-error.html` (hasil build), sumber `docs/mockup/r3-src/*`, `docs/desain-r3.md`, `docs/desain-r3-trim.md` |
| Prinsip | Objek 3D dan jumlah node tetap (visual tidak dikurangi). Yang berganti hanya label/teks: nomor VM internal → `VM 1/2/3`, layanan → `layanan internal`, host → `Proxmox VE`. Yang sudah ada di CV/situs live (Proxmox VE, Linux, nginx, Cloudflare Tunnel, MikroTik/MTCNA, domain `dasril.my.id`) tetap boleh pada tingkat generik. |

## 1. Dihapus / diganti

Nilai lamanya **tidak ditulis** di dokumen ini — cukup polanya, supaya dokumen ini sendiri tidak ikut membocorkan (sanitasi 2026-12-29, kartu `t_af0b8e15`). Pola kata terlarang ada di §2.

| Jenis | Pola nilai lama | Sesudah |
|---|---|---|
| Nomor VM internal | pola `VM10[0-9]` — nomor VM di teks, label 3D, chip SVG, aria-label, dan id JS sejenis | `VM 1`, `VM 2`, `VM 3` (id JS `vm1`, `vm2`, `vm3`) |
| Nama host perangkat | nama host pribadi di judul node (`Proxmox VE · …`) dan judul SVG (`RAK 12U · …`) | `Proxmox VE · host homelab` / `RAK 12U · HOMELAB` |
| Perangkat keras host | merek/model, CPU, dan RAM host di kartu info dan chip SVG | `satu host fisik` / `Proxmox VE` |
| Nama layanan internal | nama produk monitoring internal di kartu info, chip SVG, daftar indeks | `layanan internal` / `pemantauan internal` |
| Peran server | nama peran host internal (app / monitoring / AI) dan sebutan LLM/agent di kartu node | `VM 1 · app (nginx)`, `VM 2/3 · layanan internal`, `otomasi internal` |
| Detail per-layer | tiga baris "nomor VM + peran + layanan" di kartu node, plus label tunnel ke VM | `tiga VM: satu untuk situs ini, sisanya layanan internal`; `tunnel ke VM situs` |
| Runtime di kartu objek | `dijalankan sebagai unit systemd` / `container Docker` di kartu node r3-2/r3-3 | dihapus dari kartu node (tetap di deskripsi proyek CV — sudah live) |
| aria-label SVG fallback | `…edge Cloudflare, <nomor VM> nginx, <nomor VM> monitoring, <nomor VM> AI, host Proxmox…` | `…edge Cloudflare, tiga VM di host Proxmox, lapangan Prima Karya` |

Tidak ada IP (`192\.168.*`), port, path internal, nama tunnel/akun, atau API di ketiga mockup — dicek dengan pola di §2.

## 2. Pola kata terlarang (gate verifikasi)

```bash
# ekuivalen dengan pola kartu (nilai literalnya sengaja tidak ditulis; kelas karakter satu huruf
# memutus kecocokan dengan dokumen ini sendiri):
#   VM10[0-9] | 192\.168 | Graf[a]na | Lok[i] | Besze[l] | 9Rout[e]r | Jellyf[i]n | Tailscal[e]
grep -rE 'VM10[0-9]|192\.168|Graf[a]na|Lok[i]|Besze[l]|9Rout[e]r|Jellyf[i]n|Tailscal[e]' \
  docs/mockup/r3-*.html docs/desain-r3*.md
```

Hasil: **0 baris** (exit 1). Pola tambahan yang juga dicek manual: pola nama host internal (`app-serve[r]`, `mon-serve[r]`, `ai-serve[r]`), pola perangkat keras (`Verito[n]`, `i3-1010[5]`, `16 G[B]`), `Prometheu[s]`, dan `:20[0-9]{3}` → **0 baris** di `docs/mockup/r3-*.html` dan `docs/desain-r3.md` / `desain-r3-trim.md`.

## 3. Yang sengaja dipertahankan

- **Nama, role, MTCNA 2602NA6309, proyek + URL repo, sertifikat, pendidikan, IPK** — konten CV.
- **`Proxmox VE`, `Linux`, `nginx`, `Cloudflare` / `Cloudflare Tunnel` (generik, 1 lapis)** — sudah ada di CV dan situs live (`index.html`, `cv/`, `proyek/`).
- **Skill CV `AI (LLM & agent workflow)`** — keahlian di CV live, bukan nama layanan internal.
- **Domain `dasril.my.id`** — domain publik situs.
- **Deskripsi proyek portofolio di CV** (`nginx di VM Proxmox VE + Cloudflare Tunnel`, `unit systemd`) — sudah live di `cv/` dan `proyek/`.
- **Objek 3D, jumlah node, jumlah partikel** (6 unit rak, 7 node, 4 lapisan, 32/18 paket) — tidak berubah; hanya teks label.

## 4. Verifikasi

- Gate grep §2 pada `docs/mockup/r3-*.html` + `docs/desain-r3*.md` = **0 baris**.
- Gate yang sama pada `docs/mockup/r3-src/` = **0 baris**.
- Build ulang lewat `python3 docs/mockup/r3-src/build_r3.py docs/mockup`; render ulang PNG `docs/mockup/shots/r3-*.png` dan cek vision (angka di `docs/desain-r3.md` §7).
