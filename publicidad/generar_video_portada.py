#!/usr/bin/env python3
"""Video de portada BIG'S: 1280x720, 3 columnas (fotos | clips | fotos), sin audio, en bucle."""
import subprocess, sys, os
F = "/home/user/bigs-lawn-/fotos"
OUT = sys.argv[1]  # uso: python3 publicidad/generar_video_portada.py /ruta/trabajo/hero-video.mp4 (luego copiar a fotos/)
TMP = os.path.dirname(OUT)
FPS, XF = 30, 0.5
SIDE, MID, H, GAP = 412, 448, 720, 4  # 412 + 4 + 448 + 4 + 412 = 1280
LOOK = "eq=saturation=1.15:contrast=1.04"

# (archivo, desde, hasta, recorte del contenido sin bandas: w:h:x:y)
CLIPS = [
    ("video-shrub-trimming.mp4", 1.5, 6.0, "720:956:0:160"),
    ("video-mulch-after-walkthrough.mp4", 1.8, 6.3, None),
    ("video-front-bed-bark-dust.mp4", 5.0, 8.6, "352:472:0:76"),
    ("video-walkway-bark-dust.mp4", 0.0, 2.6, "352:472:0:76"),
]
IZQ = ["hedge-line.jpg", "job5-circle-bed.jpg", "job4-driveway-wall.jpg", "job3-window-bed.jpg", "job6-front-curve.jpg"]
DER = ["shrubs-and-lawn.jpg", "job4-deck-after-2.jpg", "shrub-shaped.jpg", "mulch2-front-beds.jpg", "job5-roses.jpg"]

def run(args):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", *args])
    if r.returncode: sys.exit(r.returncode)

def chain(parts, w, out):
    """Une segmentos (todos w x H, FPS) con fundido cruzado."""
    durs = [float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p])) for p in parts]
    inputs, fl, prev, off = [], [], "[0:v]", 0.0
    for p in parts: inputs += ["-i", p]
    for k in range(1, len(parts)):
        off += durs[k - 1] - XF
        lab = f"[x{k}]"
        fl.append(f"{prev}[{k}:v]xfade=transition=fade:duration={XF}:offset={off:.3f}{lab}")
        prev = lab
    run([*inputs, "-filter_complex", ";".join(fl), "-map", prev, "-an", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", out])
    return sum(durs) - XF * (len(parts) - 1)

# columna central: clips
seg = []
for k, (f, a, b, crop) in enumerate(CLIPS):
    o = f"{TMP}/c{k}.mp4"
    vf = (f"crop={crop}," if crop else "") + f"fps={FPS},scale={MID}:{H}:force_original_aspect_ratio=increase,crop={MID}:{H},setsar=1,{LOOK}"
    run(["-ss", str(a), "-to", str(b), "-i", f"{F}/{f}", "-vf", vf, "-an", "-c:v", "libx264", "-crf", "16", o])
    seg.append(o)
T = chain(seg, MID, f"{TMP}/mid.mp4")
print("duración", round(T, 2))

# columnas de fotos con zoom lento, misma duración total
D = (T + XF * (len(IZQ) - 1)) / len(IZQ)
def fotos(lista, nombre, entra):
    seg = []
    for k, f in enumerate(lista):
        o = f"{TMP}/{nombre}{k}.mp4"
        n = int(round(D * FPS)) + 1
        zin = (k + entra) % 2 == 0  # alterna acercar / alejar
        z = f"1+0.07*on/{n}" if zin else f"1.07-0.07*on/{n}"
        vf = (f"scale={SIDE*3}:{H*3}:force_original_aspect_ratio=increase,crop={SIDE*3}:{H*3},"
              f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={SIDE}x{H}:fps={FPS},setsar=1,{LOOK}")
        run(["-loop", "1", "-i", f"{F}/{f}", "-vf", vf, "-frames:v", str(n), "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", o])
        seg.append(o)
    return chain(seg, SIDE, f"{TMP}/{nombre}.mp4")
fotos(IZQ, "izq", 0)
fotos(DER, "der", 1)

# armar 1280x720 con separadores verde oscuro
run(["-i", f"{TMP}/izq.mp4", "-i", f"{TMP}/mid.mp4", "-i", f"{TMP}/der.mp4", "-filter_complex",
     f"[1:v]pad={MID+2*GAP}:{H}:{GAP}:0:color=0x0b2716[m];[0:v][m][2:v]hstack=3,trim=duration={T:.3f},format=yuv420p[v]",
     "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "27", "-profile:v", "high", "-level", "4.0",
     "-movflags", "+faststart", OUT])
