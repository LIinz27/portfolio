# DEPLOY — situs portofolio (VM101 + Cloudflare Tunnel)

Status per 2026-12-23: **web server nginx hidup di VM101 + tunnel `cloudflared-portofolio` enabled+active (tunnel remote-managed via token); `https://www.dasril.my.id/` 200 lewat tunnel**.
Domain `dasril.my.id` aktif di Cloudflare (NS `ali`/`toby.ns.cloudflare.com`). Tunnel diatur remote dari dashboard Cloudflare (ingress di sisi Cloudflare, **tanpa `config.yml`**; token di `/etc/cloudflared/tunnel.env`). Sisa terbuka: apex `dasril.my.id` (tanpa `www`) belum menjawab A record di NS authoritative Cloudflare — lihat Troubleshooting.

## Prasyarat

| Kebutuhan | Detail |
|---|---|
| Akses SSH ke VM101 | `ssh liinz@192.168.11.101`, user `liinz` punya sudo NOPASSWD; entri `~/.ssh/config` dengan `Host vm101` (lihat bagian 2) memudahkan rsync |
| Mesin build | VM103 (`ssh dev`, `~/projects/portofolio`) — situs statis tanpa build step; yang dikirim isi repo apa adanya |
| Paket web server | `nginx-light` (apt, Ubuntu 24.04) → `/usr/sbin/nginx`, unit bawaan `nginx.service` ke `/lib/systemd/system/nginx.service`, port `:80` |
| Binary cloudflared | paket deb resmi Cloudflare (`cloudflared-linux-amd64.deb`, versi saat ini 2026.12.2 → `/usr/bin/cloudflared`), atau binary static `cloudflared-linux-amd64` |
| Akun Cloudflare + zone | akun Cloudflare dengan zone `dasril.my.id` aktif (nameserver sudah diarahkan ke Cloudflare); dibutuhkan hanya untuk tunnel + DNS |
| rsync | di VM103 (`rsync` atau GNU tar/ssh sebagai cadangan), di VM101 untuk `--rsync-path="sudo rsync"` |
| Tidak butuh | port forward router (tunnel = outbound), cert TLS di VM101 (TLS ditangani Cloudflare edge), Node/build tool (situs statis murni) |

## Arsitektur

```
Internet ──HTTPS──> Cloudflare edge ──tunnel (outbound)──> cloudflared (VM101)
                                                              │
                                                              ▼
                                                        nginx :80 /srv/portofolio
```

- Situs statis murni, tanpa build step. Yang di-deploy = isi repo apa adanya, minus `.git/`, `docs/`, `README.md`, `.gitignore`.
- Tidak ada port forward di router. `cloudflared` hanya membuat koneksi keluar ke Cloudflare.
- nginx listen di `:80` pada semua interface (bisa diakses dari LAN untuk pratinjau); tunnel mengarah ke `http://127.0.0.1:80`.

## VM101 — yang sudah terpasang

| Komponen | Detail |
|---|---|
| nginx | `nginx-light` 1.24.0 (apt, Ubuntu 24.04), aktif + enabled; drop-in `/etc/systemd/system/nginx.service.d/restart-always.conf` (`Restart=always`, `RestartSec=2`) agar otomatis hidup lagi bila crash |
| Site config | `/etc/nginx/sites-available/portofolio` (symlink di `sites-enabled/`, `default` dinonaktifkan; salinan lama `default.bak-<tanggal>`) |
| Web root | `/srv/portofolio` (root:root, dir 755, file 644) |
| cloudflared | deb resmi Cloudflare 2026.12.2 → `/usr/bin/cloudflared`; `command -v cloudflared` = `/usr/local/bin/cloudflared` (symlink ke binary deb), sha256 `758796d8…da51c2` |
| User sistem | `cloudflared` (nologin, pemilik `/etc/cloudflared`) |
| Tunnel | `portofolio`, UUID `1d176e3e-928e-4b5a-aad1-395896ff6150` (akun Cloudflare `74947a08fb6718d9beb3b8f13b2eca1f`), remote-managed |
| Kredensial tunnel | `/etc/cloudflared/tunnel.env` (`root:root 600`) berisi `TUNNEL_TOKEN=<token>`; **jangan di-commit/di-echo**. Tanpa `cert.pem`/`<UUID>.json` |
| Ingress (remote, di dashboard Cloudflare) | `dasril.my.id -> http://localhost:80`, `www.dasril.my.id -> http://localhost:80`, fallback `http_status:404` |
| Config lokal | `/etc/cloudflared/config.yml.example` (template) dan `config.yml.unused` (placeholder lama, tidak dipakai unit) |
| Unit tunnel | `/etc/systemd/system/cloudflared-portofolio.service` — **enabled + active**, `EnvironmentFile=/etc/cloudflared/tunnel.env`, `ExecStart=/usr/bin/cloudflared --no-autoupdate tunnel run` (`Restart=always`, `RestartSec=5s`) |

### 1. Pasang nginx + web root (reproduksi)

