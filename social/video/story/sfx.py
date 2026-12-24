"""Quiet sound effects for a story page, mixed into the voice that render.py left in the work folder.
  python3 social/video/story/sfx.py PAGE WORKDIR     (then add_music.py --under-voice as usual)
Low thud on every hard cut. The page gives window.SHOTS and window.SFX, every key optional:
{buzz: [from, to], ring: [from, to], horn: [times], crash: [times], pop: [times]}. All sounds are made here."""
import subprocess, sys
from pathlib import Path
import numpy as np, wave
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import render
from playwright.sync_api import sync_playwright
page_path, work = sys.argv[1], Path(sys.argv[2])
with sync_playwright() as p:
    b, page = render.open_page(p, page_path)
    shots, fx, total = page.evaluate('[SHOTS, SFX, DURATION]'); b.close()
SR = 48000; out = np.zeros(int((total + 1) * SR)); rng = np.random.default_rng(3)
def add(t, x, db):
    i = int(t * SR); n = min(len(x), len(out) - i); out[i:i + n] += x[:n] * 10 ** (db / 20)
T = lambda d: np.arange(int(d * SR)) / SR
t = T(.35); thud = np.sin(2 * np.pi * (48 * t + 60 * (1 - np.exp(-t * 28)) / 28)) * np.exp(-t * 13)
t2 = T(.22); air = np.convolve(rng.standard_normal(len(t2)), np.ones(24) / 24, 'same') * np.sin(np.pi * t2 / .22) ** 2
for a, _ in shots[1:]: add(max(0, a - .12), air, -20); add(a, thud, -13)
if 'buzz' in fx:
    a, z = fx['buzz']; t = T(.8)
    gate = np.repeat([1, 0, .8, 0, 1, .15, .6, 0, .9, 0, 0], int(.075 * SR))[:len(t)]; gate = np.pad(gate, (0, len(t) - len(gate)))
    add(a, np.tanh(4 * np.sin(2 * np.pi * 100 * t)) * .5 * gate, -24)
    t = T(.9); add(a + .75, np.sin(2 * np.pi * (150 * t - 65 * t * t)) * np.exp(-t * 3), -20)
if 'ring' in fx:
    a, z = fx['ring']
    while a + .65 < z:
        t = T(.65); add(a, (np.sin(2 * np.pi * 1150 * t) + .6 * np.sin(2 * np.pi * 1420 * t)) * (.55 + .45 * np.sign(np.sin(2 * np.pi * 22 * t))) * np.minimum(1, (0.65 - t) * 12), -33); a += 1.1
for a in fx.get('horn', []):          # a ship's horn: low, slightly beating tones
    t = T(1.25); env = np.minimum(1, t * 9) * np.minimum(1, (1.25 - t) * 4)
    add(a, np.tanh(1.6 * sum(np.sin(2 * np.pi * f * t) / n for n, f in ((1, 92), (1.4, 138.6), (2.2, 184), (3, 277)))) * .5 * env, -21)
for a in fx.get('crash', []):         # hull into sand: rumble and grit
    t = T(.9); grit = np.convolve(rng.standard_normal(len(t)), np.ones(40) / 40, 'same') * 4
    add(a, (np.sin(2 * np.pi * 42 * t) + grit) * np.exp(-t * 5), -15)
for a in fx.get('pop', []):
    t = T(.12); add(a, np.sin(2 * np.pi * (420 * t + 1500 * t * t)) * np.exp(-t * 30), -24)
with wave.open(str(work / 'sfx.wav'), 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(out, -1, 1) * 32767).astype('<i2').tobytes())
v = work / 'voice.m4a'; raw = work / 'voice-only.m4a'
if not raw.exists(): v.rename(raw)
subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(raw), '-i', str(work / 'sfx.wav'), '-filter_complex',
                '[0:a][1:a]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.84:level=false[a]', '-map', '[a]', '-c:a', 'aac', '-b:a', '192k', str(v)], check=True)
print('sound effects mixed into', v)
