# BIG'S Lawn Service LLC — contenido del cliente

Todo lo propio de **BIG'S Lawn Service** (Salem, OR): datos, servicios, fotos, logo, publicidad y el
script que los carga en su página. El **motor** de la página y los instaladores viven en
[`sitios-clientes`](https://github.com/mmrobeerto-ops/sitios-clientes).

| | |
|---|---|
| Página | https://bigslawn.com · panel `/admin` (usuario `martin`) |
| Servidor | DigitalOcean SFO2 · 167.99.160.90 · `/opt/sitios/bigs` (app), `/var/lib/sitios/bigs` (datos) |
| Puerto | 8101 |

## Qué hay aquí
- `PERFIL.md` — datos confirmados del cliente, servicios y precios.
- `setup_bigs.py` — carga servicios, textos, fotos y reseñas en el panel.
- `content_es.json` — traducción al español de los textos del cliente.
- `fotos/`, `logo.png`, `publicidad/` — imágenes (sin EXIF/GPS; placas y números de casa difuminados).
- `cargar.sh` — corre `setup_bigs.py` contra el sitio instalado en el servidor.
- `vercel/` — vista previa en Vercel (necesita el repo `sitios-clientes` al lado).

## Cargar o recargar los datos en el servidor
```bash
git clone https://github.com/mmrobeerto-ops/bigs-lawn-.git /root/bigs-lawn   # una vez
git -C /root/bigs-lawn pull && sudo bash /root/bigs-lawn/cargar.sh bigs
```
⚠️ Reemplaza fotos y reseñas por las de este repo. No lo corras si Martin ya subió las suyas desde el panel.

## Reglas
- Fotos: quitar EXIF/GPS y difuminar números de casa y placas antes de subirlas.
- Nunca guardar contraseñas, tokens ni llaves aquí: el repositorio es público.
