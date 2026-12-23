"""Paquete de Facebook de BIG'S: foto de perfil, portada, publicaciones y anuncios (HTML -> JPG con Playwright).

    python3 publicidad/generar_facebook.py /tmp/fb      # escribe los .html
    node publicidad/render_html.js /tmp/fb publicidad/facebook   # los convierte en JPG

Solo usa fotos reales de trabajos de BIG'S y reseñas reales de Google. Nada de "el #1".
"""
import base64
import pathlib
import sys

F = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)


def b64(p, mime="image/jpeg"):
    return f"data:{mime};base64," + base64.b64encode(pathlib.Path(p).read_bytes()).decode()


PH = lambda n: b64(F / "fotos" / n)
LOGO = b64(F / "logo.png", "image/png")            # verde, para fondo claro
LOGO_L = b64(F / "logo-claro.png", "image/png")    # crema, para fondo oscuro
PHONE = "(971) 388-0768"
G, G2, SUN = "#123d24", "#0b2615", "#f4c430"

CSS = """
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800;900&family=Inter:wght@500;600;700;800&display=swap" rel="stylesheet">
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Inter,sans-serif;background:#0b2615}
.c{position:relative;overflow:hidden;background:#123d24;color:#fff}
.bc{font-family:"Barlow Condensed",sans-serif;text-transform:uppercase;line-height:.9;font-weight:900;letter-spacing:.005em}
.y{color:#f4c430}
.ov{position:absolute;inset:0;background-size:cover;background-position:center}
.ph{position:relative;background-size:cover;background-position:center}
.tag{position:absolute;top:24px;left:24px;font:800 28px Inter;letter-spacing:.08em;padding:9px 22px;border-radius:99px}
.tb{background:rgba(10,16,12,.85);color:#fff}.ta{background:#f4c430;color:#2a2200}
.ck{display:flex;gap:14px;align-items:flex-start}.ck::before{content:"✓";color:#f4c430;font-weight:900}
.chip{display:inline-flex;align-items:center;gap:10px;background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.28);border-radius:99px;padding:10px 22px;font:700 26px Inter}
.cta{display:inline-flex;align-items:center;gap:14px;background:#f4c430;color:#1d1700;border-radius:18px;padding:20px 34px;font:800 34px Inter;box-shadow:0 6px 0 #b88f10}
.bar{position:absolute;left:0;right:0;bottom:0;background:#f4c430;color:#1a1600;display:flex;align-items:center;justify-content:space-between;padding:0 56px}
.leaf{position:absolute;inset:0;opacity:.07;background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cpath d='M40 120c20-50 70-70 110-60-10 45-55 80-110 60zM40 120l70-40' fill='none' stroke='%23fff' stroke-width='3'/%3E%3C/svg%3E")}
.glow{position:absolute;border-radius:50%;filter:blur(10px)}
.stars{color:#f4c430;letter-spacing:6px}
</style>"""


def page(w, h, body):
    return f"<!doctype html><html><head><meta charset=utf-8>{CSS}</head><body><div class=c style='width:{w}px;height:{h}px'>{body}</div></body></html>"


def bar(h=120, size=64, right="bigslawn.com"):
    return f"""<div class=bar style="height:{h}px"><div class=bc style="font-size:{size}px">📞 {PHONE}</div>
  <div style="font:800 32px Inter;text-align:right">{right}</div></div>"""


pieces = {}

# ------------------------------------------------------------------ PERFIL (se ve en círculo)
pieces["01-perfil"] = (1080, 1080, f"""
<div class=ov style="background:radial-gradient(circle at 50% 42%,#1f5a35 0%,#123d24 45%,#0b2615 100%)"></div><div class=leaf></div>
<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">
  <img src="{LOGO_L}" style="width:760px;display:block;filter:drop-shadow(0 18px 40px rgba(0,0,0,.45))"></div>""")

