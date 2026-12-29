# DEPLOY — situs portofolio (VM app + Cloudflare Tunnel)

Status per 2026-12-28: **web server nginx hidup di VM app + tunnel `cloudflared-portofolio` enabled+active (tunnel remote-managed via token); `https://www.dasril.my.id/` 200 lewat tunnel; 404/403/410/500/502/503 dipetakan ke halaman error K1 lewat `error_page` (lihat bagian Halaman error kustom)**. Deploy satu pintu `bash tools/deploy.sh`; `tools/` dan `docs/` tidak disajikan publik (N1 audit ulang, commit `099c353`).
Domain `dasril.my.id` aktif di Cloudflare (NS `ali`/`toby.ns.cloudflare.com`). Tunnel diatur remote dari dashboard Cloudflare (ingress di sisi Cloudflare, **tanpa `config.yml`**; token di `/etc/cloudflared/tunnel.env`). DNS apex `@` dan `www` sama-sama CNAME proxied ke tunnel; HTTPS publik 200 untuk keduanya — uji apex lewat DoH / `curl --resolve` karena resolver lokal homelab kadang masih NODATA (lihat Troubleshooting).

## Prasyarat

| Kebutuhan | Detail |
|---|---|
| Akses SSH ke VM app | detail operasional di vault (privat) — alias Host di `~/.ssh/config` mesin deploy, lihat bagian 2 |
| Mesin build | VM dev (`~/projects/portofolio`) — situs statis; build step esbuild hanya untuk bundle library vendor (ADR-12, `tools/build-vendor.sh`), hasil build ikut repo di `assets/vendor/`; yang dikirim ke VM app = isi repo minus exclude `tools/deploy.sh` |
| Paket web server | `nginx-light` (apt, Ubuntu 24.04) → `/usr/sbin/nginx`, unit bawaan `nginx.service` ke `/lib/systemd/system/nginx.service`, port `:80` |
| Binary cloudflared | paket deb resmi Cloudflare (`cloudflared-linux-amd64.deb`, versi saat ini 2026.12.2 → `/usr/bin/cloudflared`), atau binary static `cloudflared-linux-amd64` |
| Akun Cloudflare + zone | akun Cloudflare dengan zone `dasril.my.id` aktif (nameserver sudah diarahkan ke Cloudflare); dibutuhkan hanya untuk tunnel + DNS |
| rsync | di VM dev (`rsync` atau GNU tar/ssh sebagai cadangan), di VM app untuk `--rsync-path="sudo rsync"` |
| Tidak butuh | port forward router (tunnel = outbound), cert TLS di VM app (TLS ditangani Cloudflare edge), Node/build tool di VM app (build step esbuild cuma di VM dev; hasil build ikut repo di `assets/vendor/`) |

## Arsitektur

```
Internet ──HTTPS──> Cloudflare edge ──tunnel (outbound)──> cloudflared (VM app)
                                                              │
                                                              ▼
                                                        nginx :80 /srv/portofolio
```

- Situs statis; build step hanya untuk bundle library vendor (esbuild, ADR-12, `tools/build-vendor.sh` → `assets/vendor/`, hasil build ikut repo sehingga runtime tidak butuh Node). Yang di-deploy = isi repo apa adanya lewat `bash tools/deploy.sh`, minus `.git/`, `docs/`, `tools/`, `README.md`, `.gitignore` (plus `node_modules/`, `vendor/`, `.cache/` kalau ada) — keputusan N1 (audit ulang): `tools/` dan `docs/` tidak disajikan publik.
- `tools/` (gen.py, build-vendor.sh, three-entry.js, deploy.sh) dan `docs/` (audit, mockup, screenshot, dokumen internal) **tidak publik** — lihat bagian "N1 (audit ulang) — tools/ dan docs/ tidak disajikan".
- Tidak ada port forward di router. `cloudflared` hanya membuat koneksi keluar ke Cloudflare.
- nginx listen di `:80` pada semua interface (bisa diakses dari LAN untuk pratinjau); ingress tunnel (remote config) mengarah ke `http://localhost:80`.

## VM app — yang sudah terpasang

| Komponen | Detail |
|---|---|
| nginx | `nginx-light` 1.24.0 (apt, Ubuntu 24.04), aktif + enabled; drop-in `/etc/systemd/system/nginx.service.d/restart-always.conf` (`Restart=always`, `RestartSec=2`) agar otomatis hidup lagi bila crash |
| Site config | `/etc/nginx/sites-available/portofolio` (symlink di `sites-enabled/`, `default` dinonaktifkan; salinan lama `default.bak-<tanggal>`) |
| Web root | `/srv/portofolio` (root:root, dir 755, file 644) |
| cloudflared | deb resmi Cloudflare 2026.12.2 → `/usr/bin/cloudflared`; `command -v cloudflared` = `/usr/local/bin/cloudflared` (symlink ke binary deb), sha256 `758796d8…da51c2` |
| User sistem | `cloudflared` (nologin, pemilik `/etc/cloudflared`) |
| Tunnel | `portofolio`, remote-managed (UUID tunnel + ID akun Cloudflare: catatan operasional di vault, privat) |
| Kredensial tunnel | `/etc/cloudflared/tunnel.env` (`root:root 600`) berisi `TUNNEL_TOKEN=<token>`; **jangan di-commit/di-echo**. Tanpa `cert.pem`/`<UUID>.json` |
| Ingress (remote, di dashboard Cloudflare) | `dasril.my.id -> http://localhost:80`, `www.dasril.my.id -> http://localhost:80`, fallback `http_status:404` |
| Config lokal | `/etc/cloudflared/config.yml.example` (template) dan `config.yml.unused` (placeholder lama, tidak dipakai unit) |
| Unit tunnel | `/etc/systemd/system/cloudflared-portofolio.service` (root:root 644) — **enabled + active**, `EnvironmentFile=/etc/cloudflared/tunnel.env`, `ExecStart=/usr/bin/cloudflared --no-autoupdate tunnel run` (`Restart=always`, `RestartSec=5s`) |
| Metrics cloudflared | `127.0.0.1:20241` (hanya localhost; tidak ada listener `:443` di VM app) |

