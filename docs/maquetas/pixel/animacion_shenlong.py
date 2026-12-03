"""Animación de la invocación de Shenlong (usa los dibujos de dragon.py).
1) las esferas brillan · 2) el cielo se oscurece · 3) sube una serpiente de luz · 4) destello
5) Shenlong ondula, caen rayos y dice su frase.
Genera shenlong-animacion.mp4 (video) y shenlong-animacion.gif."""
import math
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

import dragon as D

AQUI = Path(__file__).parent
W, H = D.W, D.H
Z = 4  # tamaño final: 1536 x 864
BASE = D.ESPINA.copy()
FUENTE = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 34)
FUENTE_N = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 26)


def normales(pts):
    a = np.gradient(pts, axis=0)
    a /= np.linalg.norm(a, axis=1)[:, None] + 1e-9
    return np.stack([-a[:, 1], a[:, 0]], axis=1)


NRM = normales(BASE)


def ondular(fase, amp=3.0):
    """El cuerpo se mueve como una ola; la cola queda fija en las esferas."""
    t = np.linspace(0, 1, len(BASE))
    desplaza = amp * np.sin(fase - t * 9) * np.clip(t * 3, 0, 1)
    return BASE + NRM * desplaza[:, None]


def cielo(oscuridad, puntos_brillo, intensidad):
    ys, xs = np.mgrid[0:H, 0:W]
    umbral = D.BAYER[ys % 4, xs % 4]
    dia_a, dia_b = np.array((70, 150, 235)), np.array((170, 215, 250))
    noche_a, noche_b = np.array((10, 8, 34)), np.array((44, 30, 78))
    a = dia_a + (noche_a - dia_a) * oscuridad
    b = dia_b + (noche_b - dia_b) * oscuridad
    nivel = np.floor(ys / D.SUELO * 5 + umbral) / 5
    img = a + (b - a) * np.clip(nivel, 0, 1)[..., None]
    if len(puntos_brillo):
        d = np.full((H, W), 1e9)
        for x0, y0 in puntos_brillo[::4]:
            d = np.minimum(d, (xs - x0) ** 2 + (ys - y0) ** 2)
        brillo = np.exp(-np.sqrt(d) / 26) * 1.15 * intensidad
        bandas = np.clip(np.floor(brillo * 5 + umbral) / 5, 0, 1)
    else:
        bandas = np.zeros((H, W))
    img = img + (np.array((255, 214, 110)) - img) * (bandas[..., None] * 0.85)
    suelo_a = np.array((70, 150, 60)) + (np.array((26, 52, 34)) - np.array((70, 150, 60))) * oscuridad
    base_suelo = suelo_a + (np.array((96, 120, 60)) - suelo_a) * (bandas[..., None] * 0.7)
    s = ys >= D.SUELO
    img[s] = base_suelo[s]
    img[ys == D.SUELO] = suelo_a * 1.3
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), 'RGB').convert('RGBA')


def luz(d, pts):
    """Serpiente de luz que sube desde las esferas."""
    n = len(pts)
    for capa, color, f in ((0, (255, 190, 80), 1.0), (1, (255, 236, 160), 0.6), (2, (255, 255, 240), 0.25)):
        for i in range(n):
            r = D.radio(i / max(len(BASE) - 1, 1)) * f + (1 if capa == 0 else 0)
            x, y = pts[i]
            d.ellipse([x - r, y - r, x + r, y + r], fill=color)
    x, y = pts[-1]
    d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 255, 255))


def ninos(img, salto=0, asombro=False):
    d = ImageDraw.Draw(img)
    for k, (nombre, x) in enumerate((('bulma', 28), ('krillin', 66), ('goku', 106))):
        dy = salto if (k + salto) % 2 == 0 else 0
        d.ellipse([x + 8, 205, x + 30, 211], fill=(16, 32, 22))
        spr = Image.open(AQUI / f'{nombre}-nino-lado-0.png').convert('RGBA')
        img.alpha_composite(spr, (x, 210 - 42 - dy))
        if asombro:
            d.text((x + 18, 210 - 50 - dy), '!', fill=(255, 230, 60))