# ------------------------------------------------------------------ PORTADA 1640x624
# En celular Facebook corta los lados: todo lo importante va en el centro (~1100 px). En computadora la foto de
# perfil tapa la esquina de abajo a la izquierda: ahí no va nada.
pieces["02-portada"] = (1640, 624, f"""
<div class=ov style="background-image:url('{PH('hero.jpg')}');background-position:center 62%"></div>
<div class=ov style="background:radial-gradient(ellipse 62% 90% at 50% 50%,rgba(9,32,18,.9) 0%,rgba(9,32,18,.78) 55%,rgba(9,32,18,.35) 100%)"></div>
<div style="position:absolute;left:300px;right:300px;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
  <div style="font:800 24px Inter;letter-spacing:.2em;color:{SUN}">SALEM · KEIZER · WILLAMETTE VALLEY</div>
  <div class=bc style="font-size:96px;margin-top:14px;white-space:nowrap">Lawn &amp; yard care <span class=y>done right</span></div>
  <div style="display:flex;gap:14px;margin-top:26px;flex-wrap:wrap;justify-content:center">
    <span class=chip><span class=stars style="letter-spacing:2px">★★★★★</span> 5.0 on Google</span>
    <span class=chip>Free estimates</span><span class=chip>Fully insured</span><span class=chip>Se habla español</span></div>
  <div class=bc style="font-size:54px;margin-top:24px;color:{SUN}">{PHONE} · bigslawn.com</div></div>""")

# ------------------------------------------------------------------ PUBLICACIONES 1080x1350 (4:5)
def antes_despues(name, before, after, eyebrow, title, sub, pos="center"):
    pieces[name] = (1080, 1350, f"""
<div style="height:190px;display:flex;align-items:center;justify-content:space-between;padding:0 56px">
  <img src="{LOGO_L}" style="height:118px">
  <div style="text-align:right"><div style="font:800 24px Inter;letter-spacing:.16em;color:{SUN}">{eyebrow}</div>
  <div class=bc style="font-size:72px;margin-top:6px">Before <span class=y>&amp;</span> after</div></div></div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;height:760px;background:#0b2615">
  <div class=ph style="background-image:url('{PH(before)}');background-position:{pos}"><span class="tag tb">BEFORE</span></div>
  <div class=ph style="background-image:url('{PH(after)}');background-position:{pos}"><span class="tag ta">AFTER</span></div></div>
<div style="padding:34px 56px 0"><div class=bc style="font-size:76px">{title}</div>
  <div style="font:600 29px/1.35 Inter;opacity:.92;margin-top:12px">{sub}</div></div>
{bar()}""")


antes_despues("03-post-antes-despues-hojas", "job3-fence-leaves-before.jpg", "job3-fence-leaves-after.jpg", "WINTER CLEANUP · SALEM",
              "Leaves gone. <span class=y>Beds sharp.</span>", "Wet leaves cleared, beds refreshed and everything hauled away.")
antes_despues("04-post-antes-despues-bark", "mulch2-front-before.jpg", "mulch2-front-after.jpg", "BARK DUST · KEIZER",
              "Fresh bark, <span class=y>clean edges.</span>", "Weeds out, fresh bark dust in. Curb appeal in one visit.")

# reseña real (Google)
pieces["05-post-resena"] = (1080, 1350, f"""
<div class=ov style="background-image:url('{PH('shrubs-and-lawn.jpg')}');background-position:center 70%"></div>
<div class=ov style="background:linear-gradient(180deg,rgba(9,32,18,.93) 0%,rgba(9,32,18,.86) 55%,rgba(9,32,18,.35) 100%)"></div>
<div style="position:absolute;top:90px;left:80px;right:80px">
  <div class=stars style="font-size:76px">★★★★★</div>
  <div style="font:700 54px/1.3 Inter;margin-top:36px">“Martin did a wonderful job cleaning my front yard. Professional, thorough, and he <span class=y>even follows up afterward</span> to make sure everything looks good.”</div>
  <div style="font:700 32px Inter;margin-top:34px;color:{SUN}">— Roth P. · Google review</div></div>
<img src="{LOGO_L}" style="position:absolute;left:80px;bottom:160px;height:120px">
{bar(right="5.0 ★ on Google")}""")

