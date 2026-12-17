#!/usr/bin/env bash
# Sube SOLO el video de portada (fotos/hero-video.mp4). No toca fotos, reseñas ni textos.
#   sudo bash /root/bigs-lawn/cargar-video.sh [SLUG]
set -euo pipefail
SLUG="${1:-bigs}"
C="$(cd "$(dirname "$0")" && pwd)"
ENVF="/etc/sitios/$SLUG.env"
[ -f "$ENVF" ] || { echo "No existe $ENVF"; exit 1; }
set -a; . "$ENVF"; set +a
curl -fsS -H "Authorization: Bearer $JARDIN_ADMIN_TOKEN" -F "file=@$C/fotos/hero-video.mp4;type=video/mp4" \
  "http://127.0.0.1:$SITIO_PUERTO/api/admin/hero-video" >/dev/null && echo "Video de portada actualizado ✔"
