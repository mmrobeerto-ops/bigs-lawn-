#!/usr/bin/env bash
# Carga SOLO las reglas del asistente de WhatsApp (agent_instructions de setup_bigs.py).
# No toca fotos, reseñas, servicios ni textos.   sudo bash /root/bigs-lawn/cargar-agente.sh [SLUG]
set -euo pipefail
SLUG="${1:-bigs}"
C="$(cd "$(dirname "$0")" && pwd)"
ENVF="/etc/sitios/$SLUG.env"
[ -f "$ENVF" ] || { echo "No existe $ENVF"; exit 1; }
set -a; . "$ENVF"; set +a
cd "$C" && "/opt/sitios/$SLUG/venv/bin/python" - <<PY
import os, httpx, setup_bigs
c = httpx.Client(base_url="http://127.0.0.1:$SITIO_PUERTO", headers={"Authorization": "Bearer " + os.environ["JARDIN_ADMIN_TOKEN"]}, timeout=30)
c.put("/api/admin/settings", json={"agent_instructions": setup_bigs.SETTINGS["agent_instructions"], "agent_on": "1"}).raise_for_status()
print("Reglas del asistente cargadas ✔")
PY