### 1. Pasang nginx + web root (reproduksi)

```bash
# di VM app — akses SSH dicatat di vault (privat)
sudo apt-get update && sudo apt-get install -y nginx-light
sudo install -d -o root -g root -m 755 /srv/portofolio
```

`/etc/nginx/snippets/portofolio-headers.conf` (header keamanan + HSTS; dipakai lewat `include`):

```nginx
# HSTS sengaja max-age pendek (1 hari) dulu; naikkan ke 31536000 setelah stabil.
add_header X-Content-Type-Options nosniff always;
add_header Referrer-Policy strict-origin-when-cross-origin always;
add_header X-Frame-Options SAMEORIGIN always;
add_header Permissions-Policy "geolocation=(), microphone=(), camera=()" always;
add_header Strict-Transport-Security "max-age=86400" always;
```

`/etc/nginx/sites-available/portofolio`:

```nginx
server {
    listen 80 default_server;
    listen [::]:80 default_server;
    server_name _;

    root /srv/portofolio;
    index index.html;
    charset utf-8;
    server_tokens off;

    # Redirect trailing-slash sebagai path relatif: tunnel meneruskan ke origin
    # via http, jadi Location absolut akan membawa skema http ke klien https.
    absolute_redirect off;

    access_log /var/log/nginx/portofolio.access.log;
    error_log  /var/log/nginx/portofolio.error.log;

    # Halaman error kustom K1: redirect internal, URL di browser tidak berubah,
    # status HTTP tetap kode aslinya (403 -> 403, dst).
    error_page 403 /403.html;
    error_page 404 /404.html;
    error_page 410 /410.html;
    error_page 500 /500.html;
    error_page 502 /502.html;
    error_page 503 /503.html;

    include /etc/nginx/snippets/portofolio-headers.conf;

    location / {
        try_files $uri $uri/ =404;
    }

    # File halaman error: hanya disajikan lewat redirect internal error_page,
    # tidak bisa diminta langsung (akses langsung -> 404 halaman 404).
    # add_header di location menimpa warisan server, jadi snippet di-include ulang.
    location = /403.html {
        internal;
        include /etc/nginx/snippets/portofolio-headers.conf;
        add_header X-Robots-Tag "noindex" always;
    }

    location = /404.html {
        internal;
        include /etc/nginx/snippets/portofolio-headers.conf;
        add_header X-Robots-Tag "noindex" always;
    }

    location = /410.html {
        internal;
        include /etc/nginx/snippets/portofolio-headers.conf;
        add_header X-Robots-Tag "noindex" always;
    }

    location = /500.html {
        internal;
        include /etc/nginx/snippets/portofolio-headers.conf;
        add_header X-Robots-Tag "noindex" always;
    }

    location = /502.html {
        internal;
        include /etc/nginx/snippets/portofolio-headers.conf;
        add_header X-Robots-Tag "noindex" always;
    }

    location = /503.html {
        internal;
        include /etc/nginx/snippets/portofolio-headers.conf;
        add_header X-Robots-Tag "noindex" always;
    }

    location ~* \.(css|js|woff2|svg|pdf|png|jpg|jpeg|webp|ico)$ {
        expires 7d;
        add_header Cache-Control "public";
        # add_header di location menimpa warisan server: include ulang header keamanan
        include /etc/nginx/snippets/portofolio-headers.conf;
        try_files $uri =404;
    }

    location ~ /\. {
        deny all;
    }
}
```

Catatan header: `add_header` **tidak diwariskan** ke location yang punya `add_header` sendiri (location aset), karena itu snippet di-include ulang di sana. `absolute_redirect off` membuat 301 trailing-slash mengirim `Location: /en/` (relatif) alih-alih `http://dasril.my.id/en/`. HSTS `max-age=86400` dulu (mudah dibatalkan dengan menunggu 1 hari); rencana naik ke `31536000` setelah beberapa hari stabil, dan **jangan** tambahkan `includeSubDomains` tanpa memastikan semua subdomain siap HTTPS.

Aktifkan:

```bash
sudo cp -a /etc/nginx/sites-available/default /etc/nginx/sites-available/default.bak-$(date +%F)
sudo cp -a /etc/nginx/sites-available/portofolio /etc/nginx/sites-available/portofolio.bak-$(date +%F-%H%M)   # jika sudah ada versi lama
sudo install -o root -g root -m 644 portofolio-headers.conf /etc/nginx/snippets/portofolio-headers.conf
sudo install -o root -g root -m 644 portofolio.conf /etc/nginx/sites-available/portofolio
sudo ln -sfn /etc/nginx/sites-available/portofolio /etc/nginx/sites-enabled/portofolio
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t && sudo systemctl reload nginx
```

