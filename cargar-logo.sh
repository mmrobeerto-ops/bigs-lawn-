#!/usr/bin/env bash
# Sube SOLO el logo (logo.png) y su versión clara para fondos oscuros (logo-claro.png). No toca nada más.
#   sudo bash /root/bigs-lawn/cargar-logo.sh [SLUG]
set -euo pipefail
SLUG="${1:-bigs}"
C="$(cd "$(dirname "$0")" && pwd)"
ENVF="/etc/sitios/$SLUG.env"
[ -f "$ENVF" ] || { echo "No existe $ENVF"; exit 1; }
set -a; . "$ENVF"; set +a
URL="http://127.0.0.1:$SITIO_PUERTO/api/admin"
curl -fsS -H "Authorization: Bearer $JARDIN_ADMIN_TOKEN" -F "file=@$C/logo.png;type=image/png" "$URL/logo" >/dev/null && echo "Logo ✔"
curl -fsS -H "Authorization: Bearer $JARDIN_ADMIN_TOKEN" -F "file=@$C/logo-claro.png;type=image/png" "$URL/logo-dark" >/dev/null \
  && echo "Logo claro ✔" || echo "El logo claro no se subió: actualice primero el motor (instalar-sitio.sh)"
