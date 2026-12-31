"""Ícones das tecnologias em pixel art, com as cores de cada marca. Uso: python3 icones.py"""
import os
from PIL import Image, ImageDraw
from banner import *

TW, TH, L = 42, 50, 28          # placa e área do desenho
BR, PR = BRANCO, c('14121F')

MINI = {'A': '010101111101101', 'C': '011100100100011', 'G': '011100101101011', 'H': '101101111101101', 'I': '11111',
        'J': '001001001101010', 'L': '100100100100111', 'M': '1000111011101011000110001', 'N': '1001110110111001 1001'.replace(' ', ''),
        'O': '010101101101010', 'P': '110101110100100', 'Q': '010101101110011', 'R': '110101110101101', 'S': '011100010001110',
        'T': '111010010010010', 'U': '101101101101111', 'V': '101101101101010', 'X': '101101010101101', 'Y': '101101010010010',
        '3': '110001010001110', '5': '111100110001110', '#': '0101011111010101111101010'}
def mini(txt):
    pts, x = set(), 0
    for ch in txt:
        b = MINI[ch]; w = len(b) // 5
        pts |= {(x + i % w, i // w) for i, v in enumerate(b) if v == '1'}
        x += w + 1
    return pts, x - 1

class Desenho:
    """Camadas de forma + trio de cores (claro, marca, escuro); o sombreado é pontilhado."""
    def __init__(s): s.px = {}
    def pinta(s, fn, tons):
        m = Image.new('1', (L, L)); fn(ImageDraw.Draw(m))
        pts = {(x, y) for x in range(L) for y in range(L) if m.getpixel((x, y))}
        if not pts: return s
        y0, y1 = min(y for _, y in pts), max(y for _, y in pts)
        for x, y in pts:
            s.px[x, y] = tons if not isinstance(tons, list) else degrade(tons, (y - y0) / max(y1 - y0, 1), x, y)
        return s
    def ret(s, tons, *rs): return s.pinta(lambda d: [d.rectangle((a, b, e - 1, f - 1), fill=1) for a, b, e, f in rs], tons)
    def pol(s, tons, *ps): return s.pinta(lambda d: [d.polygon(p, fill=1) for p in ps], tons)
    def eli(s, tons, *es): return s.pinta(lambda d: [d.ellipse(e, fill=1) for e in es], tons)
    def lin(s, tons, larg, *ls): return s.pinta(lambda d: [d.line(l, fill=1, width=larg) for l in ls], tons)
    def apaga(s, *pts):
        for q in pts: s.px.pop(q, None)
        return s

def hexagono(claro, escuro):
    d = Desenho()
    d.pol(claro, [(13, 0), (14, 0), (26, 6), (26, 21), (14, 27), (13, 27), (1, 21), (1, 6)])
    return d.pol(escuro, [(26, 7), (26, 21), (14, 27), (13, 27), (2, 21)])

def i_c():
    d = hexagono([c('8FC1EC'), c('5C8DBC')], [c('2F6DA8'), c('004482')])
    return d.ret(BR, (9, 6, 19, 10), (7, 8, 11, 20), (9, 18, 19, 22), (17, 8, 21, 12), (17, 16, 21, 20))
def i_cs():
    d = hexagono([c('C58BE0'), c('9B4F96')], [c('7D3CA0'), c('5A1C78')])
    d.ret(BR, (6, 7, 13, 10), (4, 9, 7, 19), (6, 18, 13, 21), (12, 9, 14, 11), (12, 17, 14, 19))
    return d.ret(BR, (17, 9, 18, 19), (21, 9, 22, 19), (15, 11, 24, 12), (15, 16, 24, 17))
def i_py():
    az, am = [c('6FB4EA'), c('3776AB'), c('2B5B8C')], [c('FFE873'), c('FFD43B'), c('E8A62A')]
    d = Desenho().ret(az, (8, 0, 20, 13), (1, 7, 20, 13), (1, 7, 7, 20))
    d.ret(am, (8, 15, 20, 28), (8, 15, 27, 21), (21, 8, 27, 21))
    d.apaga(*[(x, 6) for x in range(8, 14)], *[(x, 21) for x in range(14, 20)])
    d.apaga((8, 0), (19, 0), (1, 7), (1, 19), (6, 19), (8, 27), (19, 27), (26, 8), (21, 8), (26, 20), (19, 12), (8, 15))
    return d.ret(BR, (10, 2, 12, 4)).ret(BR, (16, 24, 18, 26))
def i_js():
    d = Desenho().ret([c('FFF27A'), c('F7DF1E'), c('F0B429')], (1, 1, 27, 27))
    d.ret(PR, (10, 11, 13, 23), (6, 22, 12, 25), (5, 19, 8, 23))
    return d.ret(PR, (17, 11, 24, 14), (15, 12, 18, 18), (17, 16, 23, 19), (21, 18, 24, 24), (15, 22, 23, 25))
def escudo(a, b, num):
    d = Desenho().pol(a, [(2, 0), (25, 0), (23, 23), (14, 27), (13, 27), (4, 23)])
    d.pol(b, [(14, 2), (23, 2), (21, 21), (14, 25)])
    if num == 5: d.ret(BR, (7, 5, 21, 8), (7, 5, 10, 14), (7, 11, 20, 14), (17, 11, 20, 20))
    else: d.ret(BR, (7, 5, 21, 8), (17, 5, 20, 20), (9, 11, 20, 14))
    return d.ret(BR, (8, 17, 11, 20), (9, 19, 19, 21), (12, 20, 16, 23))
def i_html(): return escudo([c('F0653A'), c('E34F26'), c('B93A1A')], [c('FF9A5C'), c('F1662A')], 5)
def i_css(): return escudo([c('2F8FE0'), c('1572B6'), c('0E4F85')], [c('5FC3F5'), c('33A9DC')], 3)
def i_mysql():
    az = [c('4FC3D9'), c('00758F'), c('00546B')]
    lar = [c('F29111'), c('F29111'), c('B9640A')]                                   # cilindro de banco de dados
    d = Desenho().eli(lar, (4, 21, 21, 27)).ret(lar, (4, 19, 22, 25)).eli(c('7A3F05'), (4, 19, 21, 24)).eli(lar, (4, 18, 21, 23))
    d.eli(c('FFC766'), (4, 16, 21, 21))
    d.pol(az, [(1, 9), (4, 4), (9, 1), (15, 1), (20, 4), (23, 9), (24, 15), (23, 19), (21, 19), (20, 14), (17, 10), (12, 9), (7, 10), (3, 11), (0, 11)])
    d.pol(az, [(11, 2), (17, 0), (19, 0), (17, 5)]).pol(az, [(9, 9), (13, 9), (11, 15), (9, 14)])
    d.pol(az, [(22, 16), (27, 20), (26, 22), (22, 20), (18, 22), (17, 21), (21, 17)])
    d.pol(c('D8F6F7'), [(2, 10), (7, 8), (12, 7), (16, 8), (11, 9), (6, 10)])
    return d.ret(PR, (5, 6, 7, 8))
def i_linux():
    pr = [c('3A3558'), PR, PR]
    d = Desenho().eli(pr, (4, 9, 23, 26)).eli(pr, (7, 0, 20, 14)).pol(pr, [(6, 12), (1, 20), (3, 21), (8, 17)], [(21, 12), (26, 20), (24, 21), (19, 17)])
    d.eli([BR, c('F4E9F7'), LILAS], (8, 12, 19, 25)).eli(BR, (9, 4, 13, 9), (14, 4, 18, 9)).ret(PR, (11, 6, 13, 8), (14, 6, 16, 8))
    am = [c('FFE066'), c('FCC624'), c('E89A1C')]
    return d.pol(am, [(10, 9), (17, 9), (14, 12), (13, 12)]).eli(am, (3, 23, 12, 27), (15, 23, 24, 27))
def i_git():
    d = Desenho().pol([c('FF8A5C'), c('F05032'), c('C2341A')], [(13, 0), (14, 0), (27, 13), (27, 14), (14, 27), (13, 27), (0, 14), (0, 13)])
    d.lin(BR, 2, (9, 5, 14, 10), (14, 11, 20, 16)).ret(BR, (13, 9, 15, 21))
    return d.eli(BR, (11, 7, 16, 12), (11, 18, 16, 23), (17, 13, 22, 18))

ITENS = [('c', 'C', i_c), ('csharp', 'C#', i_cs), ('python', 'PYTHON', i_py), ('javascript', 'JAVASCRIPT', i_js), ('html5', 'HTML5', i_html),
         ('css3', 'CSS3', i_css), ('mysql', 'MYSQL', i_mysql), ('linux', 'LINUX', i_linux), ('git', 'GIT', i_git)]

def placa(nome, des):
    img = Image.new('RGBA', (TW + 2, TH + 2)); px = img.load()
    def p(x, y, cor): px[x, y] = cor + (255,)
    def dentro(x, y):
        a, b = min(x, TW - 1 - x), min(y, TH - 1 - y)
        return a >= 0 and b >= 0 and a + b >= 2
    for y in range(TH):
        for x in range(TW):
            if dentro(x, y): p(x + 2, y + 2, ROSA); p(x + 1, y + 1, ROSA)
    for y in range(TH):
        for x in range(TW):
            if not dentro(x, y): continue
            borda = not all(dentro(x + a, y + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)))
            if borda: cor = degrade([TURQ, LILAS, QUENTE], y / TH, x, y)
            elif y >= 39: cor = NOITE
            elif y == 38: cor = TURQ
            else:
                cor = degrade([NOITE, UVA, ROXO, ROSA], (y / 38) ** 1.4, x, y)
                if (x - 20.5) ** 2 + (y - 26) ** 2 < 17 ** 2 and not (y > 27 and (y - 28) % 3 == 0): cor = degrade([ROSA, QUENTE], (y - 9) / 28, x, y)
            p(x, y, cor)
    ox, oy = 7, 6
    for x, y in des.px:                         # contorno e volume iguais aos do nome no banner
        for a in (-1, 0, 1, 2):
            for b in (-1, 0, 1, 2):
                X, Y = x + ox + a, y + oy + b
                if 0 < X < TW - 1 and 0 < Y < 38: p(X, Y, NOITE)
    for (x, y), cor in des.px.items():
        topo = (x, y - 1) not in des.px and cor != PR
        p(x + ox, y + oy, tuple((v + 255 * 2) // 3 for v in cor) if topo else cor)
    pts, w = mini(nome)
    for x, y in pts: p((TW - w) // 2 + x, 42 + y, CREME)
    return img

if __name__ == '__main__':
    os.makedirs(f'{AQUI}/icones', exist_ok=True)
    for arq, nome, fn in ITENS:
        i = placa(nome, fn()); i.resize((i.width * 4, i.height * 4), 0).save(f'{AQUI}/icones/{arq}.png', optimize=True)
