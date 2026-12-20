#!/usr/bin/env python3
"""Virgule seule (celle du logo) pour les pétales du hero.
Écrit la constante COMMA (tracé + boîte + position de la tête) dans fx.js, entre les repères
« /*COMMA*/ » et « /*FIN COMMA*/ ». Lancer : python3 tools/identite/virgule.py"""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geometrie as g
from logo import PARAMS, ROOT

PAD = 13          # marge autour de la virgule (pour le halo)
d, hx, hy, hw = g.tail(-90, **PARAMS)
nums = [float(v) for v in d.replace('M', ' ').replace('L', ' ').replace('Z', ' ').split()]
xs, ys = nums[0::2], nums[1::2]
x0, x1 = min(xs + [hx - hw]) - PAD, max(xs + [hx + hw]) + PAD
y0, y1 = min(ys + [hy - hw]) - PAD, max(ys + [hy + hw]) + PAD
mid = len(xs) // 2   # milieu du bord gauche : sert de fin de dégradé
const = (f'const COMMA = {{ d: "{d}", x0: {x0:.2f}, y0: {y0:.2f}, w: {x1 - x0:.2f}, h: {y1 - y0:.2f}, '
         f'hx: {hx:.2f}, hy: {hy:.2f}, hw: {hw}, gx: {xs[mid]:.2f}, gy: {ys[mid]:.2f} }};')
path = os.path.join(ROOT, 'fx.js')
src = open(path, encoding='utf-8').read()
new = re.sub(r'/\*COMMA\*/.*?/\*FIN COMMA\*/', lambda m: f'/*COMMA*/ {const} /*FIN COMMA*/', src, flags=re.S)
if new == src and '/*COMMA*/' not in src:
    sys.exit('repères /*COMMA*/ introuvables dans fx.js')
open(path, 'w', encoding='utf-8').write(new)
print('virgule écrite dans fx.js')
