"""Goku niño en pixel art más detallado (44x50): de lado, de frente y de espaldas, con cola y bastón.
Cada parte se dibuja como polígono sin suavizado (pixel art) con su contorno; luego se agregan sombras y brillos.
Genera una hoja de muestra (PNG), una animación (GIF) y los cuadros sueltos en esta carpeta."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).parent
W, H = 44, 50
K = (22, 14, 24)
C = {
    'pelo': (40, 40, 54), 'pelo_b': (92, 98, 136), 'pelo_s': (20, 20, 30),
    'piel': (250, 206, 164), 'piel_s': (220, 156, 114), 'piel_b': (255, 228, 196),
    'gi': (246, 126, 22), 'gi_s': (196, 82, 8), 'gi_b': (255, 172, 72),
    'azul': (44, 92, 222), 'azul_s': (24, 54, 150),
    'bota': (48, 44, 76), 'bota_b': (96, 92, 140),
    'cola': (156, 100, 54), 'cola_s': (112, 68, 34),
    'baston': (214, 60, 38), 'baston_s': (150, 34, 24), 'baston_b': (255, 120, 90),
    'blanco': (255, 255, 255), 'ojo': (18, 18, 28), 'boca': (150, 56, 48),
}


class Lienzo:
    def __init__(self):
        self.img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.img)

    def parte(self, pts, color, borde=True):
        self.d.polygon(pts, fill=C[color] + (255,), outline=(K + (255,)) if borde else None)

    def mancha(self, pts, color):
        self.d.polygon(pts, fill=C[color] + (255,))

    def px(self, x, y, color):
        self.img.putpixel((x, y), (C[color] if color in C else color) + (255,))

    def linea(self, pts, color, ancho=1):
        self.d.line(pts, fill=C[color] + (255,), width=ancho)

    def ovalo(self, caja, color, borde=True):
        self.d.ellipse(caja, fill=C[color] + (255,), outline=(K + (255,)) if borde else None)

    def palo(self, a, b, ancho=3):
        """Bastón mágico: borde oscuro, cuerpo rojo y brillo."""
        self.d.line([a, b], fill=K + (255,), width=ancho + 2)
        self.d.line([a, b], fill=C['baston'] + (255,), width=ancho)
        self.d.line([(a[0], a[1] - 1), (b[0], b[1] - 1)], fill=C['baston_b'] + (255,), width=1)

    def cola(self, pts):
        self.d.line(pts, fill=K + (255,), width=5, joint='curve')
        self.d.line(pts, fill=C['cola'] + (255,), width=3, joint='curve')
        self.d.line([(x, y + 1) for x, y in pts], fill=C['cola_s'] + (255,), width=1)


def pierna(L, hx, fx, lejos=False, toe=1):
    """Pantalón ancho del gi y bota. hx: cadera, fx: tobillo. toe: +1 mira a la derecha, -1 izquierda, 0 de frente."""
    g, gs = ('gi_s', 'gi_s') if lejos else ('gi', 'gi_s')
    mx = (hx + fx) / 2
    L.parte([(hx - 3, 33), (hx + 3, 33), (mx + 4, 37), (fx + 3, 41), (fx - 3, 41), (mx - 4, 37)], g)
    if not lejos:
        L.mancha([(hx - 2, 34), (hx - 1, 34), (mx - 2, 37), (fx - 2, 40), (mx - 3, 37)], gs)
    if toe == 0:
        L.parte([(fx - 3, 41), (fx + 3, 41), (fx + 3, 47), (fx - 3, 47)], 'bota')
    elif toe > 0:
        L.parte([(fx - 3, 41), (fx + 3, 41), (fx + 3, 44), (fx + 6, 45), (fx + 6, 47), (fx - 3, 47)], 'bota')
    else:
        L.parte([(fx - 3, 41), (fx + 3, 41), (fx + 3, 47), (fx - 6, 47), (fx - 6, 45), (fx - 3, 44)], 'bota')
    L.linea([(fx - 2, 42), (fx + 1, 42)], 'bota_b')


def brazo_lado(L, sx, fist_dx, lejos=False):
    g = 'gi_s' if lejos else 'gi'
    L.parte([(sx - 2, 23), (sx + 3, 23), (sx + 3, 27), (sx - 2, 27)], g)
    fx = sx + fist_dx
    L.parte([(sx - 1, 27), (sx + 2, 27), (fx + 2, 31), (fx - 1, 31)], 'piel_s' if lejos else 'piel')
    L.parte([(fx - 1, 30), (fx + 2, 30), (fx + 2, 32), (fx - 1, 32)], 'azul')
    L.parte([(fx - 2, 32), (fx + 3, 32), (fx + 3, 36), (fx - 2, 36)], 'piel_s' if lejos else 'piel')


def de_lado(paso=0):
    """Goku niño mirando a la derecha. paso: 0 quieto, 1 y 2 caminando."""
    L = Lienzo()
    ad, at = {0: (25, 18), 1: (28, 15), 2: (22, 21)}[paso]  # tobillo de la pierna de adelante / de atrás
    L.palo((5, 41), (37, 13))                                 # bastón en la espalda
    L.cola([(15, 33), (10, 35), (6, 33), (5, 29), (7, 26)])
    brazo_lado(L, 18, {0: 0, 1: 2, 2: -2}[paso], lejos=True)
    pierna(L, 18, at, lejos=True)
    L.parte([(15, 22), (27, 22), (28, 33), (14, 33)], 'gi')   # torso
    L.mancha([(15, 24), (18, 23), (18, 31), (15, 31)], 'gi_s')
    L.mancha([(24, 23), (26, 23), (26, 25)], 'gi_b')
    L.parte([(22, 22), (27, 22), (25, 26)], 'azul')           # camiseta bajo el gi
    L.parte([(14, 31), (28, 31), (28, 34), (14, 34)], 'azul')  # cinturón
    L.linea([(15, 33), (27, 33)], 'azul_s')
    pierna(L, 24, ad)
    brazo_lado(L, 24, {0: 1, 1: -2, 2: 3}[paso])
    L.parte([(20, 19), (24, 19), (24, 23), (20, 23)], 'piel_s')  # cuello
    L.ovalo((17, 8, 30, 22), 'piel')                              # cara
    L.mancha([(18, 15), (20, 13), (21, 20), (19, 20)], 'piel_s')
    # pelo: puntas hacia atrás y arriba, flequillo sobre la frente
    L.parte([(16, 19), (13, 18), (15, 16), (9, 15), (14, 12), (8, 9), (15, 9), (12, 3), (18, 6), (19, 1),
             (23, 5), (26, 0), (27, 5), (32, 3), (30, 8), (34, 9), (30, 11), (31, 14), (28, 12), (27, 15),
             (25, 11), (24, 14), (22, 12), (21, 17), (19, 15), (18, 19)], 'pelo')
    L.mancha([(18, 7), (20, 4), (21, 7)], 'pelo_b')
    L.mancha([(25, 4), (26, 2), (27, 6)], 'pelo_b')
    L.mancha([(14, 13), (11, 15), (16, 16)], 'pelo_s')
    L.parte([(20, 14), (22, 14), (22, 17), (20, 17)], 'piel_s')  # oreja
    L.px(27, 15, 'blanco'); L.px(28, 15, 'ojo'); L.px(28, 16, 'ojo'); L.px(27, 16, 'blanco')
    L.linea([(26, 13), (29, 14)], 'ojo')                         # ceja decidida
    L.px(29, 18, 'piel_s'); L.px(28, 20, 'boca'); L.px(29, 20, 'boca')
    return L.img


def de_frente(paso=0):
    L = Lienzo()
    L.palo((8, 40), (36, 12))
    L.cola([(29, 33), (32, 35), (35, 34), (37, 31), (36, 27), (34, 25)])
    iz, de = {0: (19, 25), 1: (19, 25), 2: (19, 25)}[paso]
    lev_i, lev_d = {0: (0, 0), 1: (-2, 0), 2: (0, -2)}[paso]
    for hx, levanta in ((iz, lev_i), (de, lev_d)):
        L2 = Lienzo(); pierna(L2, hx, hx, toe=0)
        L.img.alpha_composite(L2.img, (0, levanta))
    L.parte([(15, 22), (29, 22), (30, 33), (14, 33)], 'gi')
    L.mancha([(15, 24), (18, 23), (18, 31), (15, 31)], 'gi_s')
    L.mancha([(26, 23), (28, 23), (28, 30), (27, 30)], 'gi_b')
    L.parte([(19, 22), (25, 22), (22, 27)], 'azul')
    L.parte([(14, 31), (30, 31), (30, 34), (14, 34)], 'azul')
    L.linea([(15, 33), (29, 33)], 'azul_s')
    for sx, sw in ((11, {0: 0, 1: -1, 2: 1}[paso]), (29, {0: 0, 1: 1, 2: -1}[paso])):
        L.parte([(sx, 23), (sx + 4, 23), (sx + 4, 27), (sx, 27)], 'gi')
        L.parte([(sx + 1, 27), (sx + 3, 27), (sx + 3, 30 + sw), (sx + 1, 30 + sw)], 'piel')
        L.parte([(sx + 1, 30 + sw), (sx + 3, 30 + sw), (sx + 3, 32 + sw), (sx + 1, 32 + sw)], 'azul')
        L.parte([(sx, 32 + sw), (sx + 4, 32 + sw), (sx + 4, 35 + sw), (sx, 35 + sw)], 'piel')
    L.parte([(20, 19), (24, 19), (24, 23), (20, 23)], 'piel_s')
    L.ovalo((15, 8, 29, 22), 'piel')
    L.parte([(14, 13), (16, 13), (16, 17), (14, 17)], 'piel_s'); L.parte([(28, 13), (30, 13), (30, 17), (28, 17)], 'piel_s')
    L.parte([(15, 14), (10, 12), (14, 10), (8, 6), (15, 7), (13, 2), (18, 5), (20, 0), (22, 4), (25, 0), (26, 5),
             (31, 2), (30, 7), (36, 6), (30, 10), (34, 12), (29, 14), (28, 11), (26, 14), (25, 11), (23, 15),
             (22, 11), (20, 15), (19, 11), (17, 14), (16, 11)], 'pelo')
    L.mancha([(19, 4), (20, 1), (21, 5)], 'pelo_b'); L.mancha([(25, 3), (25, 1), (26, 5)], 'pelo_b')
    for x in (18, 24):  # ojos grandes
        L.px(x, 16, 'blanco'); L.px(x + 1, 16, 'ojo'); L.px(x, 17, 'blanco'); L.px(x + 1, 17, 'ojo')
    L.linea([(17, 14), (20, 15)], 'ojo'); L.linea([(24, 15), (27, 14)], 'ojo')
    L.px(21, 20, 'boca'); L.px(22, 20, 'boca')
    return L.img


def de_espaldas(paso=0):
    L = Lienzo()
    lev_i, lev_d = {0: (0, 0), 1: (-2, 0), 2: (0, -2)}[paso]
    for hx, levanta in ((19, lev_i), (25, lev_d)):
        L2 = Lienzo(); pierna(L2, hx, hx, toe=0)
        L.img.alpha_composite(L2.img, (0, levanta))
    L.parte([(15, 22), (29, 22), (30, 33), (14, 33)], 'gi')
    L.mancha([(26, 23), (28, 23), (29, 31), (26, 31)], 'gi_s')
    L.ovalo((18, 24, 26, 31), 'blanco')                          # círculo de la escuela de Roshi
    L.parte([(21, 26), (23, 26), (23, 29), (21, 29)], 'gi_s')
    L.parte([(14, 31), (30, 31), (30, 34), (14, 34)], 'azul')
    for sx, sw in ((11, {0: 0, 1: 1, 2: -1}[paso]), (29, {0: 0, 1: -1, 2: 1}[paso])):
        L.parte([(sx, 23), (sx + 4, 23), (sx + 4, 27), (sx, 27)], 'gi')
        L.parte([(sx + 1, 27), (sx + 3, 27), (sx + 3, 30 + sw), (sx + 1, 30 + sw)], 'piel_s')
        L.parte([(sx + 1, 30 + sw), (sx + 3, 30 + sw), (sx + 3, 32 + sw), (sx + 1, 32 + sw)], 'azul')
        L.parte([(sx, 32 + sw), (sx + 4, 32 + sw), (sx + 4, 35 + sw), (sx, 35 + sw)], 'piel_s')
    L.cola([(22, 33), (22, 37), (25, 39), (29, 38), (31, 35)])
    L.palo((36, 40), (8, 12))
    L.parte([(20, 19), (24, 19), (24, 23), (20, 23)], 'piel_s')
    L.parte([(15, 18), (10, 15), (14, 12), (8, 7), (15, 8), (13, 2), (18, 5), (20, 0), (22, 4), (25, 0), (26, 5),
             (31, 2), (30, 8), (36, 7), (30, 12), (34, 15), (29, 18), (27, 21), (25, 19), (23, 22), (21, 19), (19, 22), (17, 19)], 'pelo')
    L.mancha([(19, 4), (20, 1), (21, 5)], 'pelo_b'); L.mancha([(16, 12), (22, 10), (20, 14)], 'pelo_b')
    L.mancha([(11, 15), (15, 13), (16, 17)], 'pelo_s')
    return L.img


def grande(img, z):
    return img.resize((img.width * z, img.height * z), Image.NEAREST)


def hoja(vistas, z=6):
    f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
    p = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
    cw, ch = W * z, H * z
    h = Image.new('RGBA', (190 + 3 * (cw + 24) + 150, 64 + 3 * (ch + 36)), (233, 244, 226, 255))
    d = ImageDraw.Draw(h)
    d.text((18, 16), 'Goku niño con cola y bastón · muestra (44 × 50 píxeles, vista 6 veces más grande)', font=f, fill=(40, 40, 40))
    for i, (nombre, fn) in enumerate(vistas.items()):
        y = 64 + i * (ch + 36)
        d.text((18, y + ch // 2 - 12), nombre, font=f, fill=(40, 40, 40))
        for j, (paso, txt) in enumerate(((0, 'quieto'), (1, 'paso 1'), (2, 'paso 2'))):
            x = 190 + j * (cw + 24)
            d.rectangle([x - 4, y - 4, x + cw + 4, y + ch + 4], fill=(214, 232, 204))
            h.alpha_composite(grande(fn(paso), z), (x, y))
            d.text((x, y + ch + 8), txt, font=p, fill=(70, 70, 70))
        xr = 190 + 3 * (cw + 24) + 30
        h.alpha_composite(grande(fn(0), 2), (xr, y + ch // 2 - H))
        if i == 0:
            d.text((xr - 14, y - 4), 'tamaño en el', font=p, fill=(70, 70, 70)); d.text((xr - 14, y + 14), 'teléfono', font=p, fill=(70, 70, 70))
    return h


def gif(vistas, z=5):
    cuadros = []
    for nombre in ('De lado', 'De frente', 'De espaldas'):
        for _ in range(4):
            for paso in (1, 0, 2, 0):
                fondo = Image.new('RGBA', (W * z + 40, H * z + 20), (120, 194, 90, 255))
                ImageDraw.Draw(fondo).ellipse([fondo.width // 2 - 60, H * z - 6, fondo.width // 2 + 60, H * z + 14], fill=(86, 150, 64, 255))
                fondo.alpha_composite(grande(vistas[nombre](paso), z), (20, 4))
                cuadros.append(fondo.convert('P', palette=Image.ADAPTIVE))
    cuadros[0].save(AQUI / 'goku-nino-caminando.gif', save_all=True, append_images=cuadros[1:], duration=150, loop=0, disposal=2)


if __name__ == '__main__':
    vistas = {'De lado': de_lado, 'De frente': de_frente, 'De espaldas': de_espaldas}
    hoja(vistas).save(AQUI / 'goku-nino-muestra.png')
    gif(vistas)
    for nombre, fn in vistas.items():
        for paso in (0, 1, 2):
            fn(paso).save(AQUI / f"goku-nino-{nombre.split()[-1].lower()}-{paso}.png")
    print('listo')