def dialogo(img, texto, letras):
    d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = 760, 700, 1500, 840
    d.rounded_rectangle([x0, y0, x1, y1], radius=18, fill=(12, 20, 40, 235), outline=(255, 214, 110), width=5)
    d.text((x0 + 28, y0 + 16), 'SHENLONG', font=FUENTE_N, fill=(120, 230, 130))
    d.text((x0 + 28, y0 + 60), texto[:letras], font=FUENTE, fill=(255, 255, 255))


def cuadro(fase_escena, f):
    """f: número de cuadro dentro de la escena."""
    D.ESPINA = BASE
    if fase_escena == 'esferas':
        img = cielo(0.0, np.array([(270, 196)]), 0.35 + 0.15 * math.sin(f))
        d = ImageDraw.Draw(img, 'RGBA'); D.esferas(img, d); ninos(img)
    elif fase_escena == 'oscurece':
        o = f / 7
        img = cielo(o, np.array([(270, 196)]), 0.5 + 0.3 * o)
        d = ImageDraw.Draw(img, 'RGBA'); D.nubes_y_rayos(d, False) if o > 0.5 else None
        D.esferas(img, d); ninos(img, asombro=o > 0.7)
    elif fase_escena == 'luz':
        m = max(2, int(len(BASE) * (f + 1) / 18))
        pts = BASE[:m]
        img = cielo(1.0, pts, 1.0)
        d = ImageDraw.Draw(img, 'RGBA'); D.nubes_y_rayos(d, f % 5 == 3); D.esferas(img, d)
        luz(d, pts); ninos(img, asombro=True)
    elif fase_escena == 'destello':
        img = cielo(1.0, BASE, 1.3)
        d = ImageDraw.Draw(img, 'RGBA'); luz(d, BASE)
        blanco = Image.new('RGBA', (W, H), (255, 255, 240, 230 if f == 0 else 150))
        img.alpha_composite(blanco)
    else:  # 'dragon'
        D.ESPINA = ondular(f * 0.35, amp=2.5)
        pulso = 1.0 + 0.08 * math.sin(f * 0.6)
        img = cielo(1.0, D.ESPINA, pulso)
        d = ImageDraw.Draw(img, 'RGBA')
        D.nubes_y_rayos(d, f in (3, 4, 17, 18, 30))
        D.esferas(img, d)
        D.dibujar_cuerpo(d, img); D.escamas(img)
        d = ImageDraw.Draw(img, 'RGBA')
        D.brazo(d, 0.55, (-0.2, 1)); D.brazo(d, 0.80, (-0.6, 1))
        D.cabeza(d, brillo_ojo=(f // 3) % 4 != 0)
        ninos(img, salto=2 if f < 6 and f % 2 == 0 else 0)
    img = img.resize((W * Z, H * Z), Image.NEAREST)
    if fase_escena == 'dragon' and f >= 8:
        dialogo(img, '¡Pidan su deseo!', min(len('¡Pidan su deseo!'), (f - 8) * 2))
    return img


GUION = [('esferas', 8), ('oscurece', 8), ('luz', 18), ('destello', 2), ('dragon', 40)]

if __name__ == '__main__':
    cuadros = [cuadro(esc, f) for esc, n in GUION for f in range(n)]
    with tempfile.TemporaryDirectory() as tmp:
        for i, c in enumerate(cuadros):
            c.convert('RGB').save(f'{tmp}/c{i:03d}.png')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', '10', '-i', f'{tmp}/c%03d.png',
                        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-vf', 'scale=1536:864:flags=neighbor',
                        str(AQUI / 'shenlong-animacion.mp4')], check=True)
    chicos = [c.resize((W * 2, H * 2), Image.NEAREST).convert('P', palette=Image.ADAPTIVE) for c in cuadros]
    chicos[0].save(AQUI / 'shenlong-animacion.gif', save_all=True, append_images=chicos[1:], duration=100, loop=0)
    print('listo', len(cuadros), 'cuadros')
