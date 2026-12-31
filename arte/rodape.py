"""Rodapé do README: a mesma praia do banner, já de noite. Uso: python3 rodape.py"""
import math, random
from PIL import Image, ImageDraw, ImageFont
from banner import *

H, HORIZ, CALCADA = 60, 34, 41
FRASE, TAM = 'なるようになるさ', 17
FONTE = '/usr/share/fonts/google-noto-sans-cjk-vf-fonts/NotoSansCJK-VF.ttc'

def letreiro():
    fonte = ImageFont.truetype(FONTE, TAM, index=0); fonte.set_variation_by_axes([560])
    pts, x = set(), 0
    for ch in FRASE:
        m = Image.new('L', (TAM + 4, TAM + 10)); ImageDraw.Draw(m).text((1, 0), ch, 255, font=fonte)
        pts |= {(x + i, j) for i in range(m.width) for j in range(m.height) if m.getpixel((i, j)) > 118}
        x += TAM + 2
    x0, x1, y0 = min(p[0] for p in pts), max(p[0] for p in pts), min(p[1] for p in pts)
    return {(a - x0 + (W - x1 + x0) // 2, b - y0 + 9) for a, b in pts}

NEON = letreiro()
HALO = {}
for a, b in NEON:
    for i in range(-4, 5):
        for j in range(-4, 5):
            d = math.hypot(i, j)
            if d <= 4.2: HALO[a + i, b + j] = min(d, HALO.get((a + i, b + j), 9))
X0, X1 = min(a for a, _ in NEON), max(a for a, _ in NEON)
random.seed(98)
CEU = [(random.randrange(W), random.randrange(28), random.randrange(FRAMES)) for _ in range(46)]

def quadro(f):
    img = Image.new('RGB', (W, H)); px = img.load()
    aceso = f not in (30, 32)                   # uma falhada curta do neon por ciclo
    def p(x, y, cor):
        if 0 <= x < W and 0 <= y < H: px[x, y] = cor
    for y in range(HORIZ):
        for x in range(W): p(x, y, degrade([NOITE, NOITE, UVA, ROXO], (y / HORIZ) ** 1.3, x, y))
    for x, y, fase in CEU:
        v = math.sin(2 * math.pi * (f + fase) / FRAMES)
        p(x, y, BRANCO if v > .3 else LILAS if v > -.5 else ROXO)
    for x in range(W):                          # morros ao longe
        a = max(0, *(h * (1 - (abs(x - c0) / l) ** e) for c0, l, h, e in
                     ((14, 40, 11, 1.8), (62, 11, 15, 2.6), (80, 30, 5, 2), (206, 34, 8, 1.8), (246, 34, 14, 1.8))))
        for k in range(int(a)): p(x, HORIZ - 1 - k, ROXO if k == int(a) - 1 else NOITE)
    def reflexo(x, y, folga):
        meio = abs(x - W / 2) / ((X1 - X0) / 2 + folga)
        return aceso and meio < 1 and math.sin(x * .41 + y * 2.3 + 2 * math.pi * f / FRAMES * (1 if y % 2 else -1)) > .15 + meio * .6
    for y in range(HORIZ, CALCADA):
        for x in range(W):
            cor = degrade([UVA, MAR], (y - HORIZ) / 8, x, y)
            if reflexo(x, y, 6): cor = ROSA if y % 2 else QUENTE
            elif math.sin(x * (.17 + y * 37 % 11 * .012) + y * y * 1.7 + 2 * math.pi * f / FRAMES * (1 if y % 2 else -1)) > .95: cor = TURQ
            p(x, y, cor)
    for x in range(W): p(x, CALCADA, TURQ); p(x, CALCADA + 1, NOITE)
    for y in range(CALCADA + 2, H):
        dy = y - HORIZ + 2
        v = 70 / dy + 2 * f / FRAMES
        for x in range(W):
            u = 2 * math.pi * (x - W / 2 + .5) * .6 / dy
            t, a0, a1 = v % 2, .3 * math.sin(u), 1 + .3 * math.sin(u + 1)
            claro = any(a0 < t + k < a1 for k in (-2, 0, 2))
            perto = (y - CALCADA) / (H - CALCADA)
            luz = max(0, 1 - abs(x - W / 2) / 105) if aceso else .1
            p(x, y, degrade([ROXO, ROSA, LILAS], luz * (1.1 - perto * .5), x, y) if claro else degrade([NOITE, UVA], .6 - perto, x, y))
    if aceso:
        for (x, y), d in HALO.items():
            if (4.6 - d) / 4.6 > (BAYER[y % 4][x % 4] + .5) / 16 and y < HORIZ: p(x, y, ROXO if d > 2 else ROSA)
    for x, y in NEON:
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                if (x + i, y + j) not in NEON: p(x + i, y + j, NOITE)
    for x, y in NEON:
        p(x, y, (BRANCO if (x, y - 1) not in NEON else QUENTE if (x, y + 1) not in NEON else CREME) if aceso else ROXO)
    return img

if __name__ == '__main__': salvar([quadro(f) for f in range(FRAMES)], 'rodape', 0)