Setelah `reload`, tunggu worker baru sempat melayani (curl pertama bisa masih dilayani worker lama): `curl -sI http://127.0.0.1/ | grep -i strict-transport`. Verifikasi 2026-12-23: `nginx -t` OK; `/en`, `/proyek`, `/cv` → 301 `Location: /en/` dst (relatif, bukan http); header keamanan + HSTS muncul di 200 `/`, 404 kustom, dan aset PDF/CSS; ukuran halaman tetap sama dengan file origin (`/` 22169 B = `index.html`, `/en/` 22185 B).

## Halaman error kustom (403/404/410/500/502/503)

Sejak 2026-12-28 nginx memetakan 6 kode error ke halaman K1 di `/srv/portofolio`:

| Kode | File | Status yang dikirim |
|---|---|---|
| 403 | `/403.html` | 403 |
| 404 | `/404.html` | 404 |
| 410 | `/410.html` | 410 |
| 500 | `/500.html` | 500 |
| 502 | `/502.html` | 502 |
| 503 | `/503.html` | 503 |

- `error_page <kode> /<kode>.html` = redirect **internal** (tanpa `=`): URL di browser tidak berubah dan status HTTP tetap kode aslinya.
- Semua `location = /<kode>.html` diberi `internal` → file tidak bisa diminta langsung; `GET /403.html` → 404 dengan halaman 404 (tidak loop; nginx berhenti setelah redirect internal untuk kode yang sama).
- Tiap location error meng-`include` `portofolio-headers.conf` lagi (`add_header` di location menimpa warisan server) + `add_header X-Robots-Tag "noindex" always`. Halaman HTML-nya sendiri juga sudah punya `<meta name="robots" content="noindex">`.
- 404 sudah ada sebelumnya; 403/410/500/502/503 ditambahkan 2026-12-28 (backup config: `/etc/nginx/sites-available/portofolio.bak-2026-12-28-0838`).

### Cara uji tanpa menunggu insiden

```bash
# 1) tambah sementara di /etc/nginx/sites-available/portofolio:
#    location = /uji-403 { return 403; }
#    location = /uji-410 { return 410; }
#    location = /uji-500 { return 500; }
#    location = /uji-502 { return 502; }
#    location = /uji-503 { return 503; }
sudo nginx -t && sudo systemctl reload nginx

# 2) uji lokal + edge
for c in 403 410 500 502 503; do
  printf '%-4s lokal=%s edge=%s\n' $c \
    "$(curl -s -o /dev/null -w '%{http_code} %{size_download}B' http://127.0.0.1/uji-$c)" \
    "$(curl -s --resolve dasril.my.id:443:104.21.31.84 -o /dev/null -w '%{http_code} %{size_download}B' https://dasril.my.id/uji-$c)"
done
curl -sI http://127.0.0.1/uji-403 | grep -iE 'x-robots-tag|strict-transport-security|x-content-type-options'

# 3) hapus location uji, lalu nginx -t && sudo systemctl reload nginx
grep -c 'uji-' /etc/nginx/sites-available/portofolio   # harus 0
curl -s -o /dev/null -w '%{http_code}\n' http://127.0.0.1/uji-403   # 404 (location uji sudah hilang)
```

Hasil terukur 2026-12-28 (dengan location uji terpasang):

| Uji | Lokal (127.0.0.1) | Edge (`--resolve dasril.my.id:443:104.21.31.84`) |
|---|---|---|
| `/uji-403` | 403, 9150 B (isi `403.html`) | 403, 9150 B, `<title>403 Forbidden · Muhammad Dasril Asdar</title>` |
| `/uji-410` | 410, 9108 B | 410, 9108 B, judul 410 Gone |
| `/uji-500` | 500, 9204 B | 500, 9204 B, judul 500 Internal Server Error |
| `/uji-502` | 502, 9192 B | **502, 16 B — halaman Cloudflare sendiri, bukan halaman K1** |
| `/uji-503` | 503, 9232 B | 503, 9232 B, judul 503 Service Unavailable |
| `/tidak-ada` | 404, 9219 B | 404, 9219 B, judul 404 Not Found |

Header yang ikut terkirim di halaman error (lokal & edge, terukur): `x-content-type-options: nosniff`, `referrer-policy: strict-origin-when-cross-origin`, `x-frame-options: SAMEORIGIN`, `permissions-policy: geolocation=(), microphone=(), camera=()`, `strict-transport-security: max-age=86400`, `x-robots-tag: noindex`. Ukuran body = ukuran file di `/srv/portofolio`.

Batas yang jujur (paket Cloudflare Free):
- **502 dari origin diganti Cloudflare** dengan halaman 502-nya sendiri (body 16 B) — `502.html` hanya tampil saat akses langsung ke nginx (localhost/LAN). Tidak bisa diatur di paket Free.
- 502/503 yang lahir di **edge** saat tunnel mati juga halaman Cloudflare, bukan halaman K1.
- 403/410/500/503 dari origin diteruskan edge apa adanya (lihat tabel); 503 dari nginx (mis. maintenance `return 503`) tetap tampil di publik.

### 2. Salin situs dari VM dev ke VM app

Satu kali di VM dev: kunci SSH khusus deploy (dibatasi ke IP VM dev) + entri `~/.ssh/config`. Langkah lengkapnya (nama kunci, path, baris kunci publik di server, nama alias Host) ada di **catatan operasional di vault (privat)** — sengaja tidak ditulis di repo publik. Skrip deploy membaca alias Host dari env `DEPLOY_HOST` (lihat di bawah).

