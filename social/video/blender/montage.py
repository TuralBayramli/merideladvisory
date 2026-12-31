"""Cut a story from real footage and rendered shots to an already recorded voice, once per language.

python montage.py story_flat.py LANG WORKDIR --clips DIR [--shots out] [--check]     (then add_music.py WORKDIR ../../music/digital.mp3 OUT.mp4 --under-voice)
--clips holds the Pexels files as NUMBER.mp4. The voice is cut from the old recording (KEEP) and made softer; no new speech is needed.
Leaves picture.mp4, voice.m4a, timing.json and sheet.jpg (two stills per shot) in WORKDIR.
"""
import argparse, importlib.util, json, re, subprocess, sys
from pathlib import Path
import cv2, numpy as np
HERE = Path(__file__).resolve().parent; VID = HERE.parent; ROOT = VID.parents[1]
from playwright.sync_api import sync_playwright
ap = argparse.ArgumentParser(); ap.add_argument('story'); ap.add_argument('lang'); ap.add_argument('work'); ap.add_argument('--clips', required=True); ap.add_argument('--shots', default=str(HERE / 'out')); ap.add_argument('--check', action='store_true', help='only sheet.jpg'); A = ap.parse_args()
spec = importlib.util.spec_from_file_location('story', HERE / A.story); ST = importlib.util.module_from_spec(spec); spec.loader.exec_module(ST)
W, H, FPS, LEAD, JOIN, GAP, HOLD, PAUSE, SR = 1080, 1920, 30, .15, .10, .24, 1.5, .24, 48000; work = Path(A.work); work.mkdir(parents=True, exist_ok=True); D = ST.TEXT[A.lang]
# softer voice: less 3 to 9 kHz edge, hiss tamed, peaks levelled (same setting as Target in Canada)
SOFT = 'highpass=f=75,equalizer=f=3200:t=q:w=1.1:g=-4.5,equalizer=f=6800:t=q:w=1.2:g=-4,highshelf=f=9000:g=-4,deesser=i=0.5:m=0.6:f=0.5,acompressor=threshold=-22dB:ratio=3:attack=4:release=120'

