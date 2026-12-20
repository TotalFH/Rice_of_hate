#!/usr/bin/env python3
"""Копирует GTK/иконочную тему и переводит её красные/тёплые оттенки в другой оттенок.

  recolor-theme.py SRC_DIR DST_DIR NEW_NAME '#accent'

Все цвета с красным/тёплым тоном (hue ~ 0.85..1.0 и 0..0.1) получают hue акцента,
яркость и насыщенность сохраняются — поэтому тёплые серые становятся холодными
серыми нужного тона, а кровь/красный — тёмным/ярким акцентом. Остальные цвета
(нейтральные, жёлтые предупреждения и т.п.) не трогаются.
Обрабатывает css/rc/svg/xml/theme/gtkrc текстом и png попиксельно.
"""
import colorsys, os, re, shutil, sys
from PIL import Image

src, dst, name, accent = sys.argv[1:5]
ah = colorsys.rgb_to_hls(*(int(accent[i:i+2], 16)/255 for i in (1, 3, 5)))[0]

def warm(h, s): return s > 0.04 and (h >= 0.85 or h <= 0.1)

def map_rgb(r, g, b):
    h, l, s = colorsys.rgb_to_hls(r/255, g/255, b/255)
    if not warm(h, s): return r, g, b
    return tuple(round(c*255) for c in colorsys.hls_to_rgb(ah, l, s))

def hexsub(m):
    t = m.group(1)
    if len(t) in (3, 4): t = ''.join(c*2 for c in t[:3]) + ''.join(c*2 for c in t[3:])
    r, g, b = (int(t[i:i+2], 16) for i in (0, 2, 4))
    out = '#%02x%02x%02x' % map_rgb(r, g, b)
    return out + t[6:] if len(t) == 8 else out

def rgbsub(m):
    f, args = m.group(1), [a.strip() for a in m.group(2).split(',')]
    try: r, g, b = (int(float(a)) for a in args[:3])
    except ValueError: return m.group(0)
    args[:3] = map(str, map_rgb(r, g, b))
    return f'{f}({", ".join(args)})'

HEX = re.compile(r'#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b')
RGB = re.compile(r'\b(rgba?)\(([^)]*)\)')
TEXT = ('.css', '.rc', '.svg', '.xml', '.theme', 'gtkrc', '.scss', '.json')

if os.path.exists(dst): shutil.rmtree(dst)
shutil.copytree(src, dst, symlinks=True)
srcname = os.path.basename(os.path.normpath(src))
n_txt = n_png = 0
for root, _, files in os.walk(dst):
    for f in files:
        p = os.path.join(root, f)
        if os.path.islink(p): continue
        if f.endswith(TEXT):
            s = open(p, encoding='utf-8', errors='surrogateescape').read()
            s2 = RGB.sub(rgbsub, HEX.sub(hexsub, s))
            if f == 'index.theme': s2 = s2.replace(srcname, name)
            if s2 != s:
                open(p, 'w', encoding='utf-8', errors='surrogateescape').write(s2); n_txt += 1
        elif f.endswith('.png'):
            im = Image.open(p); mode = im.mode
            im = im.convert('RGBA'); px = im.load(); ch = False
            for y in range(im.height):
                for x in range(im.width):
                    r, g, b, a = px[x, y]
                    if a:
                        nr = map_rgb(r, g, b)
                        if nr != (r, g, b): px[x, y] = (*nr, a); ch = True
            if ch: im.save(p); n_png += 1
        elif f == 'icon-theme.cache':
            os.remove(p)
print(f'{name}: текстовых файлов {n_txt}, png {n_png}')
