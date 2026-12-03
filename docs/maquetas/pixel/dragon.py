"""Shenlong, el dragón de las esferas, en pixel art (escena 384x216, se muestra 5 veces más grande).
El cuerpo sigue una curva (como una serpiente) con grosor variable, sombras, vientre con escamas, púas en el lomo,
garras, cabeza con cuernos, bigotes, colmillos y ojos rojos. Alrededor: cielo oscuro, rayos, brillo dorado,
las 7 esferas en el suelo y Goku, Krillin y Bulma mirando (para comparar el tamaño).
Genera shenlong-escena.png y shenlong-escena.gif (brillo que late y rayos)."""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

AQUI = Path(__file__).parent
W, H = 384, 216
SUELO = 176
K = (14, 22, 18)
VERDE = (58, 156, 76)
VERDE_S = (34, 104, 52)
VERDE_SS = (22, 70, 38)
VERDE_B = (120, 210, 120)
VIENTRE = (236, 222, 150)
VIENTRE_S = (196, 170, 96)
PUA = (34, 96, 70)
CUERNO = (222, 196, 140)
CUERNO_S = (170, 140, 90)
BIGOTE = (246, 236, 190)
OJO = (236, 30, 40)
BOCA = (110, 18, 30)
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16.0


def catmull(puntos, pasos=60):
    pts = [puntos[0]] + puntos + [puntos[-1]]
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = (np.array(p, float) for p in pts[i - 1:i + 3])
        for s in range(pasos):
            t = s / pasos
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(np.array(puntos[-1], float))
    # re-muestrear a ~1 píxel de distancia
    res = [out[0]]
    for p in out[1:]:
        if np.linalg.norm(p - res[-1]) >= 1.0:
            res.append(p)
    return np.array(res)


ESPINA = catmull([(270, 194), (272, 170), (295, 148), (335, 132), (356, 104), (342, 74), (302, 60), (262, 74),
                  (240, 100), (212, 120), (178, 118), (158, 98), (162, 72), (150, 56)])


def suave(a, b, x):
    t = min(max((x - a) / (b - a), 0), 1)
    return t * t * (3 - 2 * t)


def radio(t):
    return (2 + 9 * suave(0.0, 0.35, t)) * (1 - 0.2 * suave(0.88, 1.0, t))


def mezclar(c1, c2, f):
    return tuple(int(a + (b - a) * f) for a, b in zip(c1, c2))


def fondo(pulso=1.0):
    """Cielo oscuro con degradé tramado, brillo dorado alrededor del dragón y suelo."""
    ys, xs = np.mgrid[0:H, 0:W]
    umbral = BAYER[ys % 4, xs % 4]
    cielo_a, cielo_b = np.array((10, 8, 34)), np.array((44, 30, 78))
    f = ys / SUELO
    nivel = np.floor(f * 5 + umbral) / 5
    img = cielo_a + (cielo_b - cielo_a) * np.clip(nivel, 0, 1)[..., None]
    # distancia al cuerpo (para el brillo)
    sub = ESPINA[::4]
    d = np.full((H, W), 1e9)
    for x0, y0 in sub:
        d = np.minimum(d, (xs - x0) ** 2 + (ys - y0) ** 2)
    d = np.sqrt(d)
    brillo = np.exp(-d / (26 * pulso)) * 1.15 * pulso
    bandas = np.clip(np.floor(brillo * 5 + umbral) / 5, 0, 1)
    oro = np.array((255, 214, 110))
    img = img + (oro - img) * (bandas[..., None] * 0.85)
    # suelo oscuro con un poco de luz
    suelo = ys >= SUELO
    base_suelo = np.array((26, 52, 34)) + (np.array((96, 120, 60)) - np.array((26, 52, 34))) * (bandas[..., None] * 0.7)
    img[suelo] = base_suelo[suelo]
    img[(ys == SUELO)] = (60, 96, 58)
    return Image.fromarray(img.astype(np.uint8), 'RGB').convert('RGBA')


def nubes_y_rayos(d, rayo):
    for cx, cy, rx, ry in ((40, 18, 60, 12), (130, 8, 70, 10), (230, 14, 60, 11), (340, 10, 70, 12), (70, 40, 40, 7), (300, 34, 40, 6)):
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(24, 20, 50))
        d.ellipse([cx - rx + 10, cy - ry + 3, cx + rx - 10, cy + ry - 4], fill=(32, 26, 64))
    if rayo:
        for pts in ([(40, 0), (34, 18), (44, 22), (30, 46), (40, 50), (28, 76)], [(368, 0), (360, 20), (372, 26), (356, 52)]):
            d.line(pts, fill=(120, 140, 255), width=3)
            d.line(pts, fill=(250, 250, 255), width=1)


