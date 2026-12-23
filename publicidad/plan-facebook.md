# Plan de Facebook e Instagram — BIG'S Lawn Service (Salem / Keizer, OR)

**Meta:** que lleguen mensajes de WhatsApp y llamadas de dueños de casa en Salem y Keizer, y que se conviertan en trabajos.
No buscamos "likes": medimos **conversaciones, presupuestos y trabajos cerrados**.

Las imágenes están en `publicidad/facebook/` y se regeneran con `publicidad/generar_facebook.py`.

---

## 1. Antes de gastar un dólar (semana 0)

| Qué | Cómo |
|---|---|
| Foto de perfil | `01-perfil.jpg` |
| Portada | `02-portada.jpg` (1640×624; lo importante va al centro, así se ve bien en celular) |
| Nombre de la página | **BIG'S Lawn Service LLC** · categoría *Landscaping Company* y *Lawn Care Service* |
| Botón principal | **Enviar mensaje por WhatsApp** → (971) 388-0768 |
| Información | Teléfono, bigslawn.com, horario, zona: Salem, Keizer y alrededores. Descripción: la de `textos-google-nextdoor.md` |
| Instagram | Vincularlo a la página (mismas fotos, se publica una vez para las dos) |
| Contenido inicial | Publicar 3 piezas antes de anunciar (03, 05 y 07), para que quien entre vea una página activa |
| Reseñas | Activar recomendaciones en la página y pedir a 3–5 clientes contentos que dejen una |

**Respuesta rápida:** quien escribe por un anuncio quiere respuesta en minutos. El asistente de WhatsApp contesta al
instante cuando esté conectado; mientras tanto Martin debe responder en menos de 1 hora (más tarde, el cliente ya llamó a otro).

---

## 2. Paquetes

