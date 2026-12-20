#!/usr/bin/env python3
"""Draws the type tags (original artwork) and the mockups over real v1.9.0
battle screenshots (battle/*.png). Nothing here is used by the ROM build."""
import os
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))

# type: (3-letter code, RGB555 colour). One black ink for every type.
TYPES = {
 'NORMAL': ('NOR', (21,21,18)), 'FIGHTING': ('FIG', (29,13,10)), 'FLYING': ('FLY', (19,21,31)),
 'POISON': ('PSN', (24,13,26)), 'GROUND': ('GRD', (28,21,10)), 'ROCK': ('RCK', (21,17,8)),
 'BUG': ('BUG', (21,25,4)), 'GHOST': ('GHO', (17,14,25)), 'STEEL': ('STL', (20,23,26)),
 'FIRE': ('FIR', (31,17,5)), 'WATER': ('WAT', (11,19,31)), 'GRASS': ('GRS', (12,25,9)),
 'ELECTRIC': ('ELE', (31,27,4)), 'PSYCHIC': ('PSY', (31,15,20)), 'ICE': ('ICE', (16,28,29)),
 'DRAGON': ('DRG', (17,15,31)), 'DARK': ('DRK', (17,14,12)),
}
F3 = {  # 3x5
 'A':'010 101 111 101 101','B':'110 101 110 101 110','C':'011 100 100 100 011','D':'110 101 101 101 110',
 'E':'111 100 110 100 111','F':'111 100 110 100 100','G':'011 100 101 101 011','H':'101 101 111 101 101',
 'I':'111 010 010 010 111','K':'101 101 110 101 101','L':'100 100 100 100 111','N':'110 101 101 101 101',
 'O':'111 101 101 101 111','P':'110 101 110 100 100','R':'110 101 110 101 101','S':'011 100 010 001 110',
 'T':'111 010 010 010 010','U':'101 101 101 101 111','W':'101 101 111 111 101','Y':'101 101 010 010 010'}
F4 = {  # 4x5
 'A':'0110 1001 1111 1001 1001','B':'1110 1001 1110 1001 1110','C':'0111 1000 1000 1000 0111','D':'1110 1001 1001 1001 1110',
 'E':'1111 1000 1110 1000 1111','F':'1111 1000 1110 1000 1000','G':'0111 1000 1011 1001 0111','H':'1001 1001 1111 1001 1001',
 'I':'0111 0010 0010 0010 0111','K':'1001 1010 1100 1010 1001','L':'1000 1000 1000 1000 1111','N':'1001 1101 1011 1001 1001',
 'O':'0110 1001 1001 1001 0110','P':'1110 1001 1110 1000 1000','R':'1110 1001 1110 1010 1001','S':'0111 1000 0110 0001 1110',
 'T':'1111 0110 0110 0110 0110','U':'1001 1001 1001 1001 0110','W':'1001 1001 1111 1111 1001','Y':'1001 1001 0110 0110 0110'}
F5 = {  # 5x5, two-pixel stems
 'A':'01110 11011 11111 11011 11011','B':'11110 11011 11110 11011 11110','C':'01111 11000 11000 11000 01111','D':'11110 11011 11011 11011 11110',
 'E':'11111 11000 11110 11000 11111','F':'11111 11000 11110 11000 11000','G':'01111 11000 11011 11011 01111','H':'11011 11011 11111 11011 11011',
 'I':'01111 00110 00110 00110 01111','K':'11011 11110 11100 11110 11011','L':'11000 11000 11000 11000 11111','N':'11001 11101 11111 11011 11001',
 'O':'01110 11011 11011 11011 01110','P':'11110 11011 11110 11000 11000','R':'11110 11011 11110 11110 11011','S':'01111 11000 01110 00011 11110',
 'T':'11111 00110 00110 00110 00110','U':'11011 11011 11011 11011 01110','W':'10101 10101 10101 11111 01010','Y':'11011 11011 01110 00110 00110'}
WHITE, BLACK = (31,31,31), (0,0,0)
rgb = lambda c: tuple(v << 3 | v >> 2 for v in c)

