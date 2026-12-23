"""Draw one still near the end of every scene, plus a contact sheet, to check a page before rendering.

  python3 social/video/stills.py PAGE OUTDIR     (reads the page's TIMING; run time_to_voice.py first)
"""
import json, os, re, sys
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

page, out = sys.argv[1], sys.argv[2]
timing = json.loads(re.search(r'window\.TIMING = (\{.*?\});</script>', open(page, encoding='utf-8').read(), re.S).group(1))
os.makedirs(out, exist_ok=True)
render.stills(page, out, [round(b - 0.5, 2) for a, b in timing['scenes']])
files = sorted((f for f in os.listdir(out) if f != 'sheet.jpg'), key=lambda f: [float(x) for x in re.findall(r'\d+(?:\.\d+)?', f)])
ims = [Image.open(os.path.join(out, f)).convert('RGB').resize((432, 768)) for f in files]
sheet = Image.new('RGB', (432 * len(ims), 768), 'white')
for i, im in enumerate(ims):
    sheet.paste(im, (432 * i, 0))
sheet.save(os.path.join(out, 'sheet.jpg'), quality=88)
print(files)