def esferas(img, d):
    cx, cy = 270, 198
    posiciones = [(0, 0)] + [(int(10 * math.cos(a)), int(5 * math.sin(a))) for a in np.linspace(0, 2 * math.pi, 7)[:-1]]
    for n, (dx, dy) in enumerate(sorted(posiciones, key=lambda p: p[1])):
        x, y = cx + dx, cy + dy
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(255, 200, 80))         # halo
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 140, 20), outline=(150, 60, 0))
        d.point([(x - 2, y - 2), (x - 1, y - 2)], fill=(255, 255, 220))
        d.point([(x, y), (x + 1, y)], fill=(220, 20, 20))                    # estrella roja
    # rayo de luz que sube de las esferas
    for i, a in enumerate((90, 255, 180)):
        d.line([(cx - 3 + i * 3, cy - 6), (cx - 3 + i * 3, 168)], fill=(255, 240, 160, a), width=1)


def dibujar_cuerpo(d, img):
    """Por capas: púas, contorno, verde, brillo, sombra del lomo, vientre y sus escamas."""
    n = len(ESPINA)
    datos = []
    for i in range(n):
        t = i / (n - 1)
        a = ESPINA[min(i + 1, n - 1)] - ESPINA[max(i - 1, 0)]
        a = a / (np.linalg.norm(a) + 1e-9)
        datos.append((i, t, ESPINA[i], a, np.array((-a[1], a[0])), radio(t)))
    for i, t, p, a, nrm, r in datos:                                           # púas del lomo
        if i % 6 == 0 and 0.08 < t < 0.97:
            base1, base2 = p - nrm * (r - 2) + a * 3, p - nrm * (r - 2) - a * 3
            punta = p - nrm * (r + 5 + 2 * (i % 12 == 0)) - a * 2
            d.polygon([tuple(base1), tuple(punta), tuple(base2)], fill=PUA, outline=K)
    capas = [
        (lambda p, nrm, r: (p, r + 1), K),
        (lambda p, nrm, r: (p, r), VERDE),
        (lambda p, nrm, r: (p - nrm * r * 0.25 + np.array((-0.2, -0.3)) * r, r * 0.5), VERDE_B),
        (lambda p, nrm, r: (p - nrm * r * 0.72, r * 0.28), VERDE_S),
        (lambda p, nrm, r: (p + nrm * r * 0.58, r * 0.45), VIENTRE_S),
        (lambda p, nrm, r: (p + nrm * r * 0.55, r * 0.38), VIENTRE),
    ]
    for f, color in capas:
        for i, t, p, a, nrm, r in datos:
            if color == VERDE_B and r < 4:
                continue
            (x, y), rr = f(p, nrm, r)
            d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=color)
    for i, t, p, a, nrm, r in datos:                                           # escamas del vientre
        if i % 4 == 2 and r > 4:
            d.line([tuple(p + nrm * r * 0.25), tuple(p + nrm * r * 0.9)], fill=VIENTRE_S)


def escamas(img):
    px = img.load()
    for y in range(H):
        for x in range(W):
            if px[x, y][:3] == VERDE and (x + 2 * y) % 4 == 0 and y % 2 == 0:
                px[x, y] = VERDE_S + (255,)
            elif px[x, y][:3] == VERDE_B and (x + 2 * y) % 6 == 3 and y % 2 == 1:
                px[x, y] = VERDE + (255,)


def brazo(d, t, direccion):
    i = int(t * (len(ESPINA) - 1))
    p = ESPINA[i]
    v = np.array(direccion, float); v /= np.linalg.norm(v)
    codo = p + v * 10 + np.array((-4, 2))
    mano = codo + v * 9
    for ancho, color in ((10, K), (8, VERDE)):
        d.line([tuple(p), tuple(codo), tuple(mano)], fill=color, width=ancho, joint='curve')
    d.line([tuple(p + (1, -2)), tuple(codo + (1, -2))], fill=VERDE_B, width=2)
    d.line([tuple(codo + (-1, 2)), tuple(mano + (-1, 2))], fill=VERDE_S, width=2)
    d.ellipse([mano[0] - 5, mano[1] - 4, mano[0] + 5, mano[1] + 5], fill=VERDE, outline=K)
    for ang in (-40, -10, 20, 50):                                              # garras
        r = math.radians(ang)
        dv = np.array((v[0] * math.cos(r) - v[1] * math.sin(r), v[0] * math.sin(r) + v[1] * math.cos(r)))
        base = mano + dv * 4
        punta = mano + dv * 10
        lado = np.array((-dv[1], dv[0])) * 1.5
        d.polygon([tuple(base + lado), tuple(punta), tuple(base - lado)], fill=CUERNO, outline=K)


