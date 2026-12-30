"""Shorten a recorded voice by dropping whole sentences, and soften it. No new recording is needed.

python voice_cut.py SCRIPT.txt CLIPDIR OUTDIR LANG "1:1,2,4;2:1,2,3;..."     (paragraph:sentences to keep, counted from 1)
Writes pNN.wav (soft, slightly faster) and texts.json. Prints how quiet each cut point is.
"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from time_to_voice import align, paragraphs, segments      # noqa: E402
script, src, out, lang, keep = sys.argv[1:6]; out = Path(out); out.mkdir(parents=True, exist_ok=True); SR = 24000
SOFT = ('highpass=f=75,equalizer=f=3200:t=q:w=1.1:g=-4.5,equalizer=f=6800:t=q:w=1.2:g=-4,highshelf=f=9000:g=-4,deesser=i=0.5:m=0.6:f=0.5,'
        'acompressor=threshold=-22dB:ratio=3:attack=4:release=120:makeup=1.5,atempo=1.13')
def load(p): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(p), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
# time_to_voice places words by syllables; long pauses are shortened again in compose.py (max_pause)
texts = paragraphs(Path(script).read_text(encoding='utf-8')); new = []
for part in keep.split(';'):
    n, ks = part.split(':'); n = int(n); T = texts[n - 1]; wav = Path(src) / f'p{n:02d}.wav'; x = load(wav); segs = segments(wav); S = [m.group().strip() for m in re.finditer(r'[^.?!]+[.?!]+', T)]
    gaps = [(a[1], b[0]) for a, b in zip(segs, segs[1:])]; cuts = [max(0, segs[0][0] - .05)]
    for s in S[1:]:                                       # a cut sits in the pause nearest to where the sentence should start
        t = align(T, segs, s, False, lang); g = min(gaps, key=lambda g: abs(g[1] - t)); cuts.append((g[0] + g[1]) / 2); print(f'p{n} "{s[:28]}" expected {t:.2f}, pause {g[0]:.2f}-{g[1]:.2f}')
    cuts.append(min(len(x) / SR, segs[-1][1] + .1)); y = []
    for k in map(int, ks.split(',')):
        a, b = int(cuts[k - 1] * SR), int(cuts[k] * SR); c = x[a:b].copy(); f = int(.012 * SR); c[:f] *= np.linspace(0, 1, f); c[-f:] *= np.linspace(1, 0, f); y.append(c)
    raw = np.concatenate(y); i = len(new) + 1; p = out / f'p{i:02d}.wav'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-af', SOFT, '-ar', str(SR), str(p)], input=raw.tobytes(), check=True); new.append(' '.join(S[int(k) - 1] for k in ks.split(',')))
(out / 'texts.json').write_text(json.dumps(new, ensure_ascii=False, indent=1) + '\n', encoding='utf-8'); print('\n\n'.join(new))