# ---- voice: keep the chosen seconds, shorten pauses, join with short fades
out, pieces, t = [], [], LEAD                                   # pieces: (paragraph, from, to, where it starts in the video)
out.append(np.zeros(int(LEAD * SR)))
for par, spans in ST.KEEP[A.lang].items():
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(ROOT / f'social/audio/{ST.AUDIO}-{A.lang}/gemini-Charon/p{par:02d}.wav'), '-ar', str(SR), '-ac', '1', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    lvl = np.sqrt(np.convolve(x * x, np.ones(960) / 960, 'same')); quiet = lvl < 10 ** (-40 / 20); cuts = []
    for a, b in spans:
        b = min(b, len(x) / SR); i, end, s0 = int(a * SR), int(b * SR), int(a * SR)
        while i < end:
            if quiet[i]:
                j = i
                while j < end and quiet[j]: j += 1
                if (j - i) / SR > PAUSE and i > s0 and j < end: cuts.append((s0, i + int(PAUSE / 2 * SR))); s0 = j - int(PAUSE / 2 * SR)
                i = j
            else: i += 1
        cuts.append((s0, end)); cuts.append(None)
    for c in cuts:
        if c is None: out.append(np.zeros(int(JOIN * SR))); t += int(JOIN * SR) / SR; continue
        y = x[c[0]:c[1]].copy(); n = min(480, len(y) // 4); y[:n] *= np.linspace(0, 1, n); y[-n:] *= np.linspace(1, 0, n); pieces.append((par, c[0] / SR, c[1] / SR, t)); out.append(y); t += len(y) / SR
    out.append(np.zeros(int((GAP - JOIN) * SR))); t += int((GAP - JOIN) * SR) / SR
TOTAL = round((t - GAP + HOLD) * FPS) / FPS


def at(c):
    if not c: return 0.
    n, s = c.split('|'); n = int(n); P = [p for p in pieces if p[0] == n]
    if not s: return P[0][3]
    s = float(s); Q = sorted(P, key=lambda p: p[1])                # sentences may be played in another order than recorded
    return next((p[3] + max(0, s - p[1]) for p in Q if s < p[2]), Q[-1][3] + Q[-1][2] - Q[-1][1])


shots = [[max(0, at(c[0]) - (.05 if k else 0)), *c[1:]] for k, c in enumerate(D['shots'])]; ends = [s[0] for s in shots[1:]] + [TOTAL]
caps = [[max(0, at(c) - (.04 if k else 0)), txt] for k, (c, txt) in enumerate(D['caps'])]; [c.append(e) for c, e in zip(caps, [c[0] for c in caps[1:]] + [shots[-1][0]])]
heads = [[at(a) - (.05 if a else 0), at(b) - .05, st, txt] for a, b, st, txt in D['heads']]

# ---- text as transparent pictures
story_css = (VID / 'story/story.css').read_text(); src = (VID / 'fries-by-plane-en.html').read_text(); logo = re.search(r'<div id="mk">(<svg.*?</svg>)</div>', src, re.S).group(1); big = re.search(r'<div id="endlogo">(<svg.*?</svg>)</div>', src, re.S).group(1)
SH = 'text-shadow:0 0 6px rgba(0,0,0,.7),0 3px 18px rgba(0,0,0,.7),0 0 60px rgba(0,0,0,.5)'
def rgba(page, body):
    tmp = VID / f'story/_mo_{A.lang}.html'; tmp.write_text(f'<html><head><style>{story_css} html,body{{background:transparent!important}} b{{font-weight:400;color:#ffc414}} .cap,.head{{display:block;{SH}}}</style></head><body>{body}</body></html>', encoding='utf-8'); page.goto(tmp.as_uri()); page.evaluate('document.fonts.ready'); page.wait_for_timeout(120)
    im = cv2.imdecode(np.frombuffer(page.screenshot(omit_background=True), np.uint8), cv2.IMREAD_UNCHANGED).astype(np.float32) / 255; im[..., :3] *= im[..., 3:]; tmp.unlink(); return im
with sync_playwright() as p:
    b = p.chromium.launch(); page = b.new_page(viewport=dict(width=W, height=H))
    C = [rgba(page, f'<div class="cap">{x[1]}</div>') for x in caps]; HD = [rgba(page, f'<div class="head" style="top:250px;text-align:center;line-height:1.1;{x[2]}">{x[3]}</div>') for x in heads]
    MK = rgba(page, f'<div id="mk" style="filter:drop-shadow(0 1px 8px rgba(0,0,0,.6))">{logo}</div>'); END = rgba(page, f'<div id="endlogo">{big}</div><div class="endt" style="top:1110px;font:400 {D["end_px"]}px/1.2 Anton;color:#ffb21a">{D["end"]}</div><div class="endt" style="top:1330px;font:600 48px/1.2 Barlow">merideladvisory.com</div>'); b.close()


def over(f, im, a=1., s=1., cy=.76):
    if s != 1: im = cv2.warpAffine(im, np.float32([[s, 0, W / 2 * (1 - s)], [0, s, H * cy * (1 - s)]]), (W, H), flags=cv2.INTER_LINEAR)
    al = im[..., 3:] * a; return f * (1 - al) + im[..., :3] * a


class Clip:
    """Real footage is played frame by frame at 30 a second, so 24 and 25 fps clips run a little faster and never stutter."""
    def __init__(s, name, off, need):
        real = isinstance(name, int); f = Path(A.clips if real else A.shots) / f'{name}.mp4'; s.c = cv2.VideoCapture(str(f)); s.n = int(s.c.get(7)); assert s.n, f; s.i = -1; s.f = None; fps = s.c.get(5); s.i0 = off * fps
        s.rate = 1. if real else min(1.6, max(1, (ST.FAST.get(name, 0) - off) / need)); left = (s.n - 1 - s.i0) / FPS; s.rate = min(s.rate, left / need); s.name = name
    def at(s, t):
        i = max(0, min(s.n - 1, int(s.i0 + t * FPS * s.rate + .5)))
        if i < s.i or i > s.i + 40: s.c.set(1, i); s.i = i - 1
        while s.i < i: ok, f = s.c.read(); s.f = f if ok else s.f; s.i += 1
        return s.f


def frame(im, k, cx=.5, z0=1., z1=1., cy=.5):
    """Fill 9:16, with a slow push in."""
    h, w = im.shape[:2]; z = max(W / w, H / h) * (z0 + (z1 - z0) * k); x = min(max(cx * w * z - W / 2, 0), w * z - W); y = min(max(cy * h * z - H / 2, 0), h * z - H)
    if abs(z - 1) < 1e-6 and (w, h) == (W, H): return im
    return cv2.warpAffine(im, np.float32([[z, 0, -x], [0, z, -y]]), (W, H), flags=cv2.INTER_CUBIC if z > 1 else cv2.INTER_AREA)


yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]; low = 1 - .42 * np.exp(-((yy - .775) / .13) ** 2); top = 1 - .34 * np.exp(-((yy - .20) / .13) ** 2)
enc = None if A.check else subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-maxrate', '4500k', '-bufsize', '9M', '-pix_fmt', 'yuv420p', str(work / 'picture.mp4')], stdin=subprocess.PIPE)
N = round(TOTAL * FPS); want = {0, N - 5}
for s, e in zip(shots, ends): want |= {int((s[0] + (e - s[0]) * .4) * FPS), int(e * FPS) - 3}
stills = []; k = -1
for n in range(N):
    t = n / FPS
    while k + 1 < len(shots) and t >= shots[k + 1][0] - 1e-6: k += 1; a, name, off, *mv = shots[k]; z = ends[k]; clip = Clip(name, off, z - a); last = k == len(shots) - 1; print(f'{a:6.2f} {z - a:5.2f}s  {name}  speed {clip.rate:.2f}')
    if A.check and n not in want: continue
    f = frame(clip.at(t - a), (t - a) / (z - a), *mv)
    if last: g = cv2.resize(cv2.GaussianBlur(cv2.resize(f, (W // 6, H // 6)), (0, 0), 7), (W, H)).astype(np.float32) / 255; f = over(g * .26 * np.float32([1.12, .96, .92]), END, min(1, (t - a) / .35))
    else:
        f = f.astype(np.float32) / 255 * low; act = [(h, im) for h, im in zip(heads, HD) if h[0] <= t < h[1]]; f = f * top if act else f; f = over(f, MK, .92)
        for h, im in act: e = 1 if h[0] == 0 else min(1, (t - h[0]) / .15); f = over(f, im, e, 1 if e == 1 else .94 + .06 * e, .22)
        for (c0, _, c1), im in zip(caps, C):
            if c0 <= t < c1: e = 1 if c0 == 0 else min(1, (t - c0 + .034) / .14); f = over(f, im, e, 1 if e == 1 else .93 + .07 * e)
    f = (np.clip(f, 0, 1) * 255 + .5).astype(np.uint8); enc and enc.stdin.write(f.tobytes())
    if n in want: g = cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA); cv2.putText(g, f'{t:.1f}', (6, 472), 0, .5, (0, 255, 0), 1); stills.append(g)
if enc: enc.stdin.close(); assert enc.wait() == 0
while len(stills) % 8: stills.append(np.zeros_like(stills[0]))
cv2.imwrite(str(work / 'sheet.jpg'), np.vstack([np.hstack(stills[i:i + 8]) for i in range(0, len(stills), 8)]))

# ---- sound: the softened voice over a very quiet room tone, no hits on the cuts
v = np.concatenate(out); v = np.pad(v, (0, max(0, int(TOTAL * SR) - len(v))))[:int(TOTAL * SR)].astype('<f4'); raw = work / 'voice.f32'; raw.write_bytes(v.tobytes())
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', str(raw), '-f', 'lavfi', '-i', f'anoisesrc=c=brown:a=0.5:r={SR}:d={TOTAL}:s=3', '-filter_complex',
                f'[0:a]{SOFT},loudnorm=I=-17:TP=-2:LRA=9,aresample={SR}[v];[1:a]highpass=f=60,lowpass=f=500,volume=-40dB,afade=t=in:d=0.5,afade=t=out:st={TOTAL - 1}:d=1[r];[v][r]amix=inputs=2:normalize=0:duration=first[a]', '-map', '[a]', '-c:a', 'aac', '-b:a', '192k', str(work / 'voice.m4a')], check=True); raw.unlink()
(work / 'timing.json').write_text(json.dumps(dict(total=TOTAL, scene_starts=[max(0, next(p[3] for p in pieces if p[0] == i) - LEAD) for i in ST.KEEP[A.lang]]))); print(f'{TOTAL:.1f} s')
