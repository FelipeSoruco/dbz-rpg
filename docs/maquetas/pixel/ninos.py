"""Goku y Krillin niños (inicio de Dragon Ball) en pixel art, 40x44: de lado, de frente y de espaldas, caminando.
Goku: gi azul, faja blanca con lazo, muñequeras rojas, cola que se mueve y bastón mágico en la espalda.
Krillin: cabeza rapada con 6 puntos, ropa amarilla y naranja del Templo Orin.
Genera una hoja de muestra (PNG), una animación (GIF) y los cuadros sueltos en esta carpeta."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).parent
W, H = 40, 44
K = (22, 14, 24)
C = {
    'pelo': (40, 40, 54), 'pelo_b': (92, 98, 136), 'pelo_s': (20, 20, 30),
    'piel': (250, 206, 164), 'piel_s': (220, 156, 114), 'piel_b': (255, 230, 200),
    'blanco': (255, 255, 255), 'blanco_s': (200, 204, 220), 'ojo': (18, 18, 28), 'boca': (150, 56, 48),
    'cola': (156, 100, 54), 'cola_s': (112, 68, 34),
    'baston': (214, 60, 38), 'baston_b': (255, 120, 90),
    'rojo': (214, 44, 44),
    # Goku
    'gi_goku': (52, 96, 210), 'gi_goku_s': (30, 58, 146), 'gi_goku_b': (110, 150, 240),
    'zapato_goku': (34, 40, 90), 'zapato_goku_b': (76, 86, 150),
    # Krillin
    'gi_kri': (250, 200, 40), 'gi_kri_s': (204, 150, 20), 'gi_kri_b': (255, 230, 120),
    'pant_kri': (240, 120, 24), 'pant_kri_s': (190, 80, 10),
    'faja_kri': (240, 120, 24), 'faja_kri_s': (190, 80, 10),
    'zapato_kri': (96, 60, 36), 'zapato_kri_b': (150, 104, 66),
    # Bulma
    'pelo_bul': (70, 158, 204), 'pelo_bul_s': (40, 104, 150), 'pelo_bul_b': (150, 214, 240),
    'vestido': (244, 118, 168), 'vestido_s': (198, 78, 128), 'vestido_b': (255, 174, 206),
    'cinto_bul': (255, 255, 255), 'bota_bul': (150, 70, 40), 'bota_bul_b': (205, 120, 80),
    'radar': (236, 236, 228), 'pantalla': (70, 200, 110),
}
GOKU = dict(gi='gi_goku', pant='gi_goku', faja='blanco', faja_s='blanco_s', zapato='zapato_goku', muneca='rojo')
KRILLIN = dict(gi='gi_kri', pant='pant_kri', faja='faja_kri', faja_s='faja_kri_s', zapato='zapato_kri', muneca=None)

# Cola de Goku: 4 posiciones que se repiten (se mueve sola, aparte de los pasos)
COLA_LADO = [[(14, 30), (10, 31), (7, 29), (6, 25), (8, 22)],
             [(14, 30), (10, 32), (6, 31), (4, 28), (4, 24)],
             [(14, 30), (10, 30), (8, 27), (8, 23), (11, 20)],
             [(14, 30), (10, 32), (6, 31), (4, 28), (4, 24)]]
COLA_FRENTE = [[(26, 31), (30, 32), (33, 30), (34, 26), (32, 23)],
               [(26, 31), (30, 33), (34, 32), (36, 29), (36, 25)],
               [(26, 31), (29, 31), (31, 28), (31, 24), (29, 21)],
               [(26, 31), (30, 33), (34, 32), (36, 29), (36, 25)]]
COLA_ESPALDA = [[(20, 32), (20, 36), (23, 38), (27, 37), (28, 33)],
                [(20, 32), (19, 36), (16, 38), (12, 37), (11, 33)],
                [(20, 32), (20, 36), (23, 38), (27, 37), (28, 33)],
                [(20, 32), (21, 37), (20, 40), (16, 40), (14, 37)]]


def s(c, sombra):
    return c + '_s' if sombra and c + '_s' in C else c


class Lienzo:
    def __init__(self):
        self.img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)

    def parte(self, pts, color, borde=True):
        self.d.polygon(pts, fill=C[color] + (255,), outline=(K + (255,)) if borde else None)

    def mancha(self, pts, color):
        self.d.polygon(pts, fill=C[color] + (255,))

    def px(self, x, y, color):
        self.img.putpixel((x, y), C[color] + (255,))

    def linea(self, pts, color, ancho=1):
        self.d.line(pts, fill=C[color] + (255,), width=ancho)

    def ovalo(self, caja, color, borde=True):
        self.d.ellipse(caja, fill=C[color] + (255,), outline=(K + (255,)) if borde else None)

    def palo(self, a, b):
        self.d.line([a, b], fill=K + (255,), width=4)
        self.d.line([a, b], fill=C['baston'] + (255,), width=2)
        self.d.line([(a[0], a[1] - 1), (b[0], b[1] - 1)], fill=C['baston_b'] + (255,), width=1)

    def cola(self, pts):
        self.d.line(pts, fill=K + (255,), width=4, joint='curve')
        self.d.line(pts, fill=C['cola'] + (255,), width=2, joint='curve')
        self.d.ellipse([pts[-1][0] - 2, pts[-1][1] - 2, pts[-1][0] + 2, pts[-1][1] + 2], fill=C['cola'] + (255,), outline=K + (255,))

    def encima(self, otro, dy=0):
        self.img.alpha_composite(otro.img, (0, dy))


# ---------- piezas comunes ----------
def pierna_lado(L, p, hx, fx, lejos=False):
    mx = (hx + fx) / 2
    L.parte([(hx - 3, 31), (hx + 3, 31), (mx + 4, 35), (fx + 3, 38), (fx - 3, 38), (mx - 4, 35)], s(p['pant'], lejos))
    L.parte([(fx - 3, 38), (fx + 3, 38), (fx + 3, 40), (fx + 5, 41), (fx + 5, 42), (fx - 3, 42)], p['zapato'])
    L.linea([(fx - 2, 39), (fx + 1, 39)], p['zapato'] + '_b')


def pierna_frente(L, p, hx, levanta=0):
    L2 = Lienzo()
    L2.parte([(hx - 3, 31), (hx + 3, 31), (hx + 4, 35), (hx + 3, 38), (hx - 3, 38), (hx - 4, 35)], p['pant'])
    L2.mancha([(hx - 2, 32), (hx - 1, 32), (hx - 2, 37)], s(p['pant'], True))
    L2.parte([(hx - 3, 38), (hx + 3, 38), (hx + 3, 42), (hx - 3, 42)], p['zapato'])
    L2.linea([(hx - 2, 39), (hx + 1, 39)], p['zapato'] + '_b')
    L.encima(L2, -levanta)


def brazo_lado(L, p, sx, dx, lejos=False):
    fx = sx + dx
    L.parte([(sx - 2, 24), (sx + 2, 24), (sx + 2, 27), (sx - 2, 27)], s(p['gi'], lejos))
    L.parte([(sx - 1, 27), (sx + 1, 27), (fx + 1, 30), (fx - 1, 30)], 'piel_s' if lejos else 'piel')
    if p['muneca']:
        L.parte([(fx - 1, 30), (fx + 1, 30), (fx + 1, 31), (fx - 1, 31)], p['muneca'])
    L.parte([(fx - 2, 31), (fx + 2, 31), (fx + 2, 34), (fx - 2, 34)], 'piel_s' if lejos else 'piel')


def brazo_frente(L, p, sx, sw, sombra=False):
    L.parte([(sx, 24), (sx + 3, 24), (sx + 3, 27), (sx, 27)], p['gi'])
    L.parte([(sx + 1, 27), (sx + 2, 27), (sx + 2, 30 + sw), (sx + 1, 30 + sw)], 'piel_s' if sombra else 'piel')
    if p['muneca']:
        L.parte([(sx, 30 + sw), (sx + 3, 30 + sw), (sx + 3, 31 + sw), (sx, 31 + sw)], p['muneca'])
    L.parte([(sx, 31 + sw), (sx + 3, 31 + sw), (sx + 3, 34 + sw), (sx, 34 + sw)], 'piel_s' if sombra else 'piel')


def torso_lado(L, p, escote):
    L.parte([(15, 23), (25, 23), (26, 31), (14, 31)], p['gi'])
    L.mancha([(15, 25), (18, 24), (18, 29), (15, 29)], s(p['gi'], True))
    L.mancha([(22, 24), (24, 24), (24, 26)], p['gi'] + '_b')
    if escote:
        L.parte([(21, 23), (25, 23), (23, 27)], 'piel')
    L.parte([(14, 29), (26, 29), (26, 32), (14, 32)], p['faja'])
    L.linea([(15, 31), (25, 31)], p['faja_s'])


def torso_frente(L, p, escote):
    L.parte([(14, 23), (27, 23), (28, 31), (13, 31)], p['gi'])
    L.mancha([(14, 25), (17, 24), (17, 29), (14, 29)], s(p['gi'], True))
    L.mancha([(24, 24), (26, 24), (26, 28), (25, 28)], p['gi'] + '_b')
    if escote:
        L.parte([(18, 23), (23, 23), (20, 28)], 'piel')
    else:
        L.linea([(18, 23), (21, 27), (23, 23)], s(p['gi'], True))
    L.parte([(13, 29), (28, 29), (28, 32), (13, 32)], p['faja'])
    L.linea([(14, 31), (27, 31)], p['faja_s'])
    L.parte([(19, 29), (22, 29), (22, 32), (19, 32)], p['faja'])  # nudo


# ---------- Goku ----------
def goku_lado(paso, t):
    L, p = Lienzo(), GOKU
    ad, at = {0: (23, 18), 1: (26, 15), 2: (20, 21)}[paso]
    L.palo((4, 38), (34, 12))
    L.cola(COLA_LADO[t])
    brazo_lado(L, p, 17, {0: 0, 1: 2, 2: -2}[paso], lejos=True)
    pierna_lado(L, p, 18, at, lejos=True)
    torso_lado(L, p, escote=True)
    L.parte([(14, 29), (11, 27), (11, 32)], 'blanco')                 # lazo de la faja
    L.parte([(13, 32), (11, 36), (14, 35)], 'blanco')
    pierna_lado(L, p, 22, ad)
    brazo_lado(L, p, 22, {0: 1, 1: -2, 2: 3}[paso])
    L.parte([(19, 21), (23, 21), (23, 24), (19, 24)], 'piel_s')
    L.ovalo((15, 8, 28, 23), 'piel')
    L.mancha([(16, 15), (18, 13), (19, 21), (17, 21)], 'piel_s')
    L.parte([(17, 20), (14, 19), (15, 17), (10, 16), (14, 13), (7, 10), (14, 10), (11, 4), (17, 7), (18, 1),
             (22, 5), (25, 0), (26, 5), (31, 3), (29, 8), (33, 9), (29, 11), (30, 14), (27, 12), (26, 14),
             (24, 11), (23, 14), (21, 12), (20, 18), (18, 16)], 'pelo')
    L.mancha([(17, 6), (19, 3), (20, 6)], 'pelo_b'); L.mancha([(24, 3), (25, 1), (26, 5)], 'pelo_b')
    L.mancha([(13, 13), (10, 15), (15, 15)], 'pelo_s')
    L.ovalo((18, 13, 21, 18), 'piel'); L.px(19, 15, 'piel_s'); L.px(19, 16, 'piel_s')  # oreja
    for x, y, c in ((24, 15, 'blanco'), (24, 16, 'blanco'), (25, 15, 'ojo'), (25, 16, 'ojo'), (26, 15, 'ojo'), (26, 16, 'ojo'), (25, 17, 'ojo')):
        L.px(x, y, c)
    L.px(25, 15, 'blanco')                                             # brillo del ojo
    L.linea([(24, 13), (26, 13)], 'pelo')
    L.px(27, 18, 'piel_s'); L.linea([(24, 20), (26, 20)], 'boca'); L.px(26, 19, 'boca')
    return L.img


def goku_frente(paso, t):
    L, p = Lienzo(), GOKU
    L.palo((7, 37), (34, 10))
    L.cola(COLA_FRENTE[t])
    pierna_frente(L, p, 17, {0: 0, 1: 2, 2: 0}[paso]); pierna_frente(L, p, 24, {0: 0, 1: 0, 2: 2}[paso])
    torso_frente(L, p, escote=True)
    brazo_frente(L, p, 10, {0: 0, 1: -1, 2: 1}[paso]); brazo_frente(L, p, 28, {0: 0, 1: 1, 2: -1}[paso])
    L.parte([(18, 21), (23, 21), (23, 24), (18, 24)], 'piel_s')
    L.ovalo((13, 8, 28, 23), 'piel')
    L.parte([(12, 13), (14, 13), (14, 17), (12, 17)], 'piel_s'); L.parte([(27, 13), (29, 13), (29, 17), (27, 17)], 'piel_s')
    L.parte([(14, 14), (9, 12), (13, 10), (7, 6), (14, 7), (12, 2), (17, 5), (19, 0), (21, 4), (24, 0), (25, 5),
             (30, 2), (29, 7), (35, 6), (29, 10), (33, 12), (28, 14), (27, 11), (25, 14), (24, 11), (22, 14),
             (21, 11), (19, 14), (18, 11), (16, 14), (15, 11)], 'pelo')
    L.mancha([(18, 4), (19, 1), (20, 5)], 'pelo_b'); L.mancha([(24, 3), (24, 1), (25, 5)], 'pelo_b')
    for x in (16, 22):  # ojos grandes de niño con brillo
        for dx, dy, c in ((0, 0, 'ojo'), (1, 0, 'ojo'), (0, 1, 'blanco'), (1, 1, 'ojo'), (0, 2, 'ojo'), (1, 2, 'ojo')):
            L.px(x + dx + 1, 15 + dy, c)
    L.linea([(16, 14), (18, 14)], 'pelo'); L.linea([(23, 14), (25, 14)], 'pelo')
    L.px(20, 18, 'piel_s'); L.linea([(19, 20), (21, 20)], 'boca')
    return L.img


def goku_espaldas(paso, t):
    L, p = Lienzo(), GOKU
    pierna_frente(L, p, 17, {0: 0, 1: 2, 2: 0}[paso]); pierna_frente(L, p, 24, {0: 0, 1: 0, 2: 2}[paso])
    torso_frente(L, p, escote=False)
    L.parte([(20, 29), (15, 26), (15, 33)], 'blanco'); L.parte([(21, 29), (26, 26), (26, 33)], 'blanco')  # lazo grande
    L.parte([(18, 29), (23, 29), (23, 32), (18, 32)], 'blanco')
    brazo_frente(L, p, 10, {0: 0, 1: 1, 2: -1}[paso], True); brazo_frente(L, p, 28, {0: 0, 1: -1, 2: 1}[paso], True)
    L.cola(COLA_ESPALDA[t])
    L.palo((35, 37), (7, 10))
    L.parte([(18, 21), (23, 21), (23, 24), (18, 24)], 'piel_s')
    L.parte([(14, 18), (9, 15), (13, 12), (7, 7), (14, 8), (12, 2), (17, 5), (19, 0), (21, 4), (24, 0), (25, 5),
             (30, 2), (29, 8), (35, 7), (29, 12), (33, 15), (28, 18), (26, 21), (24, 19), (22, 22), (20, 19),
             (18, 22), (16, 19)], 'pelo')
    L.mancha([(18, 4), (19, 1), (20, 5)], 'pelo_b'); L.mancha([(15, 12), (21, 10), (19, 14)], 'pelo_b')
    L.mancha([(10, 15), (14, 13), (15, 17)], 'pelo_s')
    return L.img


# ---------- Krillin ----------
def krillin_lado(paso, t=0):
    L, p = Lienzo(), KRILLIN
    ad, at = {0: (23, 18), 1: (26, 15), 2: (20, 21)}[paso]
    brazo_lado(L, p, 17, {0: 0, 1: 2, 2: -2}[paso], lejos=True)
    pierna_lado(L, p, 18, at, lejos=True)
    torso_lado(L, p, escote=False)
    L.parte([(14, 29), (12, 34), (15, 33)], p['faja'])                # punta de la faja
    pierna_lado(L, p, 22, ad)
    brazo_lado(L, p, 22, {0: 1, 1: -2, 2: 3}[paso])
    L.parte([(19, 21), (23, 21), (23, 24), (19, 24)], 'piel_s')
    L.ovalo((14, 7, 29, 23), 'piel')                                   # cabeza redonda y rapada
    L.mancha([(15, 13), (17, 10), (18, 20), (16, 20)], 'piel_s')
    L.mancha([(21, 9), (25, 8), (24, 10)], 'piel_b')                   # brillo de la cabeza
    for x, y in ((23, 11), (25, 11), (24, 13)):                         # puntos (de lado se ven 3)
        L.px(x, y, 'ojo')
    L.ovalo((17, 13, 21, 19), 'piel'); L.px(18, 15, 'piel_s'); L.px(18, 16, 'piel_s'); L.px(19, 17, 'piel_s')  # oreja
    L.px(25, 16, 'blanco'); L.px(25, 17, 'ojo'); L.px(26, 16, 'ojo'); L.px(26, 17, 'ojo'); L.px(26, 18, 'ojo')
    L.linea([(24, 14), (26, 14)], 'piel_s')
    L.linea([(24, 20), (26, 20)], 'boca')
    return L.img


def krillin_frente(paso, t=0):
    L, p = Lienzo(), KRILLIN
    pierna_frente(L, p, 17, {0: 0, 1: 2, 2: 0}[paso]); pierna_frente(L, p, 24, {0: 0, 1: 0, 2: 2}[paso])
    torso_frente(L, p, escote=False)
    brazo_frente(L, p, 10, {0: 0, 1: -1, 2: 1}[paso]); brazo_frente(L, p, 28, {0: 0, 1: 1, 2: -1}[paso])
    L.parte([(18, 21), (23, 21), (23, 24), (18, 24)], 'piel_s')
    L.ovalo((9, 12, 14, 19), 'piel'); L.ovalo((27, 12, 32, 19), 'piel')
    L.ovalo((12, 6, 29, 23), 'piel')
    L.mancha([(14, 12), (16, 9), (17, 20), (15, 20)], 'piel_s')
    L.mancha([(18, 8), (23, 7), (21, 9)], 'piel_b')
    for x in (18, 20, 22):                                              # 6 puntos en la frente
        L.px(x, 10, 'ojo'); L.px(x + 1, 12, 'ojo')
    for x in (16, 23):
        L.px(x, 16, 'blanco'); L.px(x + 1, 16, 'ojo'); L.px(x, 17, 'ojo'); L.px(x + 1, 17, 'ojo')
    L.linea([(16, 14), (17, 14)], 'piel_s'); L.linea([(23, 14), (24, 14)], 'piel_s')
    L.linea([(19, 20), (21, 20)], 'boca')                               # sin nariz, como en la serie
    return L.img


def krillin_espaldas(paso, t=0):
    L, p = Lienzo(), KRILLIN
    pierna_frente(L, p, 17, {0: 0, 1: 2, 2: 0}[paso]); pierna_frente(L, p, 24, {0: 0, 1: 0, 2: 2}[paso])
    torso_frente(L, p, escote=False)
    L.parte([(20, 31), (18, 36), (21, 35)], p['faja'])
    brazo_frente(L, p, 10, {0: 0, 1: 1, 2: -1}[paso], True); brazo_frente(L, p, 28, {0: 0, 1: -1, 2: 1}[paso], True)
    L.parte([(18, 21), (23, 21), (23, 24), (18, 24)], 'piel_s')
    L.ovalo((9, 12, 14, 19), 'piel'); L.ovalo((27, 12, 32, 19), 'piel')
    L.ovalo((12, 6, 29, 23), 'piel')
    L.mancha([(25, 9), (28, 14), (27, 19), (24, 21), (26, 15)], 'piel_s')
    L.mancha([(16, 9), (20, 8), (18, 10)], 'piel_b')
    return L.img


# ---------- Bulma ----------
def pierna_bul_lado(L, hx, fx, lejos=False):
    L.parte([(hx - 2, 33), (hx + 1, 33), (fx + 1, 38), (fx - 2, 38)], 'piel_s' if lejos else 'piel')
    L.parte([(fx - 3, 37), (fx + 2, 37), (fx + 2, 40), (fx + 4, 41), (fx + 4, 42), (fx - 3, 42)], 'bota_bul')
    L.linea([(fx - 2, 38), (fx + 1, 38)], 'bota_bul_b')


def pierna_bul_frente(L, hx, levanta=0):
    L2 = Lienzo()
    L2.parte([(hx - 2, 33), (hx + 1, 33), (hx + 1, 38), (hx - 2, 38)], 'piel')
    L2.parte([(hx - 3, 37), (hx + 2, 37), (hx + 2, 42), (hx - 3, 42)], 'bota_bul')
    L2.linea([(hx - 2, 38), (hx + 1, 38)], 'bota_bul_b')
    L.encima(L2, -levanta)


def brazo_bul_lado(L, sx, dx, lejos=False, radar=False):
    fx = sx + dx
    L.parte([(sx - 1, 24), (sx + 2, 24), (fx + 1, 30), (fx - 2, 30)], 'piel_s' if lejos else 'piel')
    L.parte([(fx - 2, 30), (fx + 2, 30), (fx + 2, 33), (fx - 2, 33)], 'piel_s' if lejos else 'piel')
    if radar:  # el Radar del Dragón en la mano
        L.ovalo((fx, 27, fx + 6, 33), 'radar'); L.ovalo((fx + 1, 28, fx + 5, 32), 'pantalla', borde=False)
        L.px(fx + 3, 30, 'rojo')


def vestido_lado(L):
    L.parte([(15, 23), (24, 23), (25, 29), (28, 34), (12, 34), (14, 29)], 'vestido')
    L.mancha([(15, 25), (17, 24), (17, 33), (14, 33)], 'vestido_s')
    L.mancha([(21, 24), (23, 24), (23, 27)], 'vestido_b')
    L.parte([(14, 28), (25, 28), (25, 30), (14, 30)], 'cinto_bul')


def vestido_frente(L):
    L.parte([(14, 23), (26, 23), (27, 29), (30, 34), (10, 34), (13, 29)], 'vestido')
    L.mancha([(14, 25), (16, 24), (15, 33), (12, 33)], 'vestido_s')
    L.mancha([(23, 24), (25, 24), (25, 27), (24, 27)], 'vestido_b')
    L.parte([(13, 28), (27, 28), (27, 30), (13, 30)], 'cinto_bul')
    L.linea([(17, 31), (16, 33)], 'vestido_s'); L.linea([(23, 31), (24, 33)], 'vestido_s')  # pliegues


def bulma_lado(paso, t=0):
    L = Lienzo()
    ad, at = {0: (22, 18), 1: (25, 15), 2: (19, 21)}[paso]
    brazo_bul_lado(L, 17, {0: -1, 1: 1, 2: -3}[paso], lejos=True)
    pierna_bul_lado(L, 18, at, lejos=True)
    vestido_lado(L)
    pierna_bul_lado(L, 21, ad)
    # coleta al costado, atada con cinta roja, que se balancea un poco al caminar
    cx = {0: 0, 1: -1, 2: 1}[paso]
    L.parte([(15, 12), (11, 13), (9 + cx, 18), (9 + cx, 24), (11 + cx, 27), (13, 22), (14, 16)], 'pelo_bul')
    L.mancha([(11, 15), (12, 14), (11 + cx, 24)], 'pelo_bul_s')
    L.parte([(19, 21), (23, 21), (23, 24), (19, 24)], 'piel_s')
    L.ovalo((15, 8, 28, 23), 'piel')
    L.mancha([(16, 15), (18, 13), (19, 21), (17, 21)], 'piel_s')
    L.parte([(15, 18), (14, 12), (16, 8), (20, 5), (25, 5), (29, 8), (30, 12), (28, 11), (27, 14), (25, 11),
             (23, 14), (21, 11), (19, 15), (17, 13)], 'pelo_bul')       # pelo con flequillo
    L.mancha([(19, 7), (24, 6), (22, 8)], 'pelo_bul_b')
    L.parte([(12, 10), (15, 11), (12, 13)], 'rojo'); L.parte([(15, 11), (17, 9), (17, 13)], 'rojo')  # cinta
    L.ovalo((18, 14, 21, 18), 'piel'); L.px(19, 16, 'piel_s')
    for x, y, c in ((24, 15, 'ojo'), (25, 15, 'ojo'), (26, 15, 'ojo'), (24, 16, 'blanco'), (25, 16, 'ojo'), (24, 17, 'ojo'), (25, 17, 'ojo'), (27, 14, 'ojo')):
        L.px(x, y, c)                                                   # ojo grande con pestaña
    L.px(27, 18, 'piel_s'); L.linea([(25, 20), (26, 20)], 'boca')
    brazo_bul_lado(L, 22, {0: 2, 1: 0, 2: 3}[paso], radar=True)
    return L.img


def bulma_frente(paso, t=0):
    L = Lienzo()
    cx = {0: 0, 1: 1, 2: -1}[paso]
    L.parte([(27, 10), (31, 12), (33 + cx, 18), (33 + cx, 25), (31 + cx, 28), (29, 22), (28, 14)], 'pelo_bul')  # coleta
    L.mancha([(31, 14), (32 + cx, 22), (31, 22)], 'pelo_bul_s')
    pierna_bul_frente(L, 17, {0: 0, 1: 2, 2: 0}[paso]); pierna_bul_frente(L, 23, {0: 0, 1: 0, 2: 2}[paso])
    vestido_frente(L)
    for sx, sw in ((10, {0: 0, 1: -1, 2: 1}[paso]), (27, {0: 0, 1: 1, 2: -1}[paso])):
        L.parte([(sx + 1, 24), (sx + 3, 24), (sx + 3, 31 + sw), (sx + 1, 31 + sw)], 'piel')
        L.parte([(sx, 31 + sw), (sx + 3, 31 + sw), (sx + 3, 34 + sw), (sx, 34 + sw)], 'piel')
    L.parte([(18, 21), (23, 21), (23, 24), (18, 24)], 'piel_s')
    L.ovalo((13, 8, 28, 23), 'piel')
    L.parte([(13, 18), (12, 12), (15, 7), (20, 5), (24, 5), (28, 8), (29, 13), (28, 18), (27, 12), (25, 14),
             (24, 11), (22, 14), (20, 11), (18, 14), (17, 11), (15, 14), (14, 12)], 'pelo_bul')
    L.mancha([(17, 7), (22, 6), (20, 8)], 'pelo_bul_b')
    L.parte([(25, 10), (28, 8), (28, 12)], 'rojo'); L.parte([(28, 10), (31, 8), (31, 12)], 'rojo')  # cinta
    for x in (16, 23):  # ojos grandes con pestañas
        L.linea([(x - 1, 14), (x + 2, 14)], 'ojo')
        for dx, dy, c in ((0, 0, 'blanco'), (1, 0, 'ojo'), (0, 1, 'ojo'), (1, 1, 'ojo'), (0, 2, 'ojo'), (1, 2, 'ojo')):
            L.px(x + dx, 15 + dy, c)
    L.linea([(19, 20), (21, 20)], 'boca')
    return L.img


def bulma_espaldas(paso, t=0):
    L = Lienzo()
    pierna_bul_frente(L, 17, {0: 0, 1: 2, 2: 0}[paso]); pierna_bul_frente(L, 23, {0: 0, 1: 0, 2: 2}[paso])
    vestido_frente(L)
    for sx, sw in ((10, {0: 0, 1: 1, 2: -1}[paso]), (27, {0: 0, 1: -1, 2: 1}[paso])):
        L.parte([(sx + 1, 24), (sx + 3, 24), (sx + 3, 31 + sw), (sx + 1, 31 + sw)], 'piel_s')
        L.parte([(sx, 31 + sw), (sx + 3, 31 + sw), (sx + 3, 34 + sw), (sx, 34 + sw)], 'piel_s')
    L.parte([(18, 21), (23, 21), (23, 24), (18, 24)], 'piel_s')
    L.ovalo((13, 7, 28, 23), 'pelo_bul')
    L.mancha([(15, 10), (20, 8), (18, 12)], 'pelo_bul_b')
    cx = {0: 0, 1: -1, 2: 1}[paso]
    L.parte([(12, 11), (9, 13), (7 + cx, 19), (7 + cx, 26), (9 + cx, 29), (12, 24), (14, 16)], 'pelo_bul')
    L.mancha([(10, 15), (11, 14), (9 + cx, 26)], 'pelo_bul_s')
    L.parte([(10, 11), (13, 9), (13, 13)], 'rojo'); L.parte([(13, 11), (16, 9), (16, 13)], 'rojo')
    return L.img


# ---------- salida ----------
def grande(img, z):
    return img.resize((img.width * z, img.height * z), Image.NEAREST)


def hoja(personajes, z=5):
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 20)
    p = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
    cw, ch = W * z, H * z
    bloque = 3 * (cw + 16)
    h = Image.new('RGBA', (175 + len(personajes) * (bloque + 40), 96 + 3 * (ch + 30)), (233, 244, 226, 255))
    d = ImageDraw.Draw(h)
    d.text((16, 14), 'Goku, Krillin y Bulma · muestra (40 × 44 píxeles, vista 5 veces más grande)', font=f, fill=(40, 40, 40))
    for c, (nombre, vistas) in enumerate(personajes.items()):
        x0 = 175 + c * (bloque + 40)
        d.text((x0, 50), nombre, font=f, fill=(40, 40, 40))
        for i, (vista, fn) in enumerate(vistas.items()):
            y = 86 + i * (ch + 30)
            if c == 0:
                d.text((16, y + ch // 2 - 10), vista, font=f, fill=(40, 40, 40))
            for j, (paso, txt) in enumerate(((0, 'quieto'), (1, 'paso 1'), (2, 'paso 2'))):
                x = x0 + j * (cw + 16)
                d.rectangle([x - 3, y - 3, x + cw + 3, y + ch + 3], fill=(214, 232, 204))
                h.alpha_composite(grande(fn(paso, j), z), (x, y))
                d.text((x, y + ch + 4), txt, font=p, fill=(70, 70, 70))
    return h


def gif(personajes, z=4):
    cuadros, t = [], 0
    for vista in ('De lado', 'De frente', 'De espaldas'):
        for _ in range(4):
            for paso in (1, 0, 2, 0):
                fondo = Image.new('RGBA', (len(personajes) * (W * z + 20) + 20, H * z + 16), (120, 194, 90, 255))
                for k, (nombre, vistas) in enumerate(personajes.items()):
                    x = 20 + k * (W * z + 20)
                    ImageDraw.Draw(fondo).ellipse([x + 40, H * z - 10, x + W * z - 40, H * z + 8], fill=(86, 150, 64, 255))
                    fondo.alpha_composite(grande(vistas[vista](paso, t % 4), z), (x, 4))
                cuadros.append(fondo.convert('P', palette=Image.ADAPTIVE))
                t += 1
    cuadros[0].save(AQUI / 'ninos-caminando.gif', save_all=True, append_images=cuadros[1:], duration=150, loop=0, disposal=2)


if __name__ == '__main__':
    personajes = {
        'Goku': {'De lado': goku_lado, 'De frente': goku_frente, 'De espaldas': goku_espaldas},
        'Krillin': {'De lado': krillin_lado, 'De frente': krillin_frente, 'De espaldas': krillin_espaldas},
        'Bulma': {'De lado': bulma_lado, 'De frente': bulma_frente, 'De espaldas': bulma_espaldas},
    }
    hoja(personajes).save(AQUI / 'ninos-muestra.png')
    gif(personajes)
    for nombre, vistas in personajes.items():
        for vista, fn in vistas.items():
            for paso in (0, 1, 2):
                fn(paso, 0).save(AQUI / f"{nombre.lower()}-nino-{vista.split()[-1].lower()}-{paso}.png")
    print('listo')
