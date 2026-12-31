"""Put a story together from rendered shots: cut to the voice, add captions, logo, end card and sounds, once per language.

python compose.py STORY LANG WORKDIR [--shots out] [--voice DIR]     (STORY = story_target.py; then add_music.py WORKDIR ../../music/digital.mp3 OUT.mp4 --under-voice)
Leaves picture.mp4, voice.m4a, timing.json and sheet.jpg (two stills per shot) in WORKDIR.
"""
import argparse, importlib.util, json, multiprocessing as mp, re, subprocess, sys, wave
from pathlib import Path
import cv2, numpy as np
HERE = Path(__file__).resolve().parent; VID = HERE.parent; ROOT = VID.parents[1]; sys.path.insert(0, str(VID))
import render                                              # noqa: E402
from time_to_voice import align, paragraphs, segments      # noqa: E402
from playwright.sync_api import sync_playwright            # noqa: E402

ap = argparse.ArgumentParser(); ap.add_argument('story'); ap.add_argument('lang'); ap.add_argument('work'); ap.add_argument('--shots', default=str(HERE / 'out')); ap.add_argument('--voice'); ap.add_argument('--script'); ap.add_argument('--check', action='store_true', help='only sheet.jpg'); ap.add_argument('--parts', type=int, default=2); A = ap.parse_args()
spec = importlib.util.spec_from_file_location('story', A.story); ST = importlib.util.module_from_spec(spec); spec.loader.exec_module(ST)
G = lambda k, d: getattr(ST, k, d); W, H, FPS, LEAD, GAP, HOLD, MP, ZOOM = 1080, 1920, G('FPS', 30), .12, G('GAP', .28), G('HOLD', 1.7), G('MAXPAUSE', .4), G('ZOOM', 0); work = Path(A.work); work.mkdir(parents=True, exist_ok=True); D = ST.TEXT[A.lang]

# ---- time everything to the voice
script = Path(A.script or ROOT / f'social/voice/{ST.NAME}-{A.lang}.txt').read_text(encoding='utf-8'); texts = paragraphs(script); lang = re.search(r'^#\s*lang:\s*(\S+)', script, re.M).group(1)
clips = sorted(Path(A.voice or ROOT / f'social/audio/{ST.NAME}-{A.lang}/gemini-Charon').glob('p*.wav')); assert len(clips) == len(texts), (len(clips), len(texts))
segs = [segments(c) for c in clips]; keeps = [render.keep_intervals(c, max_pause=MP) for c in clips]; cut = render.trim_clips(clips, work, max_pause=MP); starts, t = [], LEAD
for c in cut: starts.append(t); t += render.audio_length(c) + GAP
TOTAL = round((t - GAP + HOLD) * FPS) / FPS


def cue(c):
    """'2|words' = when paragraph 2 reaches these words."""
    n, words = c.split('|', 1); i = int(n) - 1
    if not words: return starts[i]
    x = align(texts[i], segs[i], words, False, lang); return starts[i] + sum(max(0., min(b, x) - s) for s, b in keeps[i] if s < x)


shots = [[max(0, cue(c) - .06) if k else 0., name, off] for k, (c, name, off, *_) in enumerate(D['shots'])]       # a 4th value: play up to this second of the shot, faster if needed
for k, s in enumerate(shots):
    s.append(shots[k + 1][0] if k + 1 < len(shots) else TOTAL); need = s[3] - s[0]; c_ = cv2.VideoCapture(str(Path(A.shots) / f'{s[1]}.mp4')); have = c_.get(7) / FPS - s[2]; upto = D['shots'][k][3:]
    s.append(min(1.6, max(1, (upto[0] - s[2]) / need) if upto else 1, have / need))
caps = [[max(0, cue(c) - .04) if k else 0., txt] for k, (c, txt) in enumerate(D['caps'])]
for k, c in enumerate(caps): c.append(caps[k + 1][0] if k + 1 < len(caps) else cue(D['shots'][-1][0]) - .06)
heads = [[cue(a) - .05 if i or not a.startswith('1|') else 0., cue(b) - .06, txt] for i, (a, b, txt) in enumerate(D['heads'])]

