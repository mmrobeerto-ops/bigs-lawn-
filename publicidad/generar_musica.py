#!/usr/bin/env python3
"""Música original para el video de portada (sintetizada aquí mismo: sin samples ni derechos de terceros).

Hace dos pistas que duran exactamente lo mismo que el video (13.7 s) y empatan en bucle sin corte:
  hiphop — beat urbano instrumental, 70 BPM, piano eléctrico, bajo 808, batería boom-bap y vinilo
  indie  — indie pop / rock alternativo, 140 BPM, guitarras arpegiadas, bajo de púa y batería con empuje
y las pega al video.

uso: python3 publicidad/generar_musica.py /ruta/trabajo
  → /ruta/trabajo/musica-hiphop.wav, musica-indie.wav, hero-video-hiphop.mp4, hero-video-indie.mp4
"""
import os, subprocess, sys
import numpy as np

SR = 44100
T = 13.7                        # duración del video de portada
N = int(round(T * SR))
VIDEO = "/home/user/bigs-lawn-/fotos/hero-video.mp4"
rng = np.random.default_rng(7)

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)

def env(n, a=0.005, d=0.3, s=0.0, r=0.05, hold=None):
    """ADSR simple en muestras."""
    t = np.arange(n) / SR
    hold = hold if hold is not None else n / SR
    e = np.where(t < a, t / a, s + (1 - s) * np.exp(-(t - a) / max(d, 1e-4)))
    rel = np.clip(1 - (t - hold) / r, 0, 1)
    return e * np.where(t > hold, rel, 1)

class Pista:
    """Buffer circular: lo que se pasa del final vuelve al inicio, así el bucle no tiene corte."""
    def __init__(self): self.b = np.zeros((N, 2))
    def add(self, t0, x, gain=1.0, pan=0.0):
        i = int(round(t0 * SR)) % N
        idx = (i + np.arange(len(x))) % N
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        np.add.at(self.b[:, 0], idx, x * gain * l * 1.41)
        np.add.at(self.b[:, 1], idx, x * gain * r * 1.41)

def onepole_lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); z = 0.0
    for k, v in enumerate(x): z = (1 - a) * v + a * z; y[k] = z
    return y

def hp(x, fc): return x - onepole_lp(x, fc)

def reverb(st, mix=0.18, size=1.0):
    """Reverb de peines circular (no corta el bucle)."""
    out = np.zeros_like(st)
    for ch in range(2):
        x = st[:, ch]; wet = np.zeros(N)
        for dms, g in [(29.7, .80), (37.1, .79), (41.1, .78), (43.7, .77)]:
            d = int(dms * size * SR / 1000) + ch * 23
            y = x.copy()
            for _ in range(14):            # aproximación del peine con realimentación
                y = x + g * np.roll(y, d)
            wet += y
        wet = onepole_lp(wet, 5000) / 4
        out[:, ch] = x * (1 - mix) + hp(wet, 200) * mix
    return out

# ---------- instrumentos ----------
def kick(boom=False):
    n = int((0.7 if boom else 0.35) * SR); t = np.arange(n) / SR
    f = (45 if boom else 50) + (110 if boom else 120) * np.exp(-t * (28 if boom else 40))
    ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t * (4.5 if boom else 9))
    x += 0.4 * rng.standard_normal(n) * np.exp(-t * 300)     # click
    return np.tanh(1.8 * x)

def snare(dur=0.25, tono=185, ruido=0.8):
    n = int(dur * SR); t = np.arange(n) / SR
    body = np.sin(2 * np.pi * tono * t) * np.exp(-t * 25)
    nz = hp(rng.standard_normal(n), 1500) * np.exp(-t * 18)
    return 0.6 * body + ruido * nz

def clap():
    n = int(0.3 * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for k, o in enumerate([0, .010, .021, .033]):
        i = int(o * SR); m = n - i
        x[i:] += hp(rng.standard_normal(m), 1000) * np.exp(-np.arange(m) / SR * (60 if k < 3 else 14))
    return x * 0.6

def hat(abierto=False):
    n = int((0.35 if abierto else 0.06) * SR); t = np.arange(n) / SR
    x = hp(hp(rng.standard_normal(n), 7000), 7000)
    return x * np.exp(-t * (9 if abierto else 70))

def sub808(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    f = hz(m) * (1 + 0.5 * np.exp(-t * 30))
    x = np.sin(2 * np.pi * np.cumsum(f) / SR)
    return np.tanh(1.5 * x) * env(n, 0.004, 0.9, 0.55, 0.06, dur - 0.06)

def epiano(m, dur):
    """Piano eléctrico tipo Rhodes (FM) con trémolo."""
    n = int((dur + 0.6) * SR); t = np.arange(n) / SR; f = hz(m)
    idx = 1.8 * np.exp(-t * 6) + 0.3
    x = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * t))
    x += 0.25 * np.sin(2 * np.pi * 2 * f * t) * np.exp(-t * 8)
    x *= env(n, 0.003, 1.2, 0.35, 0.5, dur) * (1 + 0.18 * np.sin(2 * np.pi * 4.8 * t))
    return x