# consejo local (educativo: genera confianza y se comparte)
pieces["06-post-consejo-hojas"] = (1080, 1350, f"""
<div class=ov style="background:linear-gradient(160deg,#16482a,#0b2615)"></div><div class=leaf></div>
<div style="position:absolute;top:80px;left:80px;right:80px">
  <div style="font:800 26px Inter;letter-spacing:.18em;color:{SUN}">SALEM YARD TIP</div>
  <div class=bc style="font-size:116px;margin-top:16px">Wet leaves <span class=y>+ rain</span> = moss</div>
  <div style="font:600 34px/1.4 Inter;margin-top:30px;opacity:.95">Leaves left on the lawn through our wet winters block light and hold moisture. By spring you get bare patches and moss.</div>
  <div style="display:grid;gap:22px;font:700 34px/1.3 Inter;margin-top:40px">
    <div class=ck>Rake or blow leaves every 2–3 weeks</div><div class=ck>Clear beds and gutters before heavy rain</div><div class=ck>Don't wait until spring</div></div></div>
<div style="position:absolute;left:80px;right:80px;bottom:150px;display:flex;align-items:center;justify-content:space-between">
  <div style="font:700 30px/1.3 Inter">No time? We'll do it <span class=y>and haul it all away.</span></div>
  <img src="{LOGO_L}" style="height:110px"></div>
{bar()}""")

# el dueño / equipo trabajando
pieces["07-post-dueno"] = (1080, 1350, f"""
<div class=ov style="background-image:url('{PH('lawn-blowing.jpg')}');background-position:center 40%"></div>
<div class=ov style="background:linear-gradient(180deg,rgba(9,32,18,.0) 30%,rgba(9,32,18,.85) 62%,rgba(9,32,18,.97) 100%)"></div>
<img src="{LOGO_L}" style="position:absolute;top:56px;left:56px;height:118px;filter:drop-shadow(0 6px 18px rgba(0,0,0,.6))">
<div style="position:absolute;left:70px;right:70px;bottom:170px">
  <div style="font:800 26px Inter;letter-spacing:.18em;color:{SUN}">LOCAL &amp; OWNER-OPERATED</div>
  <div class=bc style="font-size:104px;margin-top:12px">The owner is <span class=y>on every job</span></div>
  <div style="font:600 32px/1.4 Inter;margin-top:20px;opacity:.95">Martin shows up on time, does the work right and follows up after. That's why every Google review is 5 stars.</div></div>
{bar()}""")

# en español
pieces["08-post-espanol"] = (1080, 1350, f"""
<div class=ov style="background-image:url('{PH('mulch2-house.jpg')}');background-position:center 60%"></div>
<div class=ov style="background:linear-gradient(180deg,rgba(9,32,18,.92) 0%,rgba(9,32,18,.7) 45%,rgba(9,32,18,.2) 70%,rgba(9,32,18,.0) 100%)"></div>
<div style="position:absolute;top:70px;left:70px;right:70px">
  <img src="{LOGO_L}" style="height:110px">
  <div class=bc style="font-size:112px;margin-top:30px">Su jardín, <span class=y>bien hecho</span></div>
  <div style="font:600 34px/1.4 Inter;margin-top:18px">Limpiezas, poda, bark dust y mantenimiento en Salem y Keizer. <b>Hablamos español.</b></div>
  <div style="display:flex;gap:14px;margin-top:26px;flex-wrap:wrap"><span class=chip>Presupuesto sin costo</span><span class=chip>Con seguro</span><span class=chip>★ 5.0 en Google</span></div></div>
{bar(right="Llame o escriba")}""")

# ------------------------------------------------------------------ ANUNCIOS
# A1 · limpieza de invierno 1080x1080 (feed)
pieces["09-ad-limpieza-invierno"] = (1080, 1080, f"""
<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;height:600px;background:#0b2615">
  <div class=ph style="background-image:url('{PH('job3-fence-leaves-before.jpg')}')"><span class="tag tb">BEFORE</span></div>
  <div class=ph style="background-image:url('{PH('job3-fence-leaves-after.jpg')}')"><span class="tag ta">AFTER</span></div></div>
<img src="{LOGO_L}" style="position:absolute;top:640px;right:50px;height:112px">
<div style="padding:34px 56px 0"><div class=bc style="font-size:88px;max-width:700px">Winter cleanups <span class=y>now booking</span></div>
  <div style="display:flex;gap:30px;font:700 30px Inter;margin-top:20px"><div class=ck>Leaves &amp; beds</div><div class=ck>Gutters</div><div class=ck>All hauled away</div></div></div>
{bar(right="Free estimate")}""")