def cabeza(d, brillo_ojo):
    hx, hy = ESPINA[-1]
    k, ang = 1.45, math.radians(-15)
    ca, sa = math.cos(ang), math.sin(ang)

    def T(pts):
        return [(hx + k * (x * ca - y * sa), hy + k * (x * sa + y * ca)) for x, y in pts]

    def poli(pts, fill, borde=True):
        d.polygon(T(pts), fill=fill, outline=K if borde else None)

    def linea(pts, fill, ancho):
        d.line(T(pts), fill=fill, width=ancho, joint='curve')

    # cuernos (detrás)
    for base, punta, rama_a, rama_b, color in (((-10, -14), (-7, -34), (-8, -25), (-16, -31), CUERNO_S),
                                               ((-4, -13), (9, -36), (3, -25), (-5, -34), CUERNO)):
        linea([base, punta], K, 7); linea([rama_a, rama_b], K, 5)
        linea([base, punta], color, 4); linea([rama_a, rama_b], color, 2)
    # aletas de la mejilla
    poli([(2, -4), (13, -13), (9, -4), (18, -1), (8, 2), (13, 9), (2, 6)], VERDE_S)
    # mandíbula de abajo, boca y dientes
    poli([(-6, 3), (-18, 3), (-30, 4), (-38, 6), (-37, 10), (-28, 12), (-16, 11), (-5, 9)], VERDE)
    poli([(-28, 10), (-16, 10), (-6, 8), (-16, 12)], VIENTRE, borde=False)
    poli([(-38, 2), (-30, 2), (-18, 2), (-8, 4), (-18, 5), (-30, 5), (-37, 5)], BOCA, borde=False)
    for x in (-33, -28, -23):
        poli([(x, 6), (x + 2, 6), (x + 1, 3)], (250, 250, 240))
    # cabeza y hocico
    poli([(4, -6), (0, -12), (-10, -15), (-20, -14), (-30, -11), (-38, -9), (-43, -6), (-44, -2), (-40, 1),
          (-30, 1), (-18, 1), (-8, 3), (2, 4)], VERDE)
    poli([(-6, -12), (-3, -19), (0, -12)], PUA); poli([(0, -10), (5, -16), (4, -8)], PUA)   # crestas
    poli([(-40, -1), (-30, 0), (-18, 0), (-8, 2), (-18, -2), (-34, -3)], VERDE_S, borde=False)
    linea([(-40, -7), (-24, -12), (-12, -13)], VERDE_B, 1)
    for x in (-37, -32, -27, -22):                                              # dientes de arriba
        poli([(x, 1), (x + 2, 1), (x + 1, 4)], (250, 250, 240))
    poli([(-40, 0), (-38, 0), (-39, 6)], (255, 255, 255))                       # colmillo
    # ceja, ojo rojo y nariz
    poli([(-10, -15), (-22, -16), (-31, -12), (-24, -10), (-14, -11)], VERDE_SS)
    poli([(-27, -10), (-19, -11), (-17, -7), (-25, -6)], K)
    poli([(-26, -9), (-20, -10), (-19, -8), (-24, -7)], OJO, borde=False)
    ox, oy = T([(-22, -9)])[0]
    d.point([(ox, oy)], fill=(255, 240, 200) if brillo_ojo else (255, 120, 120))
    nx, ny = T([(-41, -5)])[0]
    d.point([(nx, ny), (nx + 1, ny)], fill=K)
    # barba
    poli([(-14, 11), (-22, 18), (-12, 14), (-8, 19), (-4, 9)], VIENTRE)
    # bigotes largos
    for pts in ([(-42, -7), (-48, -13), (-50, -21), (-46, -28), (-40, -31)],
                [(-41, 0), (-48, 3), (-53, 9), (-54, 17), (-50, 24), (-44, 27)]):
        linea(pts, K, 3)
        linea(pts, BIGOTE, 1)


def personajes(img):
    d = ImageDraw.Draw(img)
    for nombre, x in (('bulma', 28), ('krillin', 66), ('goku', 106)):
        d.ellipse([x + 8, 205, x + 30, 211], fill=(16, 32, 22))
        spr = Image.open(AQUI / f'{nombre}-nino-lado-0.png').convert('RGBA')
        img.alpha_composite(spr, (x, 210 - 42))


def escena(pulso=1.0, rayo=True, brillo_ojo=True):
    img = fondo(pulso)
    d = ImageDraw.Draw(img, 'RGBA')
    nubes_y_rayos(d, rayo)
    esferas(img, d)
    dibujar_cuerpo(d, img)
    escamas(img)
    d = ImageDraw.Draw(img, 'RGBA')
    brazo(d, 0.55, (-0.2, 1))
    brazo(d, 0.80, (-0.6, 1))
    cabeza(d, brillo_ojo)
    personajes(img)
    return img


if __name__ == '__main__':
    escena().resize((W * 5, H * 5), Image.NEAREST).save(AQUI / 'shenlong-escena.png')
    cuadros = []
    for pulso, rayo, ojo in ((0.9, False, False), (1.0, False, True), (1.12, True, True), (1.0, False, True),
                             (0.9, False, False), (1.0, False, True), (1.08, False, True), (1.0, True, True)):
        cuadros.append(escena(pulso, rayo, ojo).resize((W * 3, H * 3), Image.NEAREST).convert('P', palette=Image.ADAPTIVE))
    cuadros[0].save(AQUI / 'shenlong-escena.gif', save_all=True, append_images=cuadros[1:], duration=180, loop=0)
    print('listo')
