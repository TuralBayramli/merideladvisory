"""Two stills of every shot of a story page, on one small contact sheet (OUTDIR/sheet.jpg), to check before rendering.
  python3 social/video/story/check.py PAGE OUTDIR"""
import sys, os, io
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import render
from playwright.sync_api import sync_playwright
page_path, out = sys.argv[1:3]; os.makedirs(out, exist_ok=True)
with sync_playwright() as p:
    b, page = render.open_page(p, page_path)
    page.on('pageerror', lambda e: print('ERROR', e))
    ts = [0.0]
    for a, z in page.evaluate('SHOTS'): ts += [a + (z - a) * .4, z - .06]
    ts.append(page.evaluate('DURATION') - .1)
    ims = []
    for t in ts:
        page.evaluate(f'seek({t})'); im = Image.open(io.BytesIO(page.screenshot(type='jpeg', quality=90))).resize((432, 768), Image.LANCZOS)
        ImageDraw.Draw(im).text((8, 750), f'{t:.1f}s', fill='#0f0'); ims.append(im)
    b.close()
n = 10                                  # one small sheet is enough to see overlaps
s = Image.new('RGB', (n * 216, -(-len(ims) // n) * 384))
for i, im in enumerate(ims): s.paste(im.resize((216, 384), Image.LANCZOS), (i % n * 216, i // n * 384))
s.save(f'{out}/sheet.jpg', quality=88)
print(len(ims), 'stills')