Deploy / update (dari VM dev, di folder kerja `~/projects/portofolio`) — **satu pintu: `bash tools/deploy.sh`** (isinya rsync di bawah + pagar yang gagal kalau `tools/`/`docs/` sampai ter-deploy). Alias Host tujuan dibaca dari env `DEPLOY_HOST` (nilainya di catatan operasional vault, privat):

```bash
export DEPLOY_HOST=<alias Host di ~/.ssh/config>
bash tools/deploy.sh
```

Isi skripnya (`tools/deploy.sh`, daftar exclude = satu-satunya sumber kebenaran):

```bash
HOST="${DEPLOY_HOST:-}"   # alias Host di ~/.ssh/config; wajib di-set (gagal jelas bila kosong)
rsync -a --delete --delete-excluded --itemize-changes \
  --exclude=/.git --exclude=/docs --exclude=/tools --exclude=/.gitignore --exclude=/README.md \
  --exclude=/node_modules --exclude=/vendor --exclude=/.cache \
  --rsync-path="sudo rsync" --chown=root:root --chmod=D755,F644 \
  ./ "$HOST":/srv/portofolio/
ssh "$HOST" 'for p in tools docs .git tools/gen.py tools/build-vendor.sh; do
  [ -e "/srv/portofolio/$p" ] && { echo "GAGAL: /srv/portofolio/$p masih ada" >&2; exit 1; }; done
  echo "OK: /srv/portofolio bersih dari tools/ dan docs/"'
```

Tanpa kunci (jalur cadangan, lewat VM otak yang punya SSH ke VM dev dan VM app) — daftar exclude harus sama dengan di atas:

```bash
# di VM otak; <alias-vm-dev> / <alias-vm-app> = Host di ~/.ssh/config
ssh <alias-vm-dev> 'cd ~/projects/portofolio && tar czf - --exclude=.git --exclude=./docs --exclude=./tools --exclude=.gitignore --exclude=README.md --exclude=./node_modules --exclude=./.cache .' \
  | ssh <alias-vm-app> 'sudo tar xzf - -C /srv/portofolio --no-same-owner && sudo rm -rf /srv/portofolio/tools /srv/portofolio/docs && sudo chown -R root:root /srv/portofolio'
```

> Jalur cadangan `tar xzf` tidak menghapus file lama; karena itu ada `sudo rm -rf /srv/portofolio/tools /srv/portofolio/docs` sesudahnya. `rsync --delete` tidak butuh itu.

Tidak ada restart nginx yang dibutuhkan untuk update konten (file statis dibaca langsung).

### 2b. N1 (audit ulang) — `tools/` dan `docs/` tidak disajikan

Keputusan (2026-12-28): `tools/` dan `docs/` bukan bagian situs publik.

| Path | Isi | Status |
|---|---|---|
| `tools/` | `gen.py` (generator halaman), `build-vendor.sh`, `three-entry.js`, `deploy.sh`, `README.md` | **tidak di-deploy** (exclude) |
| `docs/` | audit, ADR, spec, design, mockup, screenshot, riset | **tidak di-deploy** (exclude, sudah sejak 2026-12-23) |
| `README.md`, `.gitignore`, `.git/` | — | tidak di-deploy |

Alat build tetap tinggal di repo (naik/turun versi `assets/vendor/`, generate ulang HTML) — cuma tidak ikut rsync.

Titik penting: `--delete` biasa **tidak** menyentuh file yang ter-exclude, jadi `tools/` yang terlanjur ada di VM app tetap tinggal; karena itu rsync memakai `--delete-excluded` (dry-run dulu: hanya `tools/*` + `tools/` yang terhapus, tidak ada file lain). Pola exclude diawali `/` (dikunci ke root repo) — tanpa itu `--exclude=vendor` ikut membuang `assets/vendor/` yang justru harus publik.

Tidak ada perubahan nginx: `tools/` hilang dari disk → `try_files $uri $uri/ =404` → halaman 404 kustom. Tidak ada `href`/`src` ke `/tools/` atau `/docs/` di 38 file `/srv/portofolio` (`grep -rlE "href=\"/?tools|src=\"/?tools|/tools/"` kosong). Halaman `/proyek/` dan `/en/projects/` masih menyebut nama skrip `tools/build-vendor.sh` sebagai **teks biasa** di deskripsi proyek (bukan tautan); dibiarkan.

Hasil terukur 2026-12-28 (setelah `bash tools/deploy.sh`; `/srv/portofolio` 41 → 38 file, `tools/` 3 file terhapus):

| Uji | Lokal (`http://127.0.0.1`) | Edge (`--resolve dasril.my.id:443:104.21.31.84`) |
|---|---|---|
| `/` | 200, 21929 B | 200, 21929 B |
| `/en/` | 200, 21990 B | 200, 21990 B |
| `/proyek/` | 200, 7436 B | — |
| `/assets/vendor/three.topo.min.js` | 200, 555610 B | — |
| `/tools/gen.py` | **404**, 9265 B (`404.html`) | **404**, 9265 B, `<title>404 Not Found · Muhammad Dasril Asdar</title>` |
| `/tools/build-vendor.sh` | **404**, 9265 B | **404**, 9265 B |
| `/tools/` dan `/tools` | **404**, 9265 B | **404**, 9265 B |
| `/docs/` | **404**, 9265 B | **404**, 9265 B |
| `/docs/DEPLOY.md` | **404**, 9265 B | **404**, 9265 B |
| `/docs/audit-interaktif-k1-ulang.md` | **404**, 9265 B | — |
| `/tidak-ada` (pembanding) | 404, 9265 B | 404, 9265 B |