# ---- text as transparent pictures
story_css = (VID / 'story/story.css').read_text(); page_src = (VID / 'fries-by-plane-en.html').read_text(); logo = re.search(r'<div id="mk">(<svg.*?</svg>)</div>', page_src, re.S).group(1); big = re.search(r'<div id="endlogo">(<svg.*?</svg>)</div>', page_src, re.S).group(1)
SH = 'text-shadow:0 0 6px rgba(0,0,0,.75),0 3px 18px rgba(0,0,0,.75),0 0 60px rgba(0,0,0,.55)'
def shell(body): return f'<html><head><style>{story_css} html,body{{background:transparent!important}} b{{font-weight:400;color:#ffc414}} .cap,.head{{display:block;{SH}}}</style></head><body>{body}</body></html>'
def rgba(page, body):
    tmp = VID / f'story/_ov_{A.lang}.html'; tmp.write_text(shell(body), encoding='utf-8'); page.goto(tmp.as_uri()); page.evaluate('document.fonts.ready'); page.wait_for_timeout(120)
    im = cv2.imdecode(np.frombuffer(page.screenshot(omit_background=True), np.uint8), cv2.IMREAD_UNCHANGED).astype(np.float32) / 255; im[..., :3] *= im[..., 3:]; tmp.unlink(); return im
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/opt/pw-browsers/chromium' if Path('/opt/pw-browsers/chromium').exists() else None); page = b.new_page(viewport=dict(width=W, height=H))
    C = [rgba(page, f'<div class="cap">{x[1]}</div>') for x in caps]; HD = [rgba(page, f'<div class="head" style="top:250px;text-align:center;font-size:{D.get("head_px", 150)}px;line-height:1.1">{x[2]}</div>') for x in heads]
    MK = rgba(page, f'<div id="mk" style="filter:drop-shadow(0 1px 8px rgba(0,0,0,.6))">{logo}</div>'); END = rgba(page, f'<div id="endlogo">{big}</div><div class="endt" style="top:1110px;font:400 {D.get("end_px", 74)}px/1.2 Anton;color:#ffb21a">{D["end"]}</div><div class="endt" style="top:1330px;font:600 48px/1.2 Barlow">merideladvisory.com</div>'); b.close()


def over(f, im, a=1., s=1., cy=.76):
    if s != 1: im = cv2.warpAffine(im, np.float32([[s, 0, W / 2 * (1 - s)], [0, s, H * cy * (1 - s)]]), (W, H), flags=cv2.INTER_LINEAR)
    al = im[..., 3:] * a; return f * (1 - al) + im[..., :3] * a


yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]; low = 1 - .42 * np.exp(-((yy - .775) / .13) ** 2)      # a soft dark band behind the captions
class Clip:
    def __init__(s, name): s.c = cv2.VideoCapture(str(Path(A.shots) / f'{name}.mp4')); s.n = int(s.c.get(7)); s.i = -1; s.f = None; assert s.n, name
    def at(s, i):
        i = max(0, min(s.n - 1, i))
        if i < s.i or i > s.i + 40: s.c.set(1, i); s.i = i - 1
        while s.i < i: ok, f = s.c.read(); s.f = f if ok else s.f; s.i += 1
        return s.f


N = round(TOTAL * FPS); want = {}
for k, s in enumerate(shots): want[int((s[0] + (s[3] - s[0]) * .35) * FPS)] = 1; want[int(s[3] * FPS) - 3] = 1
want[0] = 1; want[N - 5] = 1