```bash
ssh liinz@192.168.11.101
sudo apt-get update && sudo apt-get install -y nginx-light
sudo install -d -o root -g root -m 755 /srv/portofolio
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

    access_log /var/log/nginx/portofolio.access.log;
    error_log  /var/log/nginx/portofolio.error.log;

    error_page 404 /404.html;

    location / {
        try_files $uri $uri/ =404;
    }

    location = /404.html {
        internal;
    }

    location ~* \.(css|js|woff2|svg|pdf|png|jpg|jpeg|webp|ico)$ {
        expires 7d;
        add_header Cache-Control "public";
        try_files $uri =404;
    }

    location ~ /\. {
        deny all;
    }
}
```

Aktifkan:

```bash
sudo cp -a /etc/nginx/sites-available/default /etc/nginx/sites-available/default.bak-$(date +%F)
sudo install -o root -g root -m 644 portofolio.conf /etc/nginx/sites-available/portofolio
sudo ln -sfn /etc/nginx/sites-available/portofolio /etc/nginx/sites-enabled/portofolio
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t && sudo systemctl reload nginx
```

### 2. Salin situs dari VM103 ke VM101

Satu kali di VM103 (kunci khusus deploy, dibatasi `from="192.168.11.103"` di `authorized_keys` VM101):

```bash
# di VM103
test -f ~/.ssh/id_ed25519_web_deploy || ssh-keygen -t ed25519 -N "" -C "web-deploy-vm103->vm101" -f ~/.ssh/id_ed25519_web_deploy
cat >> ~/.ssh/config <<'EOF'
Host vm101
  HostName 192.168.11.101
  User liinz
  IdentityFile ~/.ssh/id_ed25519_web_deploy
  IdentitiesOnly yes
EOF
chmod 600 ~/.ssh/config
cat ~/.ssh/id_ed25519_web_deploy.pub   # baris ini ditambahkan ke ~/.ssh/authorized_keys liinz@192.168.11.101
```

Deploy / update (dari VM103, di folder kerja `~/projects/portofolio`):

```bash
rsync -a --delete --itemize-changes \
  --exclude=.git --exclude=docs --exclude=.gitignore --exclude=README.md \
  --rsync-path="sudo rsync" --chown=root:root --chmod=D755,F644 \
  ./ vm101:/srv/portofolio/
```

Tanpa kunci (jalur cadangan, lewat VM100 yang punya SSH ke keduanya):

```bash
# di VM100
ssh dev 'cd ~/projects/portofolio && tar czf - --exclude=.git --exclude=./docs --exclude=.gitignore --exclude=README.md .' \
  | ssh liinz@192.168.11.101 'sudo tar xzf - -C /srv/portofolio --no-same-owner && sudo chown -R root:root /srv/portofolio'
```

Tidak ada restart nginx yang dibutuhkan untuk update konten (file statis dibaca langsung).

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

Catatan: di VM101 `command -v cloudflared` sekarang menunjuk `/usr/local/bin/cloudflared`, yaitu symlink ke `/usr/bin/cloudflared` (binary dari deb) — `sha256sum /usr/local/bin/cloudflared` = `758796d8…da51c2`. Unit systemd memakai path absolut `/usr/bin/cloudflared`; kalau nanti memasang binary static sungguhan di `/usr/local/bin`, pastikan `command -v` dan isi `ExecStart` menunjuk binary yang sama.

Paket deb tidak membawa systemd unit; unit dibuat sendiri (`cloudflared-portofolio.service`) agar path config jelas dan tidak bentrok dengan `cloudflared.service` bawaan paket bila suatu saat muncul.

### 4. Unit systemd tunnel + config cloudflared

Unit nginx tidak dibuat sendiri — `nginx-light` sudah membawa `nginx.service` (enabled, `ExecStart=/usr/sbin/nginx`), cukup `sudo systemctl enable --now nginx`. Tambahan di VM101: drop-in `restart-always.conf` agar nginx selalu di-restart walau exit 0:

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
Description=Cloudflare Tunnel untuk situs portofolio (VM101)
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

Port yang dipakai: nginx listen `:80` (semua interface, LAN pratinjau); cloudflared tidak membuka port listen publik (hanya koneksi keluar ke Cloudflare) kecuali metrics `127.0.0.1:20241`. Tidak ada listener `:443` di VM101 — TLS ditangani edge Cloudflare.

Pasang/aktifkan:

```bash
sudo install -m 600 -o root -g root /tmp/tunnel-token.env /etc/cloudflared/tunnel.env   # isi: TUNNEL_TOKEN=...
sudo systemctl daemon-reload
sudo systemctl enable --now cloudflared-portofolio.service
sudo journalctl -u cloudflared-portofolio.service -n 50 --no-pager | grep "Registered tunnel connection"
```

## Verifikasi lokal (tanpa domain)

```bash
ssh liinz@192.168.11.101 'ss -ltnp | grep ":80 "; systemctl status nginx --no-pager | head -5'
for u in / /en/ /proyek/ /en/projects/ /cv/ /en/cv/ /assets/css/site.css \
         /assets/js/site.js /assets/cv/cv-dasril-2026-11.pdf \
         /assets/fonts/inter-400.woff2 /sitemap.xml /robots.txt /tidak-ada; do
  printf '%-40s %s\n' "$u" "$(curl -s -o /dev/null -w '%{http_code} %{content_type} %{size_download}B' http://127.0.0.1$u)"
done
curl -s http://127.0.0.1/tidak-ada | grep -o '<title>.*</title>'   # harus halaman 404 kustom
```

