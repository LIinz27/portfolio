# DEPLOY — situs portofolio (VM101 + Cloudflare Tunnel)

Status per 2026-12-23: **web server hidup di VM101; origin situs `https://dasril.my.id`; tunnel menunggu zone Cloudflare + nameserver Cloudflare disalin Sir di panel IDwebhost**.
Domain `dasril.my.id` sudah dibeli Sir di IDwebhost (2026-12-23). Langkah tunnel (bagian "Langkah yang menunggu domain") tinggal dijalankan setelah zone Cloudflare ada.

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
| nginx | `nginx-light` 1.24.0 (apt, Ubuntu 24.04), aktif + enabled |
| Site config | `/etc/nginx/sites-available/portofolio` (symlink di `sites-enabled/`, `default` dinonaktifkan; salinan lama `default.bak-<tanggal>`) |
| Web root | `/srv/portofolio` (root:root, dir 755, file 644) |
| cloudflared | deb resmi Cloudflare 2026.12.2 → `/usr/bin/cloudflared` |
| User sistem | `cloudflared` (nologin, pemilik `/etc/cloudflared`) |
| Tunnel config | `/etc/cloudflared/config.yml.example` (template, belum ada `config.yml`) |
| Unit tunnel | `/etc/systemd/system/cloudflared-portofolio.service` — **disabled**, menunggu kredensial tunnel |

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

```bash
curl -fsSL -o /tmp/cloudflared-linux-amd64.deb \
  https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64.deb
sudo dpkg -i /tmp/cloudflared-linux-amd64.deb
cloudflared --version    # 2026.12.2
```

Paket deb tidak membawa systemd unit; unit dibuat sendiri (`cloudflared-portofolio.service`) agar path config jelas dan tidak bentrok dengan `cloudflared.service` bawaan paket bila suatu saat muncul.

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

## Langkah yang menunggu domain (belum dijalankan)

Prasyarat: Sir sudah punya domain dan domain itu aktif (zone) di akun Cloudflare. Jangan jalankan `cloudflared login` sebelum ini ada — login butuh browser dan zone.

```bash
ssh liinz@192.168.11.101

# 1) login sekali (interaktif, buka URL di browser, pilih zone domain)
cloudflared tunnel login                     # menulis ~/.cloudflared/cert.pem milik liinz

# 2) buat tunnel bernama, mis. portfolio
cloudflared tunnel create portfolio          # menghasilkan <UUID>.json + mencetak UUID
sudo install -o cloudflared -g cloudflared -m 640 ~/.cloudflared/<UUID>.json /etc/cloudflared/<UUID>.json

# 3) tulis config nyata dari template
sudo cp /etc/cloudflared/config.yml.example /etc/cloudflared/config.yml
sudo sed -i 's#<TUNNEL_UUID>#<UUID>#g; s#<DOMAIN>#<domain-atau-subdomain>#g' /etc/cloudflared/config.yml
sudo chown cloudflared:cloudflared /etc/cloudflared/config.yml && sudo chmod 640 /etc/cloudflared/config.yml
cat /etc/cloudflared/config.yml.example   # bentuk yang diharapkan

# 4) arahkan DNS ke tunnel (butuh cert.pem dari langkah 1)
cloudflared tunnel route dns portfolio <subdomain>.<domain>

# 5) nyalakan service + uji
sudo systemctl enable --now cloudflared-portofolio.service
systemctl status cloudflared-portofolio.service --no-pager
journalctl -u cloudflared-portofolio.service -n 20 --no-pager
curl -I https://<subdomain>.<domain>    # harus 200
```

Catatan: `cert.pem` hasil `login` tidak dipakai service (service hanya butuh `<UUID>.json` + `config.yml`); boleh dihapus setelah `route dns` selesai, atau disimpan di `~/.cloudflared/` milik liinz.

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

## Rollback

| Yang diubah | Cara kembali |
|---|---|
| Site nginx | `sudo rm /etc/nginx/sites-enabled/portofolio && sudo ln -s /etc/nginx/sites-available/default /etc/nginx/sites-enabled/default && sudo nginx -t && sudo systemctl reload nginx` |
| nginx-light | `sudo apt-get remove --purge nginx-light nginx-common` |
| `/srv/portofolio` | `sudo rm -rf /srv/portofolio` (isi bisa di-deploy ulang dari VM103) |
| cloudflared | `sudo systemctl disable --now cloudflared-portofolio.service; sudo rm /etc/systemd/system/cloudflared-portofolio.service; sudo dpkg -r cloudflared; sudo systemctl daemon-reload` |
| Kunci deploy VM103→VM101 | hapus baris `web-deploy-vm103->vm101` di `~/.ssh/authorized_keys` VM101 (salinan: `authorized_keys.bak-<tanggal>`) |
