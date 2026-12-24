#!/usr/bin/env python3
"""Mockup: type tags on the Pokedex entry page, over real screenshots.
Nothing here is used by the ROM build."""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'v1'))
from build import tag, TYPES, rgb
from PIL import Image
SCX = 5  # the Pokedex scrolls the background 5 px
CASES = [('BLASTOISE_c', ['WATER']), ('GYARADOS_c', ['WATER', 'FLYING']), ('MAGNETON_c', ['ELECTRIC', 'STEEL']), ('GYARADOS_s', None)]
z = 3
for label, row in (('A_above_name', 2), ('B_top', 1)):
    W = Image.new('RGB', (4*(160*z + 12) + 12, 144*z + 24), (70, 70, 80))
    for i, (f, t) in enumerate(CASES):
        im = Image.open(f'{HERE}/screens/{f}.png').convert('RGB')
        if t:
            pal = [(0, 0, 0), rgb(TYPES[t[0]][1]), rgb(TYPES[t[-1]][1]), (0, 0, 0)]  # black page: corners are black
            for y, r in enumerate(tag(t, 16)):
                for x, v in enumerate(r): im.putpixel((9*8 - SCX + x, row*8 + y), pal[v])
        im.save(f'{HERE}/{label}_{f}.png'); W.paste(im.resize((160*z, 144*z), 0), (12 + i*(160*z + 12), 12))
    W.save(f'{HERE}/mockup_{label}.png')