`https://www.dasril.my.id/tools/gen.py` → 404, 9265 B. Semua respons 404 berukuran 9265 B = `404.html` (halaman kustom), `cf-cache-status: DYNAMIC` (bukan cache lama). `deploy.sh` memasang pagar: kalau `tools`/`docs`/`.git` masih ada di `/srv/portofolio`, skrip gagal `exit 1`.

### 3. Pasang cloudflared (sudah dilakukan)

Paket deb resmi (yang terpasang — Ubuntu 24.04 amd64):

```bash
curl -fsSL -o /tmp/cloudflared-linux-amd64.deb \
  https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64.deb
sudo dpkg -i /tmp/cloudflared-linux-amd64.deb
cloudflared --version    # 2026.12.2
```

Alternatif binary static (tanpa dpkg, mis. distributor lain/repo tanpa apt):

```bash
curl -fsSL -o /tmp/cloudflared \
  https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64
sudo install -o root -g root -m 755 /tmp/cloudflared /usr/local/bin/cloudflared
cloudflared --version    # 2026.12.2 (built 2026-12-17-17:19 UTC)
hash -r && command -v cloudflared   # harus /usr/bin/cloudflared (deb) atau /usr/local/bin/cloudflared (static)
```

Catatan: di VM app `command -v cloudflared` sekarang menunjuk `/usr/local/bin/cloudflared`, yaitu symlink ke `/usr/bin/cloudflared` (binary dari deb) — `sha256sum /usr/local/bin/cloudflared` = `758796d8…da51c2`. Unit systemd memakai path absolut `/usr/bin/cloudflared`; kalau nanti memasang binary static sungguhan di `/usr/local/bin`, pastikan `command -v` dan isi `ExecStart` menunjuk binary yang sama.

Paket deb tidak membawa systemd unit; unit dibuat sendiri (`cloudflared-portofolio.service`) agar path config jelas dan tidak bentrok dengan `cloudflared.service` bawaan paket bila suatu saat muncul.

### 4. Unit systemd tunnel + config cloudflared

Unit nginx tidak dibuat sendiri — `nginx-light` sudah membawa `nginx.service` (enabled, `ExecStart=/usr/sbin/nginx`), cukup `sudo systemctl enable --now nginx`. Tambahan di VM app: drop-in `restart-always.conf` agar nginx selalu di-restart walau exit 0:

```ini
# /etc/systemd/system/nginx.service.d/restart-always.conf
[Service]
Restart=always
RestartSec=2
```

(`sudo systemctl daemon-reload && sudo systemctl restart nginx` setelah menulis drop-in; `systemctl show nginx -p Restart -p RestartUSec` untuk verifikasi.)

User sistem + folder config (sekali, disiapkan sebelum tunnel dibuat):

```bash
id cloudflared >/dev/null 2>&1 || sudo useradd --system --no-create-home --shell /usr/sbin/nologin cloudflared
sudo install -d -o cloudflared -g cloudflared -m 750 /etc/cloudflared
```

Tunnel ini **remote-managed**: dibuat lewat dashboard Cloudflare (Zero Trust → Networks → Tunnels), ingress diatur di sisi Cloudflare, dan konektor cukup dijalankan dengan token. Karena itu tidak ada `config.yml` dan tidak ada `cert.pem`/`<UUID>.json`.

`/etc/cloudflared/config.yml.example` (template lama, `cloudflared:cloudflared 640`) hanya dokumentasi; `config.yml` placeholder hasil percobaan awal di-rename ke `config.yml.unused` dan **tidak dirujuk unit**:

```yaml
# TIDAK DIPAKAI — tunnel remote-managed (token). Disimpan hanya sebagai referensi bentuk ingress lokal.
tunnel: <TUNNEL_UUID>
credentials-file: /etc/cloudflared/<TUNNEL_UUID>.json

ingress:
  - hostname: <DOMAIN>
    service: http://127.0.0.1:80
  - service: http_status:404
```

`/etc/cloudflared/tunnel.env` (`root:root 600`, dibaca systemd sebagai root lewat `EnvironmentFile`; user `cloudflared` tidak perlu akses file ini):

```ini
TUNNEL_TOKEN=<token dari dashboard Cloudflare: Zero Trust → Networks → Tunnels → portofolio → Configure → Install connector>
```

`/etc/systemd/system/cloudflared-portofolio.service` (status sekarang: **enabled + active**):

```ini
[Unit]
Description=Cloudflare Tunnel untuk situs portofolio (VM app)
Documentation=https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/
After=network-online.target nginx.service
Wants=network-online.target

[Service]
Type=simple
User=cloudflared
Group=cloudflared
EnvironmentFile=/etc/cloudflared/tunnel.env
ExecStart=/usr/bin/cloudflared --no-autoupdate tunnel run
Restart=always
RestartSec=5s
NoNewPrivileges=yes
PrivateTmp=yes
ProtectSystem=strict
ProtectHome=yes
ReadOnlyPaths=/

[Install]
WantedBy=multi-user.target
```

Port yang dipakai: nginx listen `:80` (semua interface, LAN pratinjau); cloudflared tidak membuka port listen publik (hanya koneksi keluar ke Cloudflare) kecuali metrics `127.0.0.1:20241`. Tidak ada listener `:443` di VM app — TLS ditangani edge Cloudflare.

Pasang/aktifkan (konektor dengan token — bukan `cloudflared tunnel create`):

