#!/usr/bin/env python3
"""Génère la virgule seule (celle du logo) pour le décor du hero : assets/comma.svg (nette + halo)
et assets/comma-soft.svg (floue, pour la profondeur). Lancer : python3 tools/identite/virgule.py
Affiche aussi le rapport largeur/hauteur et la position de la tête (pour le CSS : aspect-ratio, transform-origin)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geometrie as g
from logo import PARAMS, ROOT

PAD = 13          # marge pour que le halo ne soit pas coupé
d, hx, hy, hw = g.tail(-90, **PARAMS)
nums = [float(v) for v in d.replace('M', ' ').replace('L', ' ').replace('Z', ' ').split()]
xs, ys = nums[0::2], nums[1::2]
x0, x1 = min(xs + [hx - hw]) - PAD, max(xs + [hx + hw]) + PAD
y0, y1 = min(ys + [hy - hw]) - PAD, max(ys + [hy + hw]) + PAD
W, H = x1 - x0, y1 - y0
tx, ty = (hx - x0) / W * 100, (hy - y0) / H * 100   # tête, en % de la boîte


def svg(soft):
    shape = f'<path id="c" d="{d}"/><circle id="h" cx="{hx:.2f}" cy="{hy:.2f}" r="{hw}"/>'
    grad = (f'<linearGradient id="f" gradientUnits="userSpaceOnUse" x1="{hx:.1f}" y1="{hy:.1f}" x2="{xs[len(xs)//2]:.1f}" y2="{ys[len(ys)//2]:.1f}">'
            '<stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#7FA6D6"/></linearGradient>')
    blur = lambda n, s: f'<filter id="{n}" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="{s}"/></filter>'
    if soft:
        body = f'<g filter="url(#b)" fill="url(#f)" opacity=".8">{shape}</g>'
        defs = grad + blur('b', 2.6)
    else:
        body = (f'<g filter="url(#b)" fill="#7FA6D6" opacity=".55">{shape}</g>'
                f'<g fill="url(#f)">{shape}</g>')
        defs = grad + blur('b', 3.2)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.2f} {y0:.2f} {W:.2f} {H:.2f}">'
            f'<defs>{defs}</defs>{body}</svg>')


for name, soft in (('comma.svg', False), ('comma-soft.svg', True)):
    open(os.path.join(ROOT, 'assets', name), 'w', encoding='utf-8').write(svg(soft))
print(f'aspect-ratio: {W:.2f} / {H:.2f}   tête: {tx:.1f}% {ty:.1f}%')
