#!/usr/bin/env python3
"""Génère le logo Lorano (3 virgules qui se superposent, trou au centre) et les icônes du site.

Sorties (racine du dépôt) : favicon.svg, assets/logo-mark.svg, assets/favicon-32.png, apple-touch-icon.png,
icon-192.png, icon-512.png, og-image.png.   Lancer : python3 tools/identite/logo.py
Palette (rôles fixes) : fond #051236 · texte #EAF1F9 · bouton #FFFFFF · accent 1 #7FA6D6 · accent 2 #12305E
"""
import os, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import geometrie as g

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
NIGHT, ICE, MIST, INK = '#051236', '#EAF1F9', '#7FA6D6', '#12305E'
HOLE = 6.8   # rayon du trou central (viewBox 100)
PARAMS = dict(rh=7.0, h=15.0, sweep=115, rt=46.0)


def mark_body(fill, uid='lm'):
    paths = ''
    for k in range(3):
        d, hx, hy, hw = g.tail(-90 + k * 120, **PARAMS)
        paths += f'<path d="{d}"/><circle cx="{hx:.2f}" cy="{hy:.2f}" r="{hw}"/>'
    return (f'<mask id="{uid}"><rect width="100" height="100" fill="#fff"/><circle cx="50" cy="50" r="{HOLE}" fill="#000"/></mask>'
            f'<g fill="{fill}" mask="url(#{uid})">{paths}</g>')


def svg(fill=ICE, bg=None, size=None, pad=0, radius=0):
    """Logo seul (bg=None) ou sur carré de couleur."""
    s = f' width="{size}" height="{size}"' if size else ''
    vb = f'{-pad} {-pad} {100 + 2 * pad} {100 + 2 * pad}'
    back = f'<rect x="{-pad}" y="{-pad}" width="{100 + 2 * pad}" height="{100 + 2 * pad}" rx="{radius}" fill="{bg}"/>' if bg else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{s}>{back}{mark_body(fill)}</svg>'


def raster(html, out, w, h):
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();
const p=await (await b.newContext({{viewport:{{width:{w},height:{h}}},deviceScaleFactor:1}})).newPage();
await p.goto('file://{html}');await p.waitForTimeout(400);await p.screenshot({{path:'{out}'}});await b.close()}})();"""
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False) as f:
        f.write(js)
    subprocess.run(['node', f.name], check=True, env={**os.environ, 'NODE_PATH': subprocess.check_output(['npm', 'root', '-g']).decode().strip()})
    os.unlink(f.name)


def icon_png(out, px, pad_ratio=0.16):
    pad = 100 * pad_ratio
    s = svg(ICE, NIGHT, px, pad=-0 + pad)  # fond plein
    # viewBox élargi : le fond couvre tout le carré
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False) as f:
        f.write(f'<body style="margin:0;background:{NIGHT}">{s}</body>')
    raster(f.name, out, px, px)
    os.unlink(f.name)


def main():
    w = lambda p, t: open(os.path.join(ROOT, p), 'w', encoding='utf-8').write(t)
    # favicon : coins arrondis, marque blanche sur nuit
    w('favicon.svg', svg('#FFFFFF', NIGHT, None, pad=14, radius=22))
    w('assets/logo-mark.svg', svg('#FFFFFF'))
    icon_png(os.path.join(ROOT, 'assets/favicon-32.png'), 32, 0.10)
    icon_png(os.path.join(ROOT, 'assets/apple-touch-icon.png'), 180, 0.16)
    icon_png(os.path.join(ROOT, 'assets/icon-192.png'), 192, 0.16)
    icon_png(os.path.join(ROOT, 'assets/icon-512.png'), 512, 0.16)
    # image de partage 1200x630
    font = os.path.join(ROOT, 'assets/fonts/plus-jakarta-sans-400-800-latin.woff2')
    big = svg(ICE, None, 720)
    html = f'''<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:PJS;src:url(file://{font}) format("woff2");font-weight:400 800}}
body{{margin:0;width:1200px;height:630px;background:radial-gradient(900px 520px at 78% 108%,{INK} 0%,{NIGHT} 70%);font-family:PJS,sans-serif;color:{ICE};position:relative;overflow:hidden}}
.big{{position:absolute;right:-170px;top:-45px;opacity:.12}}
.logo{{position:absolute;left:84px;top:78px;display:flex;align-items:center;gap:20px}}.logo svg{{width:74px;height:74px}}
.logo b{{font-size:60px;font-weight:800;letter-spacing:-.04em}}
h1{{position:absolute;left:84px;top:230px;margin:0;font-size:76px;line-height:1.03;letter-spacing:-.04em;font-weight:800;width:800px}}
h1 em{{font-style:normal;color:{MIST}}}
p{{position:absolute;left:84px;bottom:70px;margin:0;font-size:30px;color:#b9c9de}}
.tag{{position:absolute;right:84px;bottom:66px;background:#fff;color:{NIGHT};font-weight:800;font-size:26px;padding:16px 28px;border-radius:12px}}
</style><div class="big">{big}</div>
<div class="logo">{svg(ICE, None, 74)}<b>lorano</b></div>
<h1>Votre site enfin à la hauteur de <em>votre entreprise.</em></h1>
<p>Sites vitrines sur mesure · Landes &amp; Aquitaine</p><div class="tag">Devis gratuit →</div>'''
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False) as f:
        f.write(html)
    raster(f.name, os.path.join(ROOT, 'assets/og-image.png'), 1200, 630)
    os.unlink(f.name)
    print('logo + icônes générés')


if __name__ == '__main__':
    main()
