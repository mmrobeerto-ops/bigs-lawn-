"""Arma la vista previa de BIG'S para Vercel.

Uso (con el repo del motor clonado al lado):
    python vercel/build_vercel.py ../sitios-clientes   ->  vercel/out/
Después:  cd vercel/out && npx vercel deploy --prod -e JARDIN_ADMIN_TOKEN=<clave-del-panel>

Vercel detecta FastAPI y usa `index.py` como entrada. El motor (`app/` de sitios-clientes) se copia como
`jardin/` para que Vercel no lo confunda con otro punto de entrada.
"""
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CLIENT = HERE.parent
ENGINE = Path(sys.argv[1] if len(sys.argv) > 1 else CLIENT.parent / "sitios-clientes").resolve()
if not (ENGINE / "app" / "main.py").exists():
    sys.exit(f"No encuentro el motor en {ENGINE}/app. Pasa la ruta de sitios-clientes como argumento.")
OUT = HERE / "out"

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)
shutil.copytree(ENGINE / "app", OUT / "jardin", ignore=shutil.ignore_patterns("__pycache__"))
(OUT / "seed").mkdir()
for f in ("setup_bigs.py", "logo.png", "content_es.json"):
    shutil.copy(CLIENT / f, OUT / "seed")
(OUT / ".vercelignore").write_text(".env*\n.vercel\n")
shutil.copytree(CLIENT / "fotos", OUT / "seed" / "fotos")
shutil.copy(HERE / "vercel_index.py", OUT / "index.py")
# tzdata: los servidores de Vercel no traen la base de zonas horarias que usa zoneinfo
(OUT / "requirements.txt").write_text("fastapi>=0.100.0\npydantic>=2.0\npython-multipart>=0.0.6\nhttpx>=0.24.0\ntzdata\n")
(OUT / ".python-version").write_text("3.12\n")
print(OUT)
