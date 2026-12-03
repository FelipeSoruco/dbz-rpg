"""Muestra de Goku en pixel art (16x24): de frente, de espaldas y de lado, caminando.
Genera una hoja de muestra (PNG) y una animación (GIF) en esta carpeta."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

AQUI = Path(__file__).parent
PALETA = {
    '.': None, 'K': (10, 6, 14), 'H': (48, 50, 70), 'h': (104, 110, 146),
    'S': (246, 201, 160), 's': (214, 156, 118), 'W': (255, 255, 255), 'E': (20, 20, 30),
    'M': (150, 60, 50), 'O': (245, 124, 0), 'o': (196, 90, 0), 'B': (30, 79, 216), 'b': (19, 51, 143),
}

CABEZA_FRENTE = [
    "...K...K...K....",
    "..KhK.KhK.KhK...",
    "K.KHHKKHHKKHHK.K",
    "KKHHHHHHHHHHHHKK",
    "KhHHHHHHHhHHHHhK",
    ".KHHhHHHHHHHHHK.",
    "KHHHHHHHHHHHHHHK",
    ".KHHHSHHHSHHHHK.",
    "..KHSSSHSSSSHK..",
    "..KSSWESSEWSSK..",
    "..KSSWESSEWSSK..",
    "..KsSSSSSSSSsK..",
    "...KSSSMMSSSK...",
    "....KKSSSSKK....",
]
CUERPO_FRENTE = [
    "...KOOBBBBOOK...",
    "..KOOOOBBOOOOK..",
    ".KOKOOOOOOOOKOK.",
    ".KSKoOOOOOOoKSK.",
    ".KKKBBBBBBBBKKK.",
    "...KOOOOOOOOK...",
]
CABEZA_ESPALDA = CABEZA_FRENTE[:7] + [
    ".KHHHHHHHHHHHHK.",
    "..KHHHhHHHHHHK..",
    "..KHHHHHHHhHHK..",
    "..KHHhHHHHHHHK..",
    "..KSHHHHHHHHSK..",
    "...KsSSSSSSsK...",
    "....KKSSSSKK....",
]
CUERPO_ESPALDA = [
    "...KOOOOOOOOK...",
    "..KOOOWWWWOOOK..",
    ".KOKOOWKKWOOKOK.",
    ".KSKoOWWWWOoKSK.",
    ".KKKBBBBBBBBKKK.",
    "...KOOOOOOOOK...",
]
PIERNAS_FRENTE = {
    'quieto': ["...KOOOKKOOOK...", "...KOOK..KOOK...", "...KBBK..KBBK...", "...KKKK..KKKK..."],
    'paso1':  ["...KOOOKKOOOK...", "...KBBK..KOOK...", "...KKKK..KBBK...", "..........KKKK.."[:16].replace('..........KKKK..', '.........KKKK...')],
    'paso2':  ["...KOOOKKOOOK...", "...KOOK..KBBK...", "...KBBK..KKKK...", "...KKKK........."],
}
LADO = [
    "......K..K......",
    "..K..KhKKhK.....",
    "KKhK.KHHHHHK.K..",
    ".KHHKHHHHhHHKhK.",
    "KhHHHHHHHHHHHHK.",
    ".KKHHhHHHHHHHK..",
    "KhHHHHHHHHHHHHK.",
    "..KHHHHHHHSHHK..",
    "..KHHHHHSSSSHK..",
    "..KHHHHSSSWEK...",
    "...KHHSSSSWEK...",
    "...KHsSSSSSSSK..",
    "....KsSSSSMSK...",
    ".....KSSSSKK....",
    "....KOOBBOK.....",
    "...KOOOOBBOK....",
    "...KOOKOOOOK....",
    "...KOOKOOOoK....",
    "...KBKSKBBBK....",
    "....KOOOOOK.....",
]
PIERNAS_LADO = {
    'quieto': ["....KOOKOOK.....", "....KOOKOOK.....", "...KBBKKBBBK....", "...KKKKKKKKKK..."],
    'paso1':  ["...KOOKKOOK.....", "..KOOK..KOOK....", ".KBBK....KBBBK..", ".KKKK....KKKKK.."],
    'paso2':  ["....KOOKOOK.....", "...KOOK.KOOK....", "..KBBK...KBBBK..", "..KKKK...KKKKK.."],
}

def cuadro(filas):
    for i, f in enumerate(filas):
        assert len(f) == 16, (i, f, len(f))
    img = Image.new('RGBA', (16, len(filas)), (0, 0, 0, 0))
    for y, f in enumerate(filas):
        for x, c in enumerate(f):
            if PALETA[c]:
                img.putpixel((x, y), PALETA[c] + (255,))
    return img

def cuadros():
    frente = {k: cuadro(CABEZA_FRENTE + CUERPO_FRENTE + v) for k, v in PIERNAS_FRENTE.items()}
    espalda = {k: cuadro(CABEZA_ESPALDA + CUERPO_ESPALDA + v) for k, v in PIERNAS_FRENTE.items()}
    lado = {k: cuadro(LADO + v) for k, v in PIERNAS_LADO.items()}
    return {'De frente': frente, 'De espaldas': espalda, 'De lado': lado}

def grande(img, z):
    return img.resize((img.width * z, img.height * z), Image.NEAREST)

def hoja(todos, z=8):
    fuente = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22)
    chica = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
    cw, ch = 16 * z, 24 * z
    ancho, alto = 220 + 3 * (cw + 40) + 260, 70 + 3 * (ch + 50)
    h = Image.new('RGBA', (ancho, alto), (233, 244, 226, 255))
    d = ImageDraw.Draw(h)
    d.text((20, 18), 'Goku en pixel art · muestra (16 × 24 píxeles, vista 8 veces más grande)', font=fuente, fill=(40, 40, 40))
    for i, (nombre, fr) in enumerate(todos.items()):
        y = 70 + i * (ch + 50)
        d.text((20, y + ch // 2 - 12), nombre, font=fuente, fill=(40, 40, 40))
        for j, k in enumerate(['quieto', 'paso1', 'paso2']):
            x = 220 + j * (cw + 40)
            d.rectangle([x - 6, y - 6, x + cw + 6, y + ch + 6], fill=(214, 232, 204))
            h.alpha_composite(grande(fr[k], z), (x, y))
            d.text((x, y + ch + 10), {'quieto': 'quieto', 'paso1': 'paso 1', 'paso2': 'paso 2'}[k], font=chica, fill=(70, 70, 70))
        # tamaño real en el juego (x3)
        xr = 220 + 3 * (cw + 40) + 40
        h.alpha_composite(grande(fr['quieto'], 3), (xr, y + ch // 2 - 36))
        if i == 0:
            d.text((xr - 10, y - 4), 'tamaño en el', font=chica, fill=(70, 70, 70))
            d.text((xr - 10, y + 14), 'teléfono', font=chica, fill=(70, 70, 70))
    return h

def gif(todos, z=6):
    # Goku camina hacia la cámara, se aleja y va de lado, sobre pasto
    seq = []
    for nombre, pasos in (('De frente', 4), ('De lado', 4), ('De espaldas', 4)):
        fr = todos[nombre]
        orden = ['paso1', 'quieto', 'paso2', 'quieto'] if nombre != 'De lado' else ['paso1', 'quieto', 'paso2', 'quieto']
        for _ in range(pasos):
            seq += [fr[k] for k in orden]
    cuadros_gif = []
    for i, f in enumerate(seq):
        fondo = Image.new('RGBA', (16 * z * 3, 24 * z + 40), (120, 194, 90, 255))
        d = ImageDraw.Draw(fondo)
        d.ellipse([fondo.width // 2 - 42, 24 * z + 4, fondo.width // 2 + 42, 24 * z + 26], fill=(80, 140, 60, 255))
        x = fondo.width // 2 - 8 * z
        if seq is not None and f in [todos['De lado'][k] for k in todos['De lado']]:
            pass
        fondo.alpha_composite(grande(f, z), (x, 12))
        cuadros_gif.append(fondo.convert('P', palette=Image.ADAPTIVE))
    cuadros_gif[0].save(AQUI / 'goku-caminando.gif', save_all=True, append_images=cuadros_gif[1:], duration=160, loop=0, disposal=2)

if __name__ == '__main__':
    t = cuadros()
    hoja(t).save(AQUI / 'goku-pixel-muestra.png')
    gif(t)
    for nombre, fr in t.items():  # cuadros sueltos, tamaño real
        for k, img in fr.items():
            img.save(AQUI / f"goku-{nombre.split()[-1].lower()}-{k}.png")
    print('listo')