def pluck(m, dur, brillo=0.5):
    """Cuerda punteada (Karplus-Strong): guitarra limpia."""
    f = hz(m); p = int(SR / f); n = int((dur + 0.4) * SR)
    buf = rng.uniform(-1, 1, p); buf = onepole_lp(buf, 2000 + 6000 * brillo)
    y = np.empty(n)
    for k in range(n):
        v = buf[k % p]; y[k] = v
        buf[k % p] = 0.4985 * (v + buf[(k + 1) % p])
    return y * env(n, 0.001, 9, 1, 0.08, dur)

def bajo_pua(m, dur):
    n = int(dur * SR); t = np.arange(n) / SR; f = hz(m)
    saw = 2 * ((f * t) % 1) - 1
    x = onepole_lp(saw, 900) + 0.4 * np.sin(2 * np.pi * f * t)
    return np.tanh(2 * x) * env(n, 0.002, 0.25, 0.5, 0.03, dur - 0.03)

def pad(notas, dur):
    n = int((dur + 0.5) * SR); t = np.arange(n) / SR; x = np.zeros(n)
    for m in notas:
        for det in (-0.08, 0.08):
            f = hz(m) * 2 ** (det / 12)
            x += 2 * ((f * t + rng.random()) % 1) - 1
    x = onepole_lp(x, 1800) / (2 * len(notas))
    return x * env(n, 0.35, 2, 0.8, 0.5, dur)

def vinilo():
    x = 0.004 * onepole_lp(rng.standard_normal(N), 3000)
    clicks = rng.random(N) < 0.00025
    x[clicks] += rng.uniform(-0.15, 0.15, clicks.sum())
    return hp(x, 300)

def master(st, nombre, carpeta):
    st = st - st.mean(axis=0)
    st = np.tanh(1.2 * st / (np.abs(st).max() + 1e-9)) * 0.89
    raw = os.path.join(carpeta, f"_{nombre}.raw.wav")
    out = os.path.join(carpeta, f"musica-{nombre}.wav")
    import wave
    with wave.open(raw, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                    "loudnorm=I=-16:TP=-1.5:LRA=9", "-ar", str(SR), out], check=True)
    os.remove(raw)
    return out

# ---------- 1) Hip-Hop / beat urbano: 4 compases a 70.07 BPM = 13.7 s ----------
def hiphop():
    bar = T / 4; s16 = bar / 16; swing = s16 * 0.18
    dr, bs, ky = Pista(), Pista(), Pista()
    # Am9 – Fmaj7 – Dm9 – E7(#9): melancólico, de calle
    acordes = [(57, [60, 64, 67, 71]), (53, [57, 60, 64, 67]), (50, [57, 60, 65, 69]), (52, [56, 59, 62, 67])]
    for b in range(4):
        t0 = b * bar
        for st in [0, 7, 10] + ([14] if b % 2 else []):
            dr.add(t0 + st * s16 + (swing if st % 2 else 0), kick(boom=True), 0.95)
        for st in (4, 12):
            dr.add(t0 + st * s16, snare(0.3, 190, 0.9), 0.55); dr.add(t0 + st * s16, clap(), 0.35)
        for st in range(0, 16, 2):
            dr.add(t0 + st * s16, hat(), 0.18 + 0.08 * (st % 4 == 0), pan=0.25)
        for st in (3, 11, 15):
            dr.add(t0 + st * s16 + swing, hat(), 0.11, pan=0.25)
        if b == 3:
            for st in (13, 14, 15):
                dr.add(t0 + st * s16 + swing * (st % 2), hat(), 0.14, pan=0.25)
        raiz, notas = acordes[b]
        bs.add(t0, sub808(raiz - 24, bar * 0.45), 0.75)
        bs.add(t0 + 10 * s16 + swing, sub808(raiz - 24 + (7 if b != 3 else 0), bar * 0.3), 0.6)
        for k, m in enumerate(notas):                       # acorde rasgado suave
            ky.add(t0 + k * 0.012, epiano(m, bar * 0.55), 0.32, pan=-0.3 + 0.2 * k)
        for k, m in enumerate(notas[1:] + [notas[0] + 12]):  # respuesta en contratiempo
            ky.add(t0 + 11 * s16 + swing + k * 0.01, epiano(m, bar * 0.2), 0.2, pan=0.3)
    mel = [(0, 76), (6, 74), (10, 72), (16 + 0, 72), (16 + 6, 69), (32, 74), (32 + 6, 72), (32 + 10, 69), (48, 71), (48 + 8, 68)]
    for st, m in mel:
        ky.add(st * s16 + (swing if st % 2 else 0), epiano(m, s16 * 3), 0.3, pan=0.15)
    keys = reverb(ky.b, 0.3, 1.2)
    keys = np.stack([onepole_lp(keys[:, 0], 3500), onepole_lp(keys[:, 1], 3500)], 1)  # tono lo-fi
    mix = dr.b + bs.b + keys
    mix += vinilo()[:, None]
    return reverb(mix, 0.08)