def draw(job):                                              # one stretch of the video, so several can be drawn at once
    q, n0, n1 = job; cv2.setNumThreads(1)
    enc = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-maxrate', '3400k', '-bufsize', '7M', '-pix_fmt', 'yuv420p', str(work / f'part{q}.mp4')], stdin=subprocess.PIPE)
    stills = []; k = -1; clip = None
    for n in range(n0, n1):
        t = n / FPS
        if A.check and n not in want: continue
        while k + 1 < len(shots) and t >= shots[k + 1][0] - 1e-6:
            k += 1; a, name, off, z, rate = shots[k]; clip = Clip(name) if k + 1 == len(shots) or shots[k + 1][0] > n0 / FPS else None; last = k == len(shots) - 1
            if not last and a >= n0 / FPS - .04: print(f'{a:6.2f} {z - a:5.2f}s  {name} from {off}' + (f'  speed {rate:.2f}' if abs(rate - 1) > .004 else ''))
        f = clip.at(int(((t - a) * rate + off) * FPS + .5))
        if last:                                                # end card over the last picture, far out of focus
            g = cv2.resize(cv2.GaussianBlur(cv2.resize(f, (W // 6, H // 6)), (0, 0), 7), (W, H)).astype(np.float32) / 255; e = min(1, (t - a) / .35); f = g * .30 * np.float32([1.12, .96, .92]); f = over(f, END, e)
        else:
            if ZOOM: m = 1 + ZOOM * (t - a) / max(2.5, z - a); f = cv2.warpAffine(f, np.float32([[m, 0, W / 2 * (1 - m)], [0, m, H / 2 * (1 - m)]]), (W, H), flags=cv2.INTER_CUBIC)
            f = f.astype(np.float32) / 255 * low; f = over(f, MK, .92)
            for (h0, h1, _), im in zip(heads, HD):
                if h0 <= t < h1: e = 1 if h0 == 0 else min(1, (t - h0) / .15); f = over(f, im, e, 1 if e == 1 else .94 + .06 * e, .22)
            for (c0, _, c1), im in zip(caps, C):
                if c0 <= t < c1: e = 1 if c0 == 0 else min(1, (t - c0 + .034) / .14); f = over(f, im, e, 1 if e == 1 else .93 + .07 * e)
        f = (np.clip(f, 0, 1) * 255 + .5).astype(np.uint8); A.check or enc.stdin.write(f.tobytes())
        if n in want: g = cv2.resize(f, (270, 480), interpolation=cv2.INTER_AREA); cv2.putText(g, f'{t:.1f}', (6, 472), 0, .5, (0, 255, 0), 1); stills.append(g)
    enc.stdin.close(); assert enc.wait() == 0 or A.check
    return stills


edge = [0] + ([] if A.check else sorted({min((int(np.ceil(s[0] * FPS - 1e-4)) for s in shots[1:]), key=lambda x: abs(x - N * i / A.parts)) for i in range(1, A.parts)})) + [N]
jobs = [(q, *e) for q, e in enumerate(zip(edge, edge[1:]))]
with mp.get_context('fork').Pool(len(jobs)) as pool: stills = [g for part in pool.map(draw, jobs) for g in part]
if not A.check: (work / 'parts.txt').write_text(''.join(f"file 'part{q}.mp4'\n" for q, *_ in jobs)); subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-i', str(work / 'parts.txt'), '-c', 'copy', str(work / 'picture.mp4')], check=True)
while len(stills) % 8: stills.append(np.zeros_like(stills[0]))
cv2.imwrite(str(work / 'sheet.jpg'), np.vstack([np.hstack(stills[i:i + 8]) for i in range(0, len(stills), 8)]))

if A.check: print(f'{TOTAL:.1f} s'); sys.exit()

# ---- sounds: made here, quiet, placed by what happens in each shot
SR = 48000; out = np.zeros(int((TOTAL + 1) * SR)); rng = np.random.default_rng(3); T = lambda d: np.arange(int(d * SR)) / SR
def noise(d, k): return np.convolve(rng.standard_normal(int(d * SR)), np.ones(k) / k, 'same') * k ** .5
def add(t, x, db, end=None):
    i = int(t * SR); n = min(len(x), len(out) - i, int((end - t) * SR) if end else len(x))
    if n > 0: x = x[:n].copy(); r_ = min(400, n); x[-r_:] *= np.linspace(1, 0, r_); out[i:i + n] += x * 10 ** (db / 20)
def beep(f, d=.09): t = T(d); return np.sin(2 * np.pi * f * t) * np.minimum(1, t * 300) * np.minimum(1, (d - t) * 200)
def thump(f=60, k=16): t = T(.35); return (np.sin(2 * np.pi * (f * t + f * (1 - np.exp(-t * 28)) / 28)) + .25 * noise(.35, 30)[:len(t)]) * np.exp(-t * k)
def click(): t = T(.03); return noise(.03, 3)[:len(t)] * np.exp(-t * 220)
def rip(d=.7): t = T(d); return noise(d, 2) * (.5 + .5 * np.sign(np.sin(2 * np.pi * (55 * t + 40 * t * t)))) * np.minimum(1, t * 20) * np.minimum(1, (d - t) * 12)
def room(d, kind):
    t = T(d); fade = np.minimum(1, t * 6) * np.minimum(1, (d - t) * 6)
    return {'hum': .4 * np.sin(2 * np.pi * 120 * t) + .2 * np.sin(2 * np.pi * 240 * t) + .15 * noise(d, 60), 'hall': noise(d, 220), 'engine': noise(d, 160) + .6 * np.sin(2 * np.pi * 38 * t) * (1 + .3 * np.sin(2 * np.pi * 11 * t)), 'belt': .7 * noise(d, 40) * (.7 + .3 * np.sin(2 * np.pi * 13 * t))}[kind] * fade
MADE = dict(beep=beep, thump=thump, click=click, rip=rip)
for a, name, off, z, rate in shots[:-1]:
    if a: add(a, thump(48, 13), G('THUD', -15))
    fx = ST.SOUND.get(name, {}); kind, db = fx.get('room', ('hall', -44)); add(a, room(z - a, kind), db)
    for ts, what, db, *arg in fx.get('hits', []):
        if off <= ts < off + (z - a) * rate: add(a + (ts - off) / rate, MADE[what](*arg), db, z)
with wave.open(str(work / 'sfx.wav'), 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
render.mix_voice(cut, starts, TOTAL, work / 'voice-only.m4a')
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', str(work / 'voice-only.m4a'), '-i', str(work / 'sfx.wav'), '-filter_complex', '[0:a][1:a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.84:level=false[a]', '-map', '[a]', '-c:a', 'aac', '-b:a', '192k', str(work / 'voice.m4a')], check=True)
(work / 'timing.json').write_text(json.dumps(dict(total=TOTAL, scene_starts=[max(0, s - LEAD) for s in starts]))); print(f'{TOTAL:.1f} s, {len(shots)} shots, {len(caps)} captions')
