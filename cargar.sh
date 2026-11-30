#!/usr/bin/env bash
# Carga los datos de BIG'S Lawn Service (servicios, fotos, videos, reseñas, logo, español)
# en un sitio YA instalado con el motor de sitios-clientes (instalar-sitio.sh).
#   En el servidor:   sudo bash /root/bigs-lawn/cargar.sh  [SLUG]
# OJO: REEMPLAZA las fotos y las reseñas por las de este repo. No usar en un sitio
# donde el cliente ya subió fotos/reseñas propias desde el panel.
set -euo pipefail
SLUG="${1:-bigs}"
C="$(cd "$(dirname "$0")" && pwd)"
ENVF="/etc/sitios/$SLUG.env"
[ -f "$ENVF" ] || { echo "No existe $ENVF. Primero corre instalar-sitio.sh de sitios-clientes"; exit 1; }
set -a; . "$ENVF"; set +a
"/opt/sitios/$SLUG/venv/bin/python" "$C/setup_bigs.py" --url "http://127.0.0.1:$SITIO_PUERTO" \
  --logo "$C/logo.png" --photos "$C/fotos" --reviews