1. Ambil token: dashboard Cloudflare → **Zero Trust → Networks → Tunnels → `portofolio` → Configure → Install connector** (pilih OS Debian/Ubuntu; yang disalin hanya bagian `TUNNEL_TOKEN=...`; **jangan** jalankan perintah `cloudflared service install <token>` dari dashboard — itu bikin unit lain, kita pakai unit sendiri).
2. Tulis file env sebagai root, mode 600, satu baris tanpa kutip:

```bash
umask 077; printf 'TUNNEL_TOKEN=%s\n' '<token>' | sudo tee /etc/cloudflared/tunnel.env >/dev/null
rm -f /tmp/tunnel-token.env     # kalau token sempat ditulis ke /tmp
sudo chown root:root /etc/cloudflared/tunnel.env && sudo chmod 600 /etc/cloudflared/tunnel.env
sudo stat -c '%n %U:%G %a' /etc/cloudflared/tunnel.env   # /etc/cloudflared/tunnel.env root:root 600
```

3. Unit systemd seperti di atas (`EnvironmentFile=/etc/cloudflared/tunnel.env`, `ExecStart=/usr/bin/cloudflared --no-autoupdate tunnel run`), lalu:

```bash
sudo cp -a /etc/systemd/system/cloudflared-portofolio.service /etc/systemd/system/cloudflared-portofolio.service.bak-$(date +%F-%H%M)   # sebelum mengganti isi unit
sudo systemctl daemon-reload
sudo systemctl enable --now cloudflared-portofolio.service
sudo journalctl -u cloudflared-portofolio.service -n 50 --no-pager | grep "Registered tunnel connection"
```

Baris yang diharapkan di journal (2026-12-23 17:53 WITA): 4 baris `Registered tunnel connection connIndex=0..3 ... protocol=quic`, lalu `SUMMARY: Environment is healthy. cloudflared will use 'quic' as primary protocol.`

## Verifikasi lokal (tanpa domain)

```bash
ssh <alias-ssh> 'ss -ltnp | grep ":80 "; systemctl status nginx --no-pager | head -5'   # <alias-ssh> = Host di ~/.ssh/config
for u in / /en/ /proyek/ /en/projects/ /cv/ /en/cv/ /assets/css/site.css \
         /assets/js/site.js /assets/cv/cv-dasril-2026-12.pdf \
         /assets/fonts/inter-400.woff2 /sitemap.xml /robots.txt /tidak-ada; do
  printf '%-40s %s\n' "$u" "$(curl -s -o /dev/null -w '%{http_code} %{content_type} %{size_download}B' http://127.0.0.1$u)"
done
curl -s http://127.0.0.1/tidak-ada | grep -o '<title>.*</title>'   # harus halaman 404 kustom
```

Hasil terakhir: semua halaman 200 (/, /en/, /proyek/, /en/projects/, /cv/, /en/cv/), aset 200, path ngawur 404 dengan halaman `404.html` kustom (2041 B).

## Verifikasi publik (HTTPS, lewat tunnel)

```bash
systemctl status cloudflared-portofolio --no-pager | head -12
systemctl is-enabled cloudflared-portofolio && systemctl is-active cloudflared-portofolio
sudo journalctl -u cloudflared-portofolio --no-pager | grep "Registered tunnel connection" | tail -4
curl -sI https://www.dasril.my.id/ | head -3
curl -sI --resolve dasril.my.id:443:172.67.175.127 https://dasril.my.id/ | head -3   # apex 200 via edge Cloudflare (tak bergantung resolver lokal)
curl -s -H 'accept: application/dns-json' 'https://cloudflare-dns.com/dns-query?name=dasril.my.id&type=A'   # DoH apex: A 172.67.175.127 / 104.21.31.84
for u in / /en/ /proyek/ /en/projects/ /cv/ /en/cv/ /assets/cv/cv-dasril-2026-12.pdf /tidak-ada; do
  printf '%-40s %s\n' "$u" "$(curl -s -o /dev/null -w '%{http_code} %{content_type} %{size_download}B' https://www.dasril.my.id$u)"
done
curl -s https://www.dasril.my.id/tidak-ada | grep -o '<title>[^<]*</title>'   # 404 kustom
```

Hasil terukur 2026-12-23 (bukan asumsi):