# A2 · historia / reel 1080x1920
pieces["10-ad-historia"] = (1080, 1920, f"""
<div class=ov style="background-image:url('{PH('job5-front-after-2.jpg')}');background-position:center"></div>
<div class=ov style="background:linear-gradient(180deg,rgba(9,32,18,.75) 0%,rgba(9,32,18,.1) 30%,rgba(9,32,18,.15) 45%,rgba(9,32,18,.92) 66%,rgba(9,32,18,.98) 100%)"></div>
<div style="position:absolute;top:150px;left:0;right:0;text-align:center"><img src="{LOGO_L}" style="height:180px;filter:drop-shadow(0 8px 20px rgba(0,0,0,.6))"></div>
<div style="position:absolute;left:80px;right:80px;bottom:300px">
  <div style="font:800 30px Inter;letter-spacing:.18em;color:{SUN}">SALEM &amp; KEIZER</div>
  <div class=bc style="font-size:150px;margin-top:14px">Yard looking <span class=y>tired?</span></div>
  <div style="display:grid;gap:18px;font:700 40px Inter;margin-top:34px"><div class=ck>Cleanups &amp; pruning</div><div class=ck>Fresh bark dust</div><div class=ck>Everything hauled away</div></div>
  <div style="margin-top:46px;display:flex;align-items:center;gap:22px"><span class=cta>Get a free estimate</span>
    <span style="font:700 30px Inter"><span class=stars style="letter-spacing:2px">★★★★★</span> 5.0 Google</span></div></div>
<div style="position:absolute;left:0;right:0;bottom:120px;text-align:center" class=bc><span style="font-size:76px">{PHONE}</span></div>""")

# A3 · bark dust de primavera 1080x1350
pieces["11-ad-bark-dust"] = (1080, 1350, f"""
<div class=ov style="background-image:url('{PH('job5-front-after.jpg')}');background-position:center 70%"></div>
<div class=ov style="background:linear-gradient(180deg,rgba(9,32,18,.95) 0%,rgba(9,32,18,.75) 38%,rgba(9,32,18,.05) 62%)"></div>
<div style="position:absolute;top:70px;left:70px;right:70px">
  <div style="display:flex;justify-content:space-between;align-items:center"><div style="font:800 26px Inter;letter-spacing:.18em;color:{SUN}">SPRING IS COMING</div><img src="{LOGO_L}" style="height:100px"></div>
  <div class=bc style="font-size:128px;margin-top:20px">Fresh bark dust, <span class=y>clean beds</span></div>
  <div style="font:600 34px/1.4 Inter;margin-top:18px">Weeds pulled, edges cut, fresh bark delivered and spread. Book early — spring fills fast.</div></div>
{bar(right="Free estimate")}""")

# A4 · anuncio en español 1080x1080
pieces["12-ad-espanol"] = (1080, 1080, f"""
<div class=ov style="background:linear-gradient(150deg,#16482a,#0b2615)"></div><div class=leaf></div>
<div class=ph style="position:absolute;right:0;top:0;bottom:120px;width:470px;background-image:url('{PH('job3-deck-bed-after.jpg')}')"></div>
<div class=ov style="right:0;left:auto;width:470px;bottom:120px;background:linear-gradient(90deg,#123d24 0%,rgba(18,61,36,0) 30%)"></div>
<div style="position:absolute;top:64px;left:64px;width:560px">
  <img src="{LOGO_L}" style="height:110px">
  <div class=bc style="font-size:104px;margin-top:34px">Jardinería <span class=y>en español</span></div>
  <div style="font:600 32px/1.4 Inter;margin-top:20px">Limpiezas, poda, bark dust y mantenimiento en Salem y Keizer.</div>
  <div style="display:grid;gap:14px;font:700 30px Inter;margin-top:26px"><div class=ck>Presupuesto sin costo</div><div class=ck>Precio claro antes de empezar</div><div class=ck>Nos llevamos toda la basura</div></div></div>
{bar(right="Llame · Texto · WhatsApp")}""")

for name, (w, h, body) in pieces.items():
    (OUT / f"{name}.html").write_text(page(w, h, body), encoding="utf-8")
print("\n".join(pieces))
