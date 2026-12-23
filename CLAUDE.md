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
- `cargar-ajustes.sh` — sube los textos de portada, la promoción, el orden y las secciones "Por qué elegirnos" y "Conocemos la zona" con sus fotos (no toca la galería ni las reseñas).
- `fotos/ambiente/` — fotos de ambiente (no son trabajos de BIG'S): solo de fondo, nunca en la galería.
- `publicidad/guia-fotos-martin.md` — qué fotos tomar y cómo.
- `publicidad/facebook/` — paquete de Facebook/Instagram (perfil, portada, publicaciones, anuncios), hecho con `publicidad/generar_facebook.py` + `render_html.js`; plan en `publicidad/plan-facebook.md`.
- `cargar-logo.sh` — sube solo el logo y su versión clara (`logo.png`, `logo-claro.png`; vectores en `logo-vector/`, original en `logo-original.png`).
- `cargar-video.sh` — sube solo el video de portada (`fotos/hero-video.mp4`, hecho con `publicidad/generar_video_portada.py`).
- `cargar-agente.sh` — carga solo las reglas del asistente de WhatsApp (no toca fotos ni reseñas).
- `vercel/` — vista previa en Vercel (necesita el repo `sitios-clientes` al lado).

## Cargar o recargar los datos en el servidor
```bash
git clone https://github.com/mmrobeerto-ops/bigs-lawn-.git /root/bigs-lawn   # una vez
git -C /root/bigs-lawn pull && sudo bash /root/bigs-lawn/cargar.sh bigs
```
⚠️ Reemplaza fotos y reseñas por las de este repo. No lo corras si Martin ya subió las suyas desde el panel.

## Asistente de WhatsApp — (971) 388-0768
Viene en el motor (`sitios-clientes/app/agente_wa.py`). Contesta en inglés y español con los datos del panel; las reglas
propias de BIG'S están en `setup_bigs.py` → `agent_instructions` (también se editan en `/admin` → 💬 WhatsApp).
Conectar (una vez, en el servidor): `sudo bash /root/sitios-clientes/deploy/servidor/configurar-whatsapp.sh bigs bigslawn.com`.
Agenda citas (quedan pendientes en el calendario), guarda cotizaciones y avisa a Martin por correo de cada una.
Las claves (360dialog/Meta, Claude y la contraseña de aplicación de Gmail) van solo en `/etc/sitios/bigs.env` y en Bitwarden.

## Reglas
- Fotos: quitar EXIF/GPS y difuminar números de casa y placas antes de subirlas.
- Nunca guardar contraseñas, tokens ni llaves aquí: el repositorio es público.
