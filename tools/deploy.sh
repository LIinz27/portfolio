#!/usr/bin/env bash
# Deploy situs portofolio ke server web (VM app) di /srv/portofolio. Jalankan dari root repo di VM dev.
# Skrip ini ada di tools/ — dan tools/ sendiri tidak pernah ikut ter-deploy.
set -euo pipefail
cd "$(dirname "$0")/.."

# Host SSH tujuan = alias Host di ~/.ssh/config mesin ini. Nama alias tidak ditulis di
# repo publik; set lewat env tiap kali (atau di shell rc): DEPLOY_HOST=<alias>.
# Detail akses + nilainya: catatan operasional di vault (privat).
HOST="${DEPLOY_HOST:-}"
if [ -z "$HOST" ]; then
  echo "GAGAL: set DEPLOY_HOST=<alias Host di ~/.ssh/config> (lihat catatan operasional di vault)" >&2
  exit 1
fi

# Tidak boleh publik: .git, docs/ (audit, mockup, screenshot), tools/ (gen.py,
# build-vendor.sh), README.md/.gitignore, plus sisa build/cache. Pola diawali "/"
# supaya hanya kena di root repo (tanpa itu `vendor` ikut membuang assets/vendor/).
# --delete-excluded: yang ter-exclude juga dihapus dari VM app, jadi sisa deploy lama
# (mis. tools/) ikut bersih — --delete biasa tidak menyentuh file ter-exclude.
EXCLUDES=(
  --exclude=/.git
  --exclude=/docs
  --exclude=/tools
  --exclude=/.gitignore
  --exclude=/README.md
  --exclude=/node_modules
  --exclude=/vendor
  --exclude=/.cache
)

rsync -a --delete --delete-excluded --itemize-changes "${EXCLUDES[@]}" \
  --rsync-path="sudo rsync" --chown=root:root --chmod=D755,F644 \
  ./ "$HOST":/srv/portofolio/

# Pagar: gagal kalau ada yang terlewat ter-deploy.
ssh "$HOST" 'for p in tools docs .git tools/gen.py tools/build-vendor.sh; do
  if [ -e "/srv/portofolio/$p" ]; then echo "GAGAL: /srv/portofolio/$p masih ada" >&2; exit 1; fi
done; echo "OK: /srv/portofolio bersih dari tools/ dan docs/"'