Hasil terakhir: semua halaman 200 (/, /en/, /proyek/, /en/projects/, /cv/, /en/cv/), aset 200, path ngawur 404 dengan halaman `404.html` kustom (2041 B).

## Tunnel remote-managed (sudah dijalankan 2026-12-23)

Tunnel `portofolio` (`1d176e3e-928e-4b5a-aad1-395896ff6150`) dibuat lewat dashboard Cloudflare; DNS `dasril.my.id` + `www` → `<UUID>.cfargotunnel.com` (proxied). Konektor di VM101 memakai token, bukan `cloudflared login`:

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

### Setelah domain ada: ganti origin di robots.txt & sitemap.xml (VM103)

`robots.txt` dan `sitemap.xml` masih memakai origin LAN `http://192.168.11.101` (lihat ADR-06 / README). Ganti setelah domain final diputuskan:

```bash
cd ~/projects/portofolio
sed -i 's#http://192\.168\.11\.101#https://<domain>#g' robots.txt sitemap.xml
sed -i 's#Origin sementara.*#Origin final: https://<domain>#' sitemap.xml robots.txt
git commit -am "seo: origin sitemap/robots ke domain final"
# lalu rsync ulang seperti langkah 2
```

Cek tidak ada sisa alamat LAN: `grep -rn "192.168.11.101" --exclude-dir=.git --exclude-dir=docs .`

## Troubleshooting

```bash
# di VM101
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
```

Gejala umum:

| Gejala | Cek |
|---|---|
| `curl https://www.dasril.my.id` 502/1033 | tunnel hidup tapi origin mati: `systemctl status nginx`, `ss -ltnp \| grep ':80 '`, `curl -I http://127.0.0.1/` |
| cloudflared mati / restart loop | `journalctl -u cloudflared-portofolio`; cek `/etc/cloudflared/tunnel.env` ada, 600 root:root, berisi `TUNNEL_TOKEN=` valid (satu baris, tanpa kutip) |
| Service active tapi halaman 404 dari Cloudflare | ingress remote di dashboard tidak memuat hostname yang diuji, atau fallback `http_status:404` yang kena |
| `curl https://dasril.my.id` (apex, tanpa `www`) `Could not resolve host` / connection refused ke IPv6 | apex belum punya A record di NS authoritative (`dig A dasril.my.id @ali.ns.cloudflare.com` kosong; DoH 1.1.1.1/8.8.8.8 sempat menjawab A dari cache). Perbaiki record apex di dashboard Cloudflare (CNAME proxied ke `<UUID>.cfargotunnel.com`, atau A/AAAA ke tunnel) lalu tunggu TTL; sampai itu pakai `www.dasril.my.id` |
| Token bocor | rotasi di dashboard (Refresh token / recreate tunnel), tulis ulang `/etc/cloudflared/tunnel.env`, `sudo systemctl restart cloudflared-portofolio`, dan hapus salinan lama di disk mana pun |
| Halaman lama masih tampil | cache browser/Cloudflare: `curl -sI -H 'Cache-Control: no-cache' https://dasril.my.id`, atau purge cache di dashboard |

## Rollback

| Yang diubah | Cara kembali |
|---|---|
| Site nginx | `sudo rm /etc/nginx/sites-enabled/portofolio && sudo ln -s /etc/nginx/sites-available/default /etc/nginx/sites-enabled/default && sudo nginx -t && sudo systemctl reload nginx` |
| Drop-in nginx restart | `sudo rm /etc/systemd/system/nginx.service.d/restart-always.conf && sudo systemctl daemon-reload && sudo systemctl restart nginx` |
| nginx-light | `sudo apt-get remove --purge nginx-light nginx-common` |
| `/srv/portofolio` | `sudo rm -rf /srv/portofolio` (isi bisa di-deploy ulang dari VM103) |
| cloudflared | `sudo systemctl disable --now cloudflared-portofolio.service; sudo rm /etc/systemd/system/cloudflared-portofolio.service; sudo dpkg -r cloudflared; sudo systemctl daemon-reload` |
| Unit tunnel (kembali ke versi sebelum token) | `sudo cp -a /etc/systemd/system/cloudflared-portofolio.service.bak-2026-12-23-1751 /etc/systemd/system/cloudflared-portofolio.service && sudo systemctl daemon-reload` (unit lama: `--config /etc/cloudflared/config.yml`, disabled) |
| Kredensial tunnel | `sudo rm /etc/cloudflared/tunnel.env; sudo systemctl disable --now cloudflared-portofolio.service` (token juga perlu di-refresh di dashboard Cloudflare) |
| Kunci deploy VM103→VM101 | hapus baris `web-deploy-vm103->vm101` di `~/.ssh/authorized_keys` VM101 (salinan: `authorized_keys.bak-<tanggal>`) |