def tag(types, half):
    """Colour-index grid (0 white, 1 type 1, 2 type 2, 3 black): 8 rows."""
    types = list(dict.fromkeys(types))
    if len(types) == 1: half = 12  # one type is always 24 px
    w = half * 2
    g = [[0] * w for _ in range(8)]
    for y in range(7):
        for x in range(w):
            g[y][x] = 1 if len(types) == 1 or x < half else 2
    for y, x in ((0, 0), (6, 0), (0, w - 1), (6, w - 1)): g[y][x] = 0
    if len(types) == 1:
        parts = [(F5, 3, 7)]
    else:
        f, step = (F3, 4) if half == 12 else (F4, 5)
        parts = [(f, 1, step), (f, half + 1, step)]
    for t, (f, x0, step) in zip(types, parts):
        for i, ch in enumerate(TYPES[t][0]):
            for y, row in enumerate(f[ch].split()):
                for x, b in enumerate(row):
                    if b == '1': g[y + 1][x0 + i * step + x] = 3
    return g

def image(types, half):
    g = tag(types, half); t = list(dict.fromkeys(types))
    pal = [WHITE, TYPES[t[0]][1], TYPES[t[-1]][1], BLACK]
    im = Image.new('RGB', (len(g[0]), 8))
    for y, r in enumerate(g):
        for x, v in enumerate(r): im.putpixel((x, y), rgb(pal[v]))
    return im

def mock(name, enemy, player, half, shift=False):
    im = Image.open(f'{HERE}/battle/{name}.png').convert('RGB')
    if shift:  # genderless player: level from column 13 to 14, like gendered ones
        im.paste(im.crop((13*8, 64, 16*8, 72)), (14*8, 64)); im.paste(im.getpixel((100, 64)), (13*8, 64, 14*8, 72))
    im.paste(image(enemy, half), (2*8, 8)); im.paste(image(player, half), (10*8, 64))
    return im

CASES = [('single', ['WATER'], ['WATER']), ('dual', ['ROCK','GROUND'], ['WATER','FLYING']),
         ('genderless', ['NORMAL'], ['ELECTRIC','STEEL'])]
def board(half, path):
    z = 4
    W = Image.new('RGB', (3*160*z + 4*16, 144*z + 32), (70,70,80))
    for i, (n, e, p) in enumerate(CASES):
        m = mock(n, e, p, half, shift=half == 16 and n == 'genderless')
        m.save(f'{HERE}/mockup_{half}px_{n}.png')
        W.paste(m.resize((160*z, 144*z), 0), (16 + i*(160*z + 16), 16))
    W.save(f'{HERE}/{path}')

def sheet():
    z = 5; names = list(TYPES); row = 8*z + 12
    W = Image.new('RGB', (900, 40 + row*17), (248,248,248)); d = ImageDraw.Draw(W)
    for x, s in ((10,'type'), (110,'one type, 24 px'), (270,'A: two types, 2 x 12 px'), (430,'B: two types, 2 x 16 px'), (640,'actual size: one / A / B')): d.text((x, 12), s, fill=(0,0,0))
    for i, n in enumerate(names):
        y = 40 + i*row; o = names[(i + 1) % 17]
        d.text((10, y + 12), n, fill=(0,0,0))
        for x, im in ((110, image([n], 12)), (270, image([n, o], 12)), (430, image([n, o], 16))):
            W.paste(im.resize((im.width*z, im.height*z), 0), (x, y))
        for x, im in ((640, image([n], 12)), (690, image([n, o], 12)), (740, image([n, o], 16))): W.paste(im, (x, y + 14))
    W.save(f'{HERE}/tags.png')

def lum(c):
    f = lambda v: v/12.92 if v <= .04045 else ((v + .055)/1.055)**2.4
    r, g, b = (f(v/255) for v in rgb(c)); return .2126*r + .7152*g + .0722*b

if __name__ == '__main__':
    sheet(); board(12, 'mockup_A_12px.png'); board(16, 'mockup_B_16px.png')
    for n, (code, c) in TYPES.items(): print(f'{n:9} {code} contrast with black {(lum(c) + .05)/.05:.1f}:1')
