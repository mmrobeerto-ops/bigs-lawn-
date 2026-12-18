#!/usr/bin/env bash
# Sube SOLO el video de portada. No toca fotos, reseñas ni textos.
#   sudo bash /root/bigs-lawn/cargar-video.sh [SLUG] [hiphop|indie]
# Sin segundo argumento sube fotos/hero-video.mp4 (sin sonido); con él, la versión con música.
set -euo pipefail
SLUG="${1:-bigs}"
VID="hero-video${2:+-$2}.mp4"
C="$(cd "$(dirname "$0")" && pwd)"
ENVF="/etc/sitios/$SLUG.env"
[ -f "$C/fotos/$VID" ] || { echo "No existe fotos/$VID"; exit 1; }
[ -f "$ENVF" ] || { echo "No existe $ENVF"; exit 1; }
set -a; . "$ENVF"; set +a
curl -fsS -H "Authorization: Bearer $JARDIN_ADMIN_TOKEN" -F "file=@$C/fotos/$VID;type=video/mp4" \
  "http://127.0.0.1:$SITIO_PUERTO/api/admin/hero-video" >/dev/null && echo "Video de portada actualizado ✔"