| Uji | Hasil |
|---|---|
| `systemctl status cloudflared-portofolio` | `active (running)`, enabled, `Main PID` cloudflared, `/usr/bin/cloudflared --no-autoupdate tunnel run` |
| `journalctl ... grep "Registered tunnel connection"` | 4 koneksi (`connIndex=0..3`), `protocol=quic`, edge `sin11/sin02/cgk02`, `ip=198.41.200.x/198.41.192.x` |
| `curl -I https://www.dasril.my.id/` | `HTTP/2 200`, `server: cloudflare`, `content-type: text/html; charset=utf-8` |
| `/`, `/en/`, `/proyek/`, `/en/projects/`, `/cv/`, `/en/cv/`, PDF CV | 200 semua (PDF `application/pdf`, 68819 B) |
| `/tidak-ada` | 404 dengan `<title>Halaman tidak ditemukan — Muhammad Dasril Asdar</title>` |
| `curl -sI --resolve dasril.my.id:443:172.67.175.127 https://dasril.my.id/` (apex) | `HTTP/2 200`, `server: cloudflare` (22571 B; `/en/` 200 22587 B lewat `104.21.31.84`). DoH apex: A `172.67.175.127`/`104.21.31.84`, AAAA `2606:4700:3035::6815:1f54`. Resolver lokal kadang NODATA untuk A — lihat Troubleshooting |
| `curl -sI https://dasril.my.id/en` (redirect trailing-slash, sebelum fix) | `301`, `location: http://dasril.my.id/en/` — skema turun ke http (A1) |
| `curl -sI --resolve dasril.my.id:443:104.21.31.84 https://dasril.my.id/en` (sesudah fix 2026-12-23) | `301`, `location: /en/` (relatif; sama untuk `/proyek` → `/proyek/`, `/cv` → `/cv/`) |
| Header keamanan di 200 `/` dan 404 `/tidak-ada-xyz` (via edge) | `x-content-type-options: nosniff`, `referrer-policy: strict-origin-when-cross-origin`, `x-frame-options: SAMEORIGIN`, `permissions-policy: geolocation=(), microphone=(), camera=()`, `strict-transport-security: max-age=86400` |
| Ukuran halaman setelah perubahan | `/` 22169 B (= `index.html`), `/en/` 22185 B, `/cv/` 12507 B, `/proyek/` 8954 B — sama dengan file di `/srv/portofolio` |
| Aset PDF CV | origin kirim header keamanan; edge masih `cf-cache-status: HIT` (`age: 1467`) dari cache lama tanpa header — hilang sendiri setelah TTL 7 hari atau purge cache di dashboard. HSTS tetap berlaku per-host |

## Tunnel remote-managed (sudah dijalankan 2026-12-23)

Tunnel `portofolio` (UUID `<tunnel-uuid>`, akun Cloudflare `<account-id>`, zone `dasril.my.id` id `<zone-id>` — nilai asli di catatan operasional vault, privat) dibuat lewat dashboard Cloudflare; DNS `dasril.my.id` (`@`) dan `www.dasril.my.id` → CNAME proxied `<tunnel-uuid>.cfargotunnel.com` (apex di-flatten otomatis oleh Cloudflare jadi A `172.67.175.127`/`104.21.31.84` + AAAA `2606:4700:3035::6815:1f54`). Konektor di VM app memakai token, bukan `cloudflared login`:

```bash
# 1) token dari dashboard (Zero Trust → Networks → Tunnels → portofolio → Configure)
#    simpan ke /etc/cloudflared/tunnel.env (root:root 600) berisi TUNNEL_TOKEN=...
sudo install -m 600 -o root -g root /tmp/tunnel-token.env /etc/cloudflared/tunnel.env
rm -f /tmp/tunnel-token.env

# 2) unit systemd seperti bagian 4 (EnvironmentFile + `tunnel run`, tanpa --config)

# 3) aktifkan + uji
sudo systemctl daemon-reload && sudo systemctl enable --now cloudflared-portofolio.service
sudo journalctl -u cloudflared-portofolio.service -n 50 --no-pager   # cari "Registered tunnel connection"
curl -sI https://www.dasril.my.id/ | head -3                        # 200
```

Mengubah ingress/hostname: edit di dashboard Cloudflare (remote config) — cloudflared akan menerima konfigurasi baru otomatis (`Updated to new configuration ...` di journal), tanpa restart. Mengganti token: tulis ulang `/etc/cloudflared/tunnel.env` lalu `sudo systemctl restart cloudflared-portofolio.service`.

Alternatif lama (locally-managed: `cloudflared tunnel login` → `tunnel create` → `config.yml` + `<UUID>.json`) tidak dipakai karena butuh `cert.pem` hasil login interaktif browser.

### Origin di robots.txt & sitemap.xml (sudah: `https://dasril.my.id`)

`robots.txt` dan `sitemap.xml` di VM dev sudah memakai origin final `https://dasril.my.id` (commit `3b43fdb`); tidak ada lagi `http://<LAN-IP>` di keduanya. Kalau domain berubah lagi:

```bash
cd ~/projects/portofolio
sed -i 's#https://dasril\.my\.id#https://<domain-baru>#g' robots.txt sitemap.xml
git diff --stat && git commit -am "seo: origin sitemap/robots ke domain baru"
# lalu rsync ulang seperti langkah 2
```

Cek tidak ada sisa alamat LAN di konten deploy: `grep -rnE '192\.168\.[0-9]+\.' --exclude-dir=.git --exclude-dir=docs .` (hasil harus kosong; `docs/` dan `README.md` tidak ikut di-rsync).

## Troubleshooting

```bash
# di VM app
systemctl status nginx --no-pager                     # web server hidup?
ss -ltnp | grep ':80 '                                # ada yang listen di :80? (nginx)
curl -sI http://127.0.0.1/ | head -3                   # 200 dari origin lokal?
sudo nginx -t                                        # config nginx valid?
sudo journalctl -u nginx -n 30 --no-pager             # error nginx

systemctl status cloudflared-portofolio.service --no-pager   # enabled + active (running)
sudo journalctl -u cloudflared-portofolio.service -n 50 --no-pager | grep -E "Registered tunnel connection|ERR|WRN"
sudo ls -l /etc/cloudflared/                          # tunnel.env 600 root:root; config.yml tidak dirujuk unit
sudo systemctl show cloudflared-portofolio -p EnvironmentFiles -p ExecStart
ss -ltnp | grep -E ':443|:20241'                      # tak ada :443; metrics cloudflared di 127.0.0.1:20241
dig +short A www.dasril.my.id @1.1.1.1               # 104.21.31.84 / 172.67.175.127
curl -s -H 'accept: application/dns-json' 'https://cloudflare-dns.com/dns-query?name=dasril.my.id&type=A'   # apex via DoH (resolver lokal bisa NODATA)
```

