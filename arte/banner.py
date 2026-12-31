"""Banner pixel art do README. Uso: python3 banner.py  (precisa só do Pillow)"""
import math, os, random
from PIL import Image

W, H, ESCALA, FRAMES, MS = 256, 104, 5, 48, 100
AQUI = os.path.dirname(os.path.abspath(__file__))
HORIZ = 63      # linha do mar
CALCADA = 73    # onde começa o calçadão

def c(h): return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
NOITE, UVA, ROXO, ROSA = c('0D0221'), c('2A0A4F'), c('6B2D8B'), c('BC4B9B')
QUENTE, PESSEGO, CREME, TURQ = c('FF6E9C'), c('FFB07C'), c('FFF1D0'), c('00F5D4')
MAR, BRANCO, LILAS = c('1C6E9A'), c('FFFFFF'), c('E9B8F2')

BAYER = [[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]
def degrade(stops, t, x, y):
    """Escolhe uma cor da lista com pontilhado, sem criar cores novas."""
    t = min(max(t, 0), .9999) * (len(stops) - 1)
    i = int(t)
    return stops[i + ((t - i) > (BAYER[y % 4][x % 4] + .5) / 16)]

# ---------- letras desenhadas à mão ----------
LH, S, T = 22, 5, 4
def letra(ch):
    w = {'I': 7, 'M': 24, 'L': 16, 'E': 16}.get(ch, 18)
    g = [[0] * w for _ in range(LH)]
    def r(x0, y0, x1, y1, v=1):
        for y in range(max(y0, 0), min(y1, LH)):
            for x in range(max(x0, 0), min(x1, w)): g[y][x] = v
    def canto(qual, n=4):
        for j in range(n):
            corte = [4, 2, 1, 1][j] if n == 4 else n - j
            y = j if 'T' in qual else LH - 1 - j
            for k in range(corte): g[y][k if 'L' in qual else w - 1 - k] = 0
    D = w - S                                   # haste da direita
    if ch in 'GC':
        r(0, 0, w, LH); r(S, T, w, LH - T, 0); r(D, T, w, 7)
        if ch == 'G': r(D, 11, w, LH); r(10, 11, w, 15)
        else: r(D, 15, w, LH)
        for q in ('TL', 'TR', 'BL', 'BR'): canto(q)
    elif ch == 'U':
        r(0, 0, w, LH); r(S, 0, D, LH - T, 0); canto('BL'); canto('BR')
    elif ch == 'I': r(0, 0, w, LH)
    elif ch == 'L': r(0, 0, S, LH); r(0, LH - T, w, LH)
    elif ch == 'H': r(0, 0, S, LH); r(D, 0, w, LH); r(0, 9, w, 13)
    elif ch == 'E':
        r(0, 0, S, LH); r(0, 0, w, T); r(0, 9, w - 3, 13); r(0, LH - T, w, LH)
    elif ch == 'R':
        r(0, 0, w - 1, 13); r(S, T, D - 1, 9, 0); r(0, 13, S, LH)
        for y, k in ((0, 3), (1, 1), (11, 1), (12, 3)): r(w - 1 - k, y, w, y + 1, 0)
        for y in range(13, LH): r(7 + (y - 13) * 2 // 3, y, 13 + (y - 13) * 2 // 3, y + 1)
    elif ch == 'M':
        r(0, 0, S, LH); r(D, 0, w, LH)
        for y in range(0, 14):
            d = y * 2 // 3
            r(d, y, d + 6, y + 1); r(w - 6 - d, y, w - d, y + 1)
        r(0, 14, S, LH); r(D, 14, w, LH)
    elif ch == 'A':
        for y in range(LH):                     # topo em bico, para não virar R
            a = max(0, 6 - y * 6 // 11)
            r(a, y, a + S + 1, y + 1); r(w - a - S - 1, y, w - a, y + 1)
        r(6, 0, 12, 3); r(3, 13, w - 3, 17)
    elif ch == 'S':
        r(0, 0, w, LH); r(S, T, w, 9, 0); r(D, T, w, 6)
        r(0, 13, D, LH - T, 0); r(0, 16, S, LH - T)
        for q in ('TL', 'TR', 'BL', 'BR'): canto(q)
        g[12][0] = g[12][1] = g[9][16] = g[9][17] = 0
    return g, w

def palavra(txt, x, y):
    """Devolve {(x, y): linha da letra}, já inclinado."""
    px = {}
    for ch in txt:
        g, w = letra(ch)
        for j in range(LH):
            for i in range(w):
                if g[j][i]: px[(x + i + (LH - 1 - j) // 4, y + j)] = j
        x += w + 3
    return px

NOME = {**palavra('GUILHERME', 37, 8), **palavra('CHAGAS', 92, 35)}
CROMO_CIMA = [MAR, TURQ, BRANCO, BRANCO]
CROMO_BAIXO = [ROXO, ROSA, QUENTE, PESSEGO, CREME]

def desenha_nome(p, f):
    def viz(px, ds): return {(x + a, y + b) for x, y in px for a, b in ds}
    sombra = viz(NOME, [(k, k) for k in range(1, 3)])
    borda = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1)]
    for q in viz(sombra | set(NOME), borda): p(*q, NOITE)
    for x, y in sombra:                         # volume só por fora: miolo fica escuro e legível
        dentro = any((x + k, y) in NOME for k in range(1, 13)) or any((x, y + k) in NOME for k in range(1, 8))
        p(x, y, NOITE if dentro else ROSA)
    for q in viz(NOME, [(1, 0), (0, 1), (-1, 0), (0, -1)]): p(*q, NOITE)
    brilho = -40 + f * 12                       # passa uma vez por ciclo
    for (x, y), j in NOME.items():
        if j < 11: cor = degrade(CROMO_CIMA, j / 10, x, y)
        elif j == 11: cor = UVA
        else: cor = degrade(CROMO_BAIXO, (j - 12) / 9, x, y)
        if (x, y - 1) not in NOME: cor = BRANCO
        if 0 <= x + y // 2 - brilho < 9 and j != 11: cor = BRANCO
        p(x, y, cor)

# ---------- cenário ----------
random.seed(1984)
ESTRELAS = [(random.randrange(W), random.randrange(34), random.randrange(FRAMES), random.random()) for _ in range(60)]

def morros(x):
    def m(cx, larg, alt, pot): 
        d = abs(x - cx) / larg
        return alt * (1 - d ** pot) if d < 1 else 0
    tras = max(m(8, 60, 15, 1.6), m(92, 46, 6, 1.7), m(134, 40, 8, 1.7), m(180, 44, 10, 1.6), m(250, 52, 17, 1.7))
    frente = max(m(47, 11, 21, 2.6), m(24, 24, 9, 2), m(58, 16, 5, 2), m(222, 34, 9, 2))
    return int(tras), int(frente)

def coqueiro(p, base, topo, f, fase, esc):
    bx, by = base; tx, ty = topo
    bal = math.sin(2 * math.pi * (f / FRAMES + fase))
    tx += round(bal * .8)
    for y in range(ty, by):
        t = (y - ty) / (by - ty)
        x = round(tx + (bx - tx) * t ** 1.8)
        larg = 2 + (t > .55) + (t > .93)
        for i in range(larg): p(x + i, y, NOITE)
        if y % 4 == 0: p(x + larg - 1, y, ROSA)
    nervuras = []
    for ang, comp in ((-172, 25), (-150, 23), (-118, 17), (-72, 16), (-35, 23), (-8, 25), (18, 17), (162, 17)):
        a = math.radians(ang); comp *= esc; ant = None
        for k in range(41):
            t = k / 40
            x = round(tx + 1 + math.cos(a) * comp * t + bal * t)
            y = round(ty + math.sin(a) * comp * .75 * t + 13 * esc * t * t)
            if x == ant: continue
            ant = x
            folha = round(6 * esc * math.sin(math.pi * min(t * .8 + .12, 1)))
            for d in range(folha + 1):
                if d < 2 or (x + d // 2) % 3: p(x, y + d, NOITE)
            nervuras.append((x, y, ROXO if t < .25 else ROSA))
    for n in nervuras: p(*n)
    for a, b in ((-1, 2), (2, 2), (0, 3), (1, 4)): p(tx + a, ty + b, PESSEGO)

def quadro(f):
    img = Image.new('RGB', (W, H)); px = img.load()
    def p(x, y, cor):
        if 0 <= x < W and 0 <= y < H: px[x, y] = cor
    for y in range(HORIZ):
        for x in range(W): p(x, y, degrade([NOITE, UVA, ROXO, ROSA, QUENTE], (y / HORIZ) ** 1.15, x, y))
    for x, y, fase, b in ESTRELAS:
        v = math.sin(2 * math.pi * (f + fase) / FRAMES)
        p(x, y, BRANCO if v > .1 else LILAS if v > -.6 else ROXO)
        if b > .9 and v > .5:
            for a, d in ((1, 0), (-1, 0), (0, 1), (0, -1)): p(x + a, y + d, LILAS)
    cx, cy, R = 66, 38, 33                     # sol
    for y in range(cy - R, HORIZ):
        rel = (y - cy + R) / (HORIZ - cy + R)
        if y > 33 and (y - 34) % 5 < 1 + (y - 34) // 10: continue
        for x in range(cx - R, cx + R + 1):
            if (x - cx + .5) ** 2 + (y - cy + .5) ** 2 < R * R:
                p(x, y, degrade([CREME, PESSEGO, QUENTE, ROSA], rel, x, y))
    for x in range(W):                          # morros
        tras, frente = morros(x)
        for k in range(tras): p(x, HORIZ - 1 - k, ROSA if k == tras - 1 else ROXO)
        prox = morros(x + 1)[1] if x < 128 else morros(x - 1)[1]
        for k in range(frente):
            luz = k >= prox - 1 or k == frente - 1
            p(x, HORIZ - 1 - k, QUENTE if luz else UVA)
    for y in range(HORIZ, CALCADA):             # mar
        for x in range(W):
            cor = degrade([ROXO, MAR, MAR], (y - HORIZ) / 9, x, y)
            onda = math.sin(x * (.17 + y * 37 % 11 * .012) + y * y * 1.7 + 2 * math.pi * f / FRAMES * (1 if y % 2 else -1))
            dist = abs(x - cx) / (22 + (y - HORIZ) * 2)
            if dist < 1 and onda > dist * 1.6 - .8: cor = PESSEGO if y % 2 else QUENTE
            elif onda > .93: cor = TURQ
            p(x, y, cor)
    for x in range(W): p(x, CALCADA, TURQ); p(x, CALCADA + 1, NOITE)
    for y in range(CALCADA + 2, H):             # calçadão
        dy = y - HORIZ + 2
        v = 105 / dy + 4 * f / FRAMES            # 2 pares de ondas por ciclo
        for x in range(W):
            u = 2 * math.pi * (x - W / 2 + .5) * .85 / dy
            t, a0, a1 = v % 2, .3 * math.sin(u), 1 + .3 * math.sin(u + 1)
            claro = any(a0 < t + k < a1 for k in (-2, 0, 2))
            longe = 1 - (y - CALCADA) / (H - CALCADA)
            p(x, y, degrade([CREME, LILAS, LILAS, ROSA], longe, x, y) if claro
                 else degrade([NOITE, UVA, UVA], longe, x, y))
    coqueiro(p, (3, 97), (12, 45), f, 0, 1)
    coqueiro(p, (248, 100), (238, 29), f, .3, 1.05)
    desenha_nome(p, f)
    return img

def salvar(quadros, nome, parado):
    """GIF animado + PNG do quadro `parado`, na paleta única do perfil."""
    paleta = Image.new('P', (1, 1))
    cores = [NOITE, UVA, ROXO, ROSA, QUENTE, PESSEGO, CREME, TURQ, MAR, BRANCO, LILAS]
    paleta.putpalette([v for cor in cores for v in cor])
    def grande(q): return q.resize((q.width * ESCALA, q.height * ESCALA), 0)
    grandes = [grande(q.quantize(palette=paleta, dither=0)) for q in quadros]
    grandes[0].save(f'{AQUI}/{nome}.gif', save_all=True, append_images=grandes[1:], duration=MS, loop=0, optimize=False)
    grande(quadros[parado]).save(f'{AQUI}/{nome}.png', optimize=True)

if __name__ == '__main__': salvar([quadro(f) for f in range(FRAMES)], 'banner', 36)
