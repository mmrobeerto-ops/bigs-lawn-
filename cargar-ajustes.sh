#!/usr/bin/env bash
# Sube SOLO algunos ajustes de setup_bigs.py (textos de portada, promoción de temporada, orden) y SUMA las
# traducciones de content_es.json a las que ya hay. No toca fotos, reseñas, servicios ni el resto del panel.
#   sudo bash /root/bigs-lawn/cargar-ajustes.sh [SLUG] [clave ...]
#   sin claves = textos de portada, promoción, orden, fondo y secciones "por qué elegirnos" y "conocimiento local"
#   (también sube las fotos de esas secciones)
set -euo pipefail
SLUG="${1:-bigs}"; shift || true
C="$(cd "$(dirname "$0")" && pwd)"
ENVF="/etc/sitios/$SLUG.env"
[ -f "$ENVF" ] || { echo "No existe $ENVF"; exit 1; }
set -a; . "$ENVF"; set +a
cd "$C" && "/opt/sitios/$SLUG/venv/bin/python" - "$@" <<PY
import os, sys, json, httpx, setup_bigs
keys = sys.argv[1:] or ["tagline", "about", "promo_text", "est_default_package", "work_first", "bg_style",
                        "why_title", "why_items", "local_title", "local_text", "local_items"]
c = httpx.Client(base_url="http://127.0.0.1:$SITIO_PUERTO", headers={"Authorization": "Bearer " + os.environ["JARDIN_ADMIN_TOKEN"]}, timeout=30)
actual = c.get("/api/admin/settings").raise_for_status().json()
es = json.loads(actual.get("content_es") or "{}")
es.update(json.load(open("content_es.json", encoding="utf-8")))
body = {k: setup_bigs.SETTINGS[k] for k in keys}
body["content_es"] = es
c.put("/api/admin/settings", json=body).raise_for_status()
for k in keys:
    print(f"  {k}: {actual.get(k)!r:.60} → {setup_bigs.SETTINGS[k]!r:.60}")
for kind, name in setup_bigs.SECTION_PHOTOS.items():
    with open(os.path.join("fotos", name), "rb") as f:
        r = c.post(f"/api/admin/site-image/{kind}", files={"file": (os.path.basename(name), f, "image/jpeg")})
    print(f"  foto {kind}: " + ("✔" if r.is_success else f"no se subió ({r.status_code}): actualice el motor"))
print("Ajustes cargados ✔")
PY