# ---------- 2) Indie pop / rock alternativo: 8 compases a 140.15 BPM = 13.7 s ----------
def indie():
    bar = T / 8; s8 = bar / 8
    dr, bs, gt, pd = Pista(), Pista(), Pista(), Pista()
    # G – D – Em – C (dos vueltas): luminoso, con empuje
    acordes = [(55, [67, 71, 74, 79]), (50, [66, 69, 74, 78]), (52, [67, 71, 76, 79]), (48, [64, 67, 72, 76])] * 2
    for b in range(8):
        t0 = b * bar
        for st in (0, 3, 4) if b % 2 == 0 else (0, 4, 5):
            dr.add(t0 + st * s8, kick(), 0.85)
        for st in (2, 6):
            dr.add(t0 + st * s8, snare(0.22, 210, 0.7), 0.5)
        for st in range(8):
            dr.add(t0 + st * s8, hat(abierto=(st % 2 == 1)), 0.06 if st % 2 else 0.09, pan=0.3)
        if b in (3, 7):                                   # redoble para entrar a la vuelta
            for st in (6.5, 7, 7.5):
                dr.add(t0 + st * s8, snare(0.15, 230, 0.8), 0.35 + 0.08 * (st - 6.5) * 2, pan=-0.2)
        raiz, notas = acordes[b]
        for st in range(8):                               # bajo de púa en corcheas
            m = raiz - 12 + (12 if st == 6 else 0)
            bs.add(t0 + st * s8, bajo_pua(m, s8 * 0.9), 0.45)
        patron = [0, 2, 1, 3, 2, 1, 3, 2]                   # guitarra arpegiada (jangle)
        for st, k in enumerate(patron):
            gt.add(t0 + st * s8, pluck(notas[k], s8 * 1.6, 0.7), 0.42, pan=-0.45)
        for st in (0, 3, 6):                              # guitarra rítmica rasgada al otro lado
            for k, m in enumerate(notas):
                gt.add(t0 + st * s8 + k * 0.008, pluck(m - 12, s8 * 1.2, 0.4), 0.12, pan=0.5)
        pd.add(t0, pad([n - 12 for n in notas[:3]], bar), 0.16)
    gancho = [(0, 83), (2, 81), (3, 79), (4, 81), (8, 78), (10, 79), (11, 81), (16, 83), (18, 86), (20, 83),
              (24, 81), (26, 79), (28, 76)]
    for st, m in gancho:                                  # gancho de guitarra en la 2a vuelta
        gt.add(4 * bar + st * s8, pluck(m, s8 * 2, 0.9), 0.22, pan=0.1)
    mix = dr.b + bs.b + reverb(gt.b, 0.25) + reverb(pd.b, 0.4, 1.4)
    return reverb(mix, 0.07)

if __name__ == "__main__":
    carpeta = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(carpeta, exist_ok=True)
    for nombre, fn in (("hiphop", hiphop), ("indie", indie)):
        wav = master(fn(), nombre, carpeta)
        mp4 = os.path.join(carpeta, f"hero-video-{nombre}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", VIDEO, "-i", wav, "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", mp4], check=True)
        print("listo", mp4)