Gejala umum:

| Gejala | Cek |
|---|---|
| `curl https://www.dasril.my.id` 502/1033 | tunnel hidup tapi origin mati: `systemctl status nginx`, `ss -ltnp \| grep ':80 '`, `curl -I http://127.0.0.1/` |
| cloudflared mati / restart loop | `journalctl -u cloudflared-portofolio`; cek `/etc/cloudflared/tunnel.env` ada, 600 root:root, berisi `TUNNEL_TOKEN=` valid (satu baris, tanpa kutip) |
| Service active tapi halaman 404 dari Cloudflare | ingress remote di dashboard tidak memuat hostname yang diuji, atau fallback `http_status:404` yang kena |
| `curl https://dasril.my.id` (apex, tanpa `www`) exit 7 `Couldn't connect to server` / `Could not resolve host`, padahal `curl https://www.dasril.my.id` 200 | resolver lokal homelab (systemd-resolved/router) masih NODATA untuk A apex dan hanya memberi AAAA; host tanpa route IPv6 lalu gagal konek. DNS di Cloudflare sudah benar (apex + www → tunnel, proxied; DoH menjawab A `172.67.175.127`, `104.21.31.84`). Verifikasi tanpa resolver lokal: `curl -s --resolve dasril.my.id:443:172.67.175.127 -o /dev/null -w '%{http_code}\n' https://dasril.my.id/` → 200, atau DoH `curl -s -H 'accept: application/dns-json' 'https://cloudflare-dns.com/dns-query?name=dasril.my.id&type=A'`. Coba `sudo resolvectl flush-caches` / ganti resolver; cache negatif SOA berlaku sampai 1800 s |
| `journalctl -u cloudflared-portofolio` berisi `QUIC` gagal (`failed to dial to edge with quic`, `timeout`, `UDP Connectivity ... FAIL`) / konektor tidak pernah `Registered tunnel connection` | UDP 7844 ke edge diblokir jaringan/ISP: `sudo journalctl -u cloudflared-portofolio -n 100 --no-pager \| grep -iE "quic\|http2\|ERR"`. Bandingkan: log sehat menampilkan `precheck ... UDP Connectivity ... PASS` dan `suggested_protocol=quic`. Kalau QUIC gagal, paksa HTTP/2: tambahkan `--protocol http2` ke `ExecStart` di unit (`ExecStart=/usr/bin/cloudflared --no-autoupdate --protocol http2 tunnel run`), `sudo systemctl daemon-reload && sudo systemctl restart cloudflared-portofolio`, lalu cek journal harus ada `Registered tunnel connection ... protocol=http2`. Bisa juga coba manual dulu tanpa mengubah unit: `sudo bash -c 'set -a; . /etc/cloudflared/tunnel.env; set +a; exec /usr/bin/cloudflared --no-autoupdate tunnel --protocol http2 run'` (Ctrl+C untuk berhenti; token tidak muncul di shell history karena dibaca dari file) |
| Token bocor | rotasi di dashboard (Refresh token / recreate tunnel), tulis ulang `/etc/cloudflared/tunnel.env`, `sudo systemctl restart cloudflared-portofolio`, dan hapus salinan lama di disk mana pun |
| Halaman lama masih tampil | cache browser/Cloudflare: `curl -sI -H "Cache-Control: no-cache" https://www.dasril.my.id/`, atau purge cache di dashboard |

## Rollback

| Yang diubah | Cara kembali |
|---|---|
| Site nginx | `sudo rm /etc/nginx/sites-enabled/portofolio && sudo ln -s /etc/nginx/sites-available/default /etc/nginx/sites-enabled/default && sudo nginx -t && sudo systemctl reload nginx` |
| Config nginx sebelum header/absolute_redirect | `sudo cp -a /etc/nginx/sites-available/portofolio.bak-2026-12-23-1818 /etc/nginx/sites-available/portofolio && sudo rm -f /etc/nginx/snippets/portofolio-headers.conf && sudo nginx -t && sudo systemctl reload nginx` (HSTS yang sudah terlanjur dikirim klien tetap aktif sampai `max-age` habis, maks 1 hari) |
| Drop-in nginx restart | `sudo rm /etc/systemd/system/nginx.service.d/restart-always.conf && sudo systemctl daemon-reload && sudo systemctl restart nginx` |
| nginx-light | `sudo apt-get remove --purge nginx-light nginx-common` |
| `/srv/portofolio` | `sudo rm -rf /srv/portofolio` (isi bisa di-deploy ulang dari VM dev) |
| cloudflared | `sudo systemctl disable --now cloudflared-portofolio.service; sudo rm /etc/systemd/system/cloudflared-portofolio.service; sudo dpkg -r cloudflared; sudo systemctl daemon-reload` |
| Unit tunnel (kembali ke versi sebelum token) | `sudo cp -a /etc/systemd/system/cloudflared-portofolio.service.bak-2026-12-23-1751 /etc/systemd/system/cloudflared-portofolio.service && sudo systemctl daemon-reload` (unit lama: `--config /etc/cloudflared/config.yml`, disabled) |
| Kredensial tunnel | `sudo rm /etc/cloudflared/tunnel.env; sudo systemctl disable --now cloudflared-portofolio.service` (token juga perlu di-refresh di dashboard Cloudflare) |
| Kunci deploy VM dev→VM app | lihat catatan operasional di vault (privat) |