Precios de **presupuesto de anuncios** (se paga directo a Meta con la tarjeta de BIG'S). La administración se cobra aparte.

| | **Básico** | **Crecimiento** ⭐ recomendado | **Temporada fuerte** |
|---|---|---|---|
| Para qué | Presencia y confianza | Mensajes constantes todo el año | Llenar la agenda de primavera |
| Publicaciones | 3 por semana | 3 por semana + historias | 4 por semana + historias + reels |
| Anuncios | — | 1 campaña de mensajes (EN) + 1 en español | Mensajes + remarketing + bark dust |
| Presupuesto de anuncios | $0 | **$10–12/día (~$300–360/mes)** | **$20–25/día (~$600–750/mes)**, feb–may |
| Diseño de piezas nuevas | 4/mes | 8/mes | 12/mes |
| Reporte | Mensual | Cada 2 semanas | Semanal |

**Qué esperar (rango típico de servicios a domicilio en ciudades medianas):** $5–15 por conversación de WhatsApp.
Con $330/mes son ~25–60 conversaciones. Si 1 de cada 4 se vuelve trabajo de ~$175–225, el anuncio se paga solo con
2 trabajos. Los primeros 7–10 días son de aprendizaje: no se juzga la campaña antes de eso.

---

## 3. Campañas (cómo se arman en el Administrador de anuncios)

### Campaña A — "Mensajes Salem" (siempre encendida)
- **Objetivo:** Interacción → **Mensajes** → destino **WhatsApp**.
- **Ubicación: por código postal**, los mismos de la página (`zip_codes` en `setup_bigs.py` / panel):
  **97301, 97302, 97303, 97304, 97305, 97306, 97307, 97317** (Salem, West Salem, South Salem y Keizer).
  Opción "personas que viven en esta ubicación" (no "que estuvieron de paso"). Si Martin agrega códigos en el panel, se agregan aquí.
- **Edad:** 30–65+. **Sin intereses detallados** (que Meta encuentre al público solo: hoy funciona mejor que adivinar intereses).
- **Ubicaciones del anuncio:** Advantage+ (Facebook, Instagram, historias, reels).
- **Anuncios (3 a la vez; Meta reparte el dinero al que mejor funcione):**
  - `09-ad-limpieza-invierno.jpg` (dic–feb) · `03-post-antes-despues-hojas.jpg` · `10-ad-historia.jpg` (historias y reels)
  - De marzo a junio cambiar a `11-ad-bark-dust.jpg`, `04-post-antes-despues-bark.jpg` y `10-ad-historia.jpg`.
- **Presupuesto:** 75 % del total.

### Campaña B — "Mensajes en español"
- Igual que la A, pero **idioma: español** y anuncio `12-ad-espanol.jpg` + `08-post-espanol.jpg`.
- **Presupuesto:** 25 % del total. Poca competencia: suele salir más barato por mensaje.

### Campaña C — Remarketing (solo en Temporada fuerte)
- Público: quien vio 50 % de un video, interactuó con la página o visitó bigslawn.com en los últimos 30 días.
- Anuncio: `05-post-resena.jpg` (la reseña convence a quien ya nos vio). $3–5/día.

### Videos (reels) — lo que más alcance da
Con los clips que ya hay (`fotos/video-*.mp4`) se arman reels de 8–15 s: antes → después, con texto en pantalla y el teléfono
al final. Usar el skill de videos para producirlos. Un reel por semana basta.

---

## 4. Calendario de las primeras 4 semanas (publicaciones normales, sin pagar)

| Semana | Lunes | Miércoles | Viernes |
|---|---|---|---|
| 1 | `07-post-dueno` (presentación) | `03-post-antes-despues-hojas` | `05-post-resena` |
| 2 | `06-post-consejo-hojas` | Reel antes/después | `08-post-espanol` |
| 3 | Antes/después nuevo de Martin | `04-post-antes-despues-bark` | Otra reseña real |
| 4 | Consejo: canaletas antes de la lluvia | Reel del equipo trabajando | `11-ad-bark-dust` ("ya agendamos primavera") |

Horario: **6–8 pm** entre semana o sábado en la mañana (cuando el dueño de casa ve el celular y su jardín).
Historias: 2–3 por semana con fotos crudas del día de trabajo (no tienen que ser perfectas).

---

## 5. Textos

### Anuncio de limpieza de invierno (EN)
- **Texto principal:** Leaves piling up and beds looking tired? We clear leaves, clean beds and gutters, and haul everything
  away — one visit. Owner on every job, 5-star Google reviews, fully insured. Free estimates in Salem & Keizer.
- **Título:** Winter cleanups now booking · **Botón:** Send WhatsApp message

### Anuncio bark dust (EN, feb–may)
- **Texto principal:** Fresh bark dust makes the whole house look better. We pull the weeds, cut clean edges, and deliver
  and spread the bark. Spring fills fast — get your free estimate now.
- **Título:** Fresh bark dust, clean beds · **Botón:** Send WhatsApp message

### Anuncio en español
- **Texto principal:** ¿Su jardín necesita una limpieza? Recogemos hojas, limpiamos camas y canaletas, podamos y ponemos
  bark dust. Nos llevamos toda la basura. Precio claro antes de empezar y presupuesto sin costo en Salem y Keizer.
  Hablamos español.
- **Título:** Jardinería en español · **Botón:** Enviar mensaje de WhatsApp

### Mensaje de bienvenida de WhatsApp (lo ve quien toca el anuncio)
> Hi! Thanks for reaching out to BIG'S Lawn Service 🌿 What do you need help with, and what's your address or cross streets?
> ¿Prefiere español? Con gusto.

### Publicaciones normales
Los textos por semana (EN y ES) ya están en `textos-google-nextdoor.md` → sirven igual para Facebook.

---

## 6. Cómo medimos (cada 2 semanas)

| Métrica | De dónde | Meta |
|---|---|---|
| Costo por conversación | Administrador de anuncios | < $12 |
| Conversaciones | Administrador de anuncios / WhatsApp | 25+ al mes (paquete Crecimiento) |
| Presupuestos dados | Martin / panel de la página | 1 de cada 2 conversaciones |
| Trabajos cerrados y $ | Martin | El anuncio se paga con 2 trabajos al mes |
| "¿Cómo nos conoció?" | Formulario de la página (ya pregunta) | Que "Facebook" aparezca |

Si un anuncio pasa de $20 por conversación después de 10 días, se apaga y se prueba otra imagen.

---

## 7. Reglas

- **Solo fotos reales** de trabajos de BIG'S, con permiso del cliente y sin números de casa ni placas.
- **Nada de "el #1" o "el mejor de Salem"**: Meta y la FTC lo consideran engañoso sin pruebas. Decimos lo que se puede comprobar:
  5.0 en Google, con seguro, el dueño en cada trabajo, presupuesto sin costo.
- **Descuentos o promociones solo con el OK de Martin** (ideas pendientes en `textos-google-nextdoor.md`: referido $20,
  descuento de primavera).
- Contestar todos los comentarios y mensajes, también los negativos, con calma y en menos de 24 h.

---

## 8. Acceso para publicar (sin compartir contraseñas)

1. Martin entra a **business.facebook.com** → Configuración → **Socios** → *Agregar* → pone el ID del portafolio comercial
   de la agencia. Así se da acceso a la **página**, a **Instagram** y a la **cuenta publicitaria** sin pasar la contraseña.
2. La tarjeta de pago se queda a nombre de BIG'S dentro de su cuenta publicitaria.
3. Para que Claude publique: un acceso de socio con permiso de **contenido** en la página (y **anuncios** si va a crear campañas).
   Nunca pegar contraseñas ni tokens en el chat ni en este repositorio.
