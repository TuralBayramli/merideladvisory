"""Two drawn shots for the Kodak story: the map (New Mexico to Indiana, dust carried by the wind) and black spots growing on an X-ray film.
python kodak_shots.py map LANG MAP.json OUT.mp4   |   python kodak_shots.py spots CLIP.mp4 OUT.mp4
MAP.json holds svg paths made with d3-geo from the us-atlas package (land, st, nm, ind) and the two points a and b."""
import json, subprocess, sys
from pathlib import Path
import cv2, numpy as np
VID = Path(__file__).resolve().parents[1]; W, H, FPS = 1080, 1920, 30
def enc(out): return subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
if sys.argv[1] == 'map':
    from playwright.sync_api import sync_playwright
    lang, m = sys.argv[2], json.load(open(sys.argv[3])); A, B = np.array(m['a']), np.array(m['b']); L = dict(en=('New Mexico', 'the test', 'Indiana', 'the paper mill'), az=('Nyu-Meksiko', 'sınaq', 'İndiana', 'kağız fabriki'))[lang]
    lab = lambda p, a, b, dy: f'<div style="position:absolute;left:{max(20 - 90, min(p[0] - 250, W - 440))}px;width:500px;top:{p[1]+dy}px;text-align:center;font:400 62px/1.1 Anton;color:#fff;text-shadow:0 3px 14px #000">{a}<div style="font:600 44px/1.1 Barlow;color:#ffc414">{b}</div></div>'
    html = f'''<html><head><style>{(VID/'story/story.css').read_text()} body{{margin:0;background:#0b1526!important}}</style></head><body><svg width="{W}" height="{H}" style="position:absolute;left:0;top:0"><path d="{m['land']}" fill="#24395c" stroke="#5f7ba8" stroke-width="4"/><path d="{m['st']}" fill="none" stroke="#3f5987" stroke-width="2.5"/><path d="{m['nm']}" fill="#7a3b1d"/><path d="{m['ind']}" fill="#6d5a2a"/></svg>{lab(A, L[0], L[1], 60)}{lab(B, L[2], L[3], -200)}</body></html>'''
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport=dict(width=W, height=H)); f = VID / f'story/_map_{lang}.html'; f.write_text(html, encoding='utf-8'); pg.goto(f.as_uri()); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
        base = cv2.imdecode(np.frombuffer(pg.screenshot(), np.uint8), 1).astype(np.float32); f.unlink(); b.close()
    rng = np.random.default_rng(4); n = 900; lag, off, sz = rng.uniform(0, .34, n), rng.normal(0, 1, (n, 2)), rng.uniform(2, 7, n); C = (A + B) / 2 + np.array([-30, -190]); e = enc(sys.argv[4])
    for i in range(int(4.6 * FPS)):
        t = i / FPS; k = min(1, t / 3.0); k = k * k * (3 - 2 * k); glow = np.zeros((H, W), np.float32)
        for j in range(n):
            u = np.clip(k * 1.34 - lag[j], 0, 1)
            if u <= 0: continue
            q = (1 - u) ** 2 * A + 2 * u * (1 - u) * C + u * u * B + off[j] * (8 + 34 * np.sin(np.pi * min(u, .93))) + 7 * np.sin(t * 2 + off[j] * 5); cv2.circle(glow, (int(q[0]), int(q[1])), int(sz[j]), .75, -1, cv2.LINE_AA)
        g = glow * .8 + cv2.GaussianBlur(glow, (0, 0), 14) * 1.5; im = base + g[..., None] * np.float32([60, 170, 255])
        for P, on in ((A, 1), (B, k > .97)):
            if on: r = 14 + 26 * ((t * 1.1) % 1); cv2.circle(im, (int(P[0]), int(P[1])), int(r), (60, 200, 255), 4, cv2.LINE_AA); cv2.circle(im, (int(P[0]), int(P[1])), 12, (255, 255, 255), -1, cv2.LINE_AA)
        e.stdin.write(np.clip(im, 0, 255).astype(np.uint8).tobytes())
else:
    # the X-ray film in the hands of Pexels clip 5453580 (9.5 s), turned flat and upright
    c = cv2.VideoCapture(sys.argv[2]); c.set(0, 9500); _, im = c.read(); Q = np.float32([[1055, 572], [1632, 510], [1490, 782], [912, 865]]); Z = np.float32([[W + 20, -20], [W + 20, H + 20], [-20, H + 20], [-20, -20]])
    im = cv2.warpPerspective(im, cv2.getPerspectiveTransform(Q, Z), (W, H), flags=cv2.INTER_CUBIC); im = 255 * np.clip(cv2.GaussianBlur(im, (0, 0), 1.2).astype(np.float32) / 255 * 1.35, 0, 1) ** .62
    rng = np.random.default_rng(2); n = 170; P = rng.uniform((0, 0), (W, H), (n, 2)); S = 6 + 46 * rng.power(.35, n); T = rng.uniform(0, 1.0, n); e = enc(sys.argv[3])
    for i in range(int(3.5 * FPS)):
        t = i / FPS; mk = np.zeros((H, W), np.float32)
        for p, r, d in zip(P, S, T):
            k = np.clip((t - d) / .5, 0, 1)
            if k: cv2.circle(mk, (int(p[0]), int(p[1])), max(1, int(r * k ** .5)), 1., -1, cv2.LINE_AA)
        mk = cv2.GaussianBlur(mk, (0, 0), 5)[..., None]; e.stdin.write(np.clip(im * (1 - mk) + 6 * mk, 0, 255).astype(np.uint8).tobytes())
e.stdin.close(); e.wait()
