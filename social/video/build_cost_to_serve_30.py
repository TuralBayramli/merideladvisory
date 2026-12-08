"""Build the 30-second cost-to-serve pages, timed to their voiceover clips.

  python3 social/video/build_cost_to_serve_30.py en          -> social/video/cost-to-serve-30.html
  python3 social/video/build_cost_to_serve_30.py az [VOICE]  -> social/video/xidmet-xerci-30.html
                                                    (VOICE: a folder in social/audio/xidmet-xerci-30)

Each scene lasts exactly as long as its paragraph of speech needs (with the
pauses given to render.py as --lead, --gap and --hold), and the words, rows and
trucks appear when the voice says them. The moments come from the pauses in
the clips and, for the Azerbaijani page, from the words of the script: each
moment is placed by the syllables before it and snapped to the nearest pause at
a sentence or clause break, so any voice works, a recorded one too. When a
target length is set, the voice is sped up just enough to fit it. Build again
after the voice changes, then render with the command it prints:

  python3 social/video/render.py video PAGE OUT.mp4 AUDIO_DIR --trim --lead L --gap G --hold H [--max-pause P]
"""
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import render  # noqa: E402  (trim_clips and audio_length, so the timing matches the render)



def segments(path):
    """Stretches of speech in a clip, as (start, end) in seconds."""
    log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(path), '-af', 'silencedetect=noise=-38dB:d=0.1',
                          '-f', 'null', '-'], capture_output=True, text=True).stderr
    total = render.audio_length(path)
    starts = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', log)]
    ends = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', log)]
    segs, t = [], 0.0
    for a, b in zip(starts, ends + [total] * (len(starts) - len(ends))):
        if a > t + 0.01:
            segs.append((t, a))
        t = b
    if t < total - 0.01:
        segs.append((t, total))
    return segs


VOWELS = set('aeəıioöuüAEƏIİOÖUÜ')
WORD = re.compile(r'[^\W\d_]+')


def paragraphs(text):
    """The paragraphs of a voice script, as social/voice/tts.py reads them."""
    lines = [l for l in text.splitlines() if not l.lstrip().startswith('#')]
    return [' '.join(b.split()) for b in re.split(r'\n\s*\n', '\n'.join(lines)) if b.strip()]


def align(text, segs, sub, end=False):
    """When, in the clip, the voice reaches the start (or end) of `sub` in `text`."""
    off = text.find(sub)
    if off < 0:
        raise SystemExit(f'"{sub}" is not in the script paragraph: {text}')
    if end:
        off += len(sub)
    tokens = [(m.start(), sum(ch in VOWELS for ch in m.group()) or 1) for m in WORD.finditer(text)]
    units = sum(u for _, u in tokens)
    # Syllables are spread evenly over the time the voice is speaking (pauses left out).
    spoken, acc = [], 0.0
    for a, b in segs:
        spoken.append((acc, a, b))
        acc += b - a
    goal = acc * sum(u for st, u in tokens if st < off) / units
    est = segs[-1][1]
    for done, a, b in spoken:
        if goal <= done + (b - a):
            est = a + goal - done
            break
    # At a sentence or clause break, use the pause the voice actually makes there.
    if end:
        nxt = text[off:].lstrip()[:1]
        boundary = nxt == '' or nxt in '.?!:;,'
        marks = [(done + (b - a), b) for done, a, b in spoken]
    else:
        prev = text[:off].rstrip()[-1:]
        boundary = prev == '' or prev in '.?!:;,'
        marks = [(done, a) for done, a, b in spoken]
    # Elsewhere, a pause very close to the estimate is still the better guess (a word starts after it).
    at, clip_time = min(marks, key=lambda m: abs(m[0] - goal))
    if abs(at - goal) <= (0.6 if boundary else 0.25):
        return clip_time
    return est


def en_cues(c):
    c1, c2, c3, c4 = c[:4]
    return {
        'hook': [c1[0][0], c1[1][0], c1[2][0]], 'reason': c1[3][0], 'term': c1[4][0],
        'card_a': c2[0][0], 'truck_a': c2[1][0], 'card_b': c2[2][0], 'trucks_b': c2[3][0], 'pay_b': c2[5][0],
        'gross': c3[0][0],
        'rows': [c3[1][0] + 0.25, c3[1][0] + 0.6, c3[2][0] - 0.05, c3[2][0] + 0.4, c3[2][0] + 0.8],
        'net': c3[3][0], 'net_b': c3[4][0],
        'fix': c4[0][0], 'fix_sub': c4[0][1], 'bullets': [c4[1][0], c4[2][0], c4[3][0], c4[3][0] + 0.55],
    }


def az_cues(when):
    """Moments in the Azerbaijani script; when(paragraph, words) is the page time the voice says them."""
    rows_from, rows_to = when(2, 'Amma'), when(2, 'A iki min')
    return {
        'hook': [when(0, 'Eyni məhsul'), when(0, 'Eyni qiymət'), when(0, 'Fərqli')],
        'reason': when(0, 'Səbəb'), 'term': when(0, 'Xidmət xərci'),
        'card_a': when(1, 'Müştəri A'), 'truck_a': when(1, 'ayda bir'), 'card_b': when(1, 'Müştəri B'),
        'trucks_b': when(1, 'səkkiz'), 'pay_b': when(1, 'doxsan'),
        'gross': when(2, 'Kağızda'),
        'rows': [rows_from + (rows_to - rows_from) * f for f in (0.0, 0.17, 0.34, 0.51, 0.68)],
        'net': rows_to, 'net_b': when(2, 'B isə'),
        'fix': when(3, 'Müştərini'), 'fix_sub': when(3, 'itirməyin', end=True),
        'bullets': [when(3, 'minimum'), when(3, 'dolu'), when(3, 'xidmətə'), when(3, 'qiymət', end=True) + 0.1],
    }


LANGS = {
    'en': {
        'page': 'cost-to-serve-30.html', 'script': 'cost-to-serve-30', 'voice': 'en-US-AndrewMultilingualNeural',
        'lead': 0.3, 'gap': 0.2, 'hold': 1.9, 'segments': [5, 7, 5, 4, 1], 'cues': en_cues,
        'lang': 'en', 'title': 'Cost to serve', 'sep': ',',
        'hook': ['Same product.', 'Same price.', 'Different profit.'], 'reason': 'The reason:&nbsp;', 'term': 'cost to serve.',
        'customers': 'Two customers.<br>The same invoice.', 'a': 'Customer A', 'b': 'Customer B', 'tag': 'Deliveries in a month',
        'facts_a': ['1 order, full pallets', 'Pays in 30 days'], 'facts_b': ['8 orders, small boxes', 'Pays in 90 days'],
        'weeks': ['Week 1', 'Week 2', 'Week 3', 'Week 4'],
        'margin': 'Where the margin goes', 'per': 'Per customer, in one month',
        'rows': ['Gross margin', 'Order handling', 'Warehouse handling', 'Transport', 'Returns', 'Cost of waiting for payment', 'Net result'],
        'note': 'Example figures, in US dollars.',
        'fix': 'Don’t drop customer B.', 'fix_sub': 'Change how you serve it.',
        'bullets': ['A minimum order size', 'Fewer, fuller deliveries', 'Prices that follow the service level', 'Payment terms tied to volume'],
        'end': 'Supply chain consulting',
    },
    'az': {
        'page': 'xidmet-xerci-30.html', 'script': 'xidmet-xerci-30', 'voice': 'gemini-Charon',
        'lead': 0.2, 'gap': 0.1, 'hold': 1.4, 'max_pause': 0.4, 'target': 29.6, 'text_cues': True, 'cues': az_cues,
        'lang': 'az', 'title': 'Xidmət xərci', 'sep': '&nbsp;',
        'hook': ['Eyni məhsul.', 'Eyni qiymət.', 'Fərqli mənfəət.'], 'reason': 'Səbəb:&nbsp;', 'term': 'xidmət xərci.',
        'customers': 'İki müştəri.<br>Eyni hesab-faktura.', 'a': 'Müştəri A', 'b': 'Müştəri B', 'tag': 'Ay ərzində çatdırılmalar',
        'facts_a': ['1 sifariş, tam paletlər', 'Ödəniş: 30 gün'], 'facts_b': ['8 sifariş, kiçik qutular', 'Ödəniş: 90 gün'],
        'weeks': ['1-ci həftə', '2-ci həftə', '3-cü həftə', '4-cü həftə'],
        'margin': 'Marjadan nə qalır?', 'per': 'Hər müştəri üzrə, bir ayda',
        'rows': ['Ümumi marja', 'Sifarişlərin emalı', 'Anbar əməliyyatları', 'Daşıma', 'Qaytarmalar', 'Ödəniş müddəti', 'Xalis nəticə'],
        'note': 'Nümunə rəqəmlərdir, AZN ilə.',
        'fix': 'Müştərini itirməyin.', 'fix_sub': 'Xidmət modelini dəyişin.',
        'bullets': ['Minimum sifariş həcmi', 'Daha az, amma dolu çatdırılmalar', 'Xidmət səviyyəsinə görə qiymət', 'Həcmə bağlı ödəniş şərtləri'],
        'end': 'Təchizat zənciri üzrə konsaltinq',
    },
}

# Example figures per customer and month: gross margin, then each cost (A, B).
COSTS = [(-50, -400), (-200, -900), (-250, -1300), (0, -300), (-100, -300)]


def build(code, voice=None):
    L = LANGS[code]
    lead, gap, hold, fade, max_pause = L['lead'], L['gap'], L['hold'], render.FADE, L.get('max_pause')
    voice = voice or L['voice']
    audio = ROOT / 'social/audio' / L['script'] / voice
    clips = sorted([*audio.glob('p*.mp3'), *audio.glob('p*.wav')])
    if not clips:
        raise SystemExit(f'no voice clips in {audio.relative_to(ROOT)}')
    segs = [segments(c) for c in clips]
    if L.get('segments') and [len(s) for s in segs] != L['segments']:
        raise SystemExit(f'expected {L["segments"]} stretches of speech per clip, found {[len(s) for s in segs]}: '
                         'the voice changed, so check the moments in the cue map')
    overhead = (len(clips) - 1) * (lead + gap + fade + 0.01) + lead + hold

    def trimmed(tempo):
        with tempfile.TemporaryDirectory() as tmp:
            return [render.audio_length(t) for t in render.trim_clips(clips, Path(tmp), max_pause=max_pause, tempo=tempo)]

    tempo, lengths = 1.0, trimmed(1.0)
    target = L.get('target')
    if target and sum(lengths) + overhead > target:
        tempo = math.ceil(sum(lengths) / (target - overhead) * 100) / 100
        lengths = trimmed(tempo)
        while sum(lengths) + overhead > target:
            tempo = round(tempo + 0.01, 2)
            lengths = trimmed(tempo)
    keeps = [render.keep_intervals(c, max_pause=max_pause) for c in clips]
    # a moment in the original clip -> the same moment in the trimmed (and sped up) clip
    moved = lambda keep, x: sum(max(0.0, min(b, x) - a) for a, b in keep if a < x) / tempo

    starts, scene_len, cue, t = [], [], [], 0.0
    for i, (v, sg, keep) in enumerate(zip(lengths, segs, keeps)):
        n = lead + v + hold if i == len(clips) - 1 else lead + v + gap + fade + 0.01
        starts.append(t)
        scene_len.append(n)
        cue.append([(t + lead + moved(keep, a), t + lead + moved(keep, b)) for a, b in sg])
        t += n
    total = t
    S = starts
    if L.get('text_cues'):
        texts = paragraphs((ROOT / 'social/voice' / f"{L['script']}.txt").read_text(encoding='utf-8'))
        if len(texts) != len(clips):
            raise SystemExit(f'{len(texts)} paragraphs in the script, {len(clips)} voice clips')
        q = L['cues'](lambda i, sub, end=False: S[i] + lead + moved(keeps[i], align(texts[i], segs[i], sub, end)))
    else:
        q = L['cues'](cue)
    pace = f'--trim --lead {lead} --gap {gap} --hold {hold}' + (f' --max-pause {max_pause}' if max_pause else '') \
        + (f' --tempo {tempo:.2f}' if tempo != 1.0 else '')
    r = lambda x: f'{x:.2f}'
    sep = L['sep']
    fmt = lambda v: ('−' if v < 0 else '') + f'{abs(v):,}'.replace(',', sep)
    na = 3000 + sum(a for a, _ in COSTS)
    nb = 3000 + sum(b for _, b in COSTS)

    src = (HERE / 'cost-to-serve-en.html').read_text(encoding='utf-8')
    brand = re.search(r'<div id="brand">.*?</div>', src, re.S).group(0)
    endlogo = re.search(r'<div id="endlogo">.*?</div>', src, re.S).group(0)
    names = L['rows']
    row_html = '\n'.join(
        f'    <div class="row" style="top:{136 + 76 * k}px" data-at="{r(at)}"><span>{names[k + 1]}</span>'
        f'<span class="a">{fmt(a)}</span><span class="b">{fmt(b)}</span></div>'
        for k, ((a, b), at) in enumerate(zip(COSTS, q['rows'])))
    steps_js = ',\n'.join(f'    {{ at: {r(at)}, a: {-a}, b: {-b} }}' for (a, b), at in zip(COSTS, q['rows']))
    fmt_js = '' if code == 'az' else '''
  // English number style: commas between thousands.
  window.fmt = (v) => {
    const n = Math.round(v);
    const s = Math.abs(n).toString().replace(/\\B(?=(\\d{3})+(?!\\d))/g, ',');
    return (n < 0 ? '−' : '') + s;
  };
'''
    weeks = ', '.join(f"'{w}'" for w in L['weeks'])
    bl = q['bullets']

    page = f'''<!doctype html>
<html lang="{L['lang']}">
<head>
<meta charset="utf-8">
<title>{L['title']}</title>
<link rel="stylesheet" href="fonts.css">
<link rel="stylesheet" href="engine.css">
<style>
  /* Scene 1: hook */
  .hook {{ top: 600px; font-size: 112px; line-height: 1.1; white-space: nowrap; }}
  .hook-sub {{ top: 1060px; font-size: 56px; }}
  .hook-sub span {{ display: inline-block; }}

  /* Scene 2: two customers */
  .title {{ top: 230px; font-size: 84px; line-height: 1.08; }}
  .card {{
    left: var(--x); right: var(--x); height: 400px;
    border: 1.5px solid var(--faint); border-radius: 28px;
    background: rgba(255, 255, 255, 0.035);
  }}
  .card-a {{ top: 450px; }}
  .card-b {{ top: 890px; }}
  .card h3 {{ position: absolute; left: 40px; top: 30px; margin: 0; font: 480 60px/1 var(--serif); }}
  .card .tag {{ position: absolute; right: 40px; top: 44px; font-size: 32px; color: var(--muted); }}
  .strip {{ position: absolute; left: 40px; right: 40px; top: 118px; height: 160px; display: grid; grid-template-columns: repeat(4, 1fr); }}
  .wk {{ position: relative; border-left: 1.5px dashed var(--faint); }}
  .wk:last-child {{ border-right: 1.5px dashed var(--faint); }}
  .wk span {{ position: absolute; bottom: 0; left: 0; right: 0; text-align: center; font-size: 26px; color: var(--muted); }}
  .trucks {{ position: absolute; top: 14px; left: 0; right: 0; display: flex; justify-content: center; gap: 12px; }}
  .truck {{ color: var(--text); }}
  .truck .load {{ fill: var(--sky); }}
  .card-b .truck .load {{ fill: var(--madder); }}
  .facts {{ position: absolute; left: 40px; right: 40px; top: 312px; display: flex; justify-content: space-between; font-size: 36px; }}

  /* Scene 3: where the margin goes */
  .sub {{ top: 340px; font-size: 36px; }}
  .bar-label {{ position: absolute; left: var(--x); font: 480 64px/84px var(--serif); }}
  .ghost, .fill, .neg {{ position: absolute; height: 84px; border-radius: 6px; }}
  .ghost {{ border: 2px dashed rgba(220, 230, 248, 0.28); }}
  .fill {{ background: var(--sky); }}
  .neg {{ background: var(--madder); }}
  .val {{ position: absolute; font: 560 42px/84px var(--sans); font-variant-numeric: tabular-nums; white-space: nowrap; }}
  .zero {{ position: absolute; left: 220px; top: 430px; width: 2px; height: 250px; background: rgba(220, 230, 248, 0.5); }}
  .tbl {{ top: 740px; }}
  .row {{ position: absolute; left: 0; right: 0; height: 76px; display: grid; grid-template-columns: 1fr 190px 190px; align-items: center; font-size: 40px; }}
  .row .a, .row .b {{ text-align: right; font-variant-numeric: tabular-nums; }}
  .row.head {{ font-size: 32px; color: var(--muted); height: 56px; }}
  .row.total {{ font-weight: 600; border-top: 2px solid rgba(220, 230, 248, 0.5); }}
  .note {{ top: 1380px; font-size: 30px; }}

  /* Scene 4: what to do */
  .sol-title {{ top: 420px; font-size: 96px; line-height: 1.06; }}
  .sol-sub {{ top: 545px; font-size: 52px; }}
  .sol {{ position: absolute; left: var(--x); right: var(--x); display: flex; align-items: center; gap: 30px; font-size: 50px; }}
  .sol::before {{ content: ''; flex: none; width: 44px; height: 4px; background: var(--gold); }}

  /* Scene 5: outro */
  #brand {{ gap: 0; color: #efe9dd; --logo-gold: #c2a574; }}
  #brand svg {{ width: auto; height: 86px; display: block; }}
  #endlogo {{ position: absolute; left: 170px; top: 430px; width: 740px; }}
  #endlogo svg {{ display: block; width: 100%; height: auto; overflow: visible; }}
  .end-line {{ top: 1080px; text-align: center; font-size: 44px; }}
  .end-url {{ top: 1168px; text-align: center; font-size: 48px; font-weight: 500; }}
</style>
</head>
<body>
<svg id="bg" width="1080" height="1920" viewBox="0 0 1080 1920" aria-hidden="true"></svg>

{brand}

<!-- Built by build_cost_to_serve_30.py, timed to the voiceover in social/voice/{L['script']}.txt
     read by {voice} (render with: {pace}; see social/README.md). -->

<!-- 1. Hook -->
<section class="scene" data-start="{r(S[0])}" data-end="{r(S[1])}">
  <h1 class="abs hook serif">
    <div data-at="{r(q['hook'][0] - 0.15)}">{L['hook'][0]}</div>
    <div data-at="{r(q['hook'][1] - 0.15)}">{L['hook'][1]}</div>
    <div class="gold" data-at="{r(q['hook'][2] - 0.15)}">{L['hook'][2]}</div>
  </h1>
  <p class="abs hook-sub"><span class="muted" data-at="{r(q['reason'] - 0.15)}">{L['reason']}</span><span class="gold" data-at="{r(q['term'] - 0.15)}">{L['term']}</span></p>
</section>

<!-- 2. Two customers -->
<section class="scene" data-start="{r(S[1])}" data-end="{r(S[2])}">
  <h2 class="abs title serif balance" data-at="{r(S[1] + 0.05)}">{L['customers']}</h2>

  <div class="abs card card-a" data-at="{r(q['card_a'] - 0.15)}">
    <h3>{L['a']}</h3>
    <span class="tag">{L['tag']}</span>
    <div class="strip" id="strip-a"></div>
    <div class="facts"><span>{L['facts_a'][0]}</span><span class="muted">{L['facts_a'][1]}</span></div>
  </div>

  <div class="abs card card-b" data-at="{r(q['card_b'] - 0.15)}">
    <h3>{L['b']}</h3>
    <span class="tag">{L['tag']}</span>
    <div class="strip" id="strip-b"></div>
    <div class="facts"><span>{L['facts_b'][0]}</span><span class="muted" id="pay-b">{L['facts_b'][1]}</span></div>
  </div>
</section>

<!-- 3. Where the margin goes -->
<section class="scene" data-start="{r(S[2])}" data-end="{r(S[3])}">
  <h2 class="abs title serif" data-at="{r(S[2] + 0.05)}" style="white-space:nowrap">{L['margin']}</h2>
  <p class="abs sub muted" data-at="{r(S[2] + 0.2)}">{L['per']}</p>

  <div id="bars" data-at="{r(S[2] + 0.3)}" data-dy="0">
    <div class="zero"></div>
    <span class="bar-label" style="top:440px">A</span>
    <div class="ghost" style="left:220px;top:440px;width:640px"></div>
    <div class="fill" id="fill-a" style="left:220px;top:440px"></div>
    <div class="neg" id="neg-a" style="top:440px"></div>
    <span class="val" id="val-a" style="top:440px"></span>

    <span class="bar-label" style="top:580px">B</span>
    <div class="ghost" style="left:220px;top:580px;width:640px"></div>
    <div class="fill" id="fill-b" style="left:220px;top:580px"></div>
    <div class="neg" id="neg-b" style="top:580px"></div>
    <span class="val" id="val-b" style="top:580px"></span>
  </div>

  <div class="abs tbl">
    <div class="row head" style="top:0" data-at="{r(S[2] + 0.3)}"><span></span><span class="a">A</span><span class="b">B</span></div>
    <div class="row" style="top:60px" data-at="{r(q['gross'] - 0.1)}"><span>{names[0]}</span><span class="a">{fmt(3000)}</span><span class="b">{fmt(3000)}</span></div>
{row_html}
    <div class="row total" style="top:524px" data-at="{r(q['net'] - 0.15)}"><span>{names[-1]}</span><span class="a sky">{fmt(na)}</span><span class="b madder" data-at="{r(q['net_b'] - 0.15)}" data-dy="0">{fmt(nb)}</span></div>
  </div>
  <p class="abs note muted" data-at="{r(S[2] + 0.5)}">{L['note']}</p>
</section>

<!-- 4. What to do -->
<section class="scene" data-start="{r(S[3])}" data-end="{r(S[4])}">
  <h2 class="abs sol-title serif" data-at="{r(q['fix'] - 0.15)}" style="white-space:nowrap">{L['fix']}</h2>
  <p class="abs sol-sub muted" data-at="{r(q['fix_sub'])}">{L['fix_sub']}</p>
  <p class="sol" style="top:760px" data-at="{r(bl[0] - 0.1)}">{L['bullets'][0]}</p>
  <p class="sol" style="top:880px" data-at="{r(bl[1] - 0.1)}">{L['bullets'][1]}</p>
  <p class="sol" style="top:1000px" data-at="{r(bl[2] - 0.1)}">{L['bullets'][2]}</p>
  <p class="sol" style="top:1120px" data-at="{r(bl[3] - 0.1)}">{L['bullets'][3]}</p>
</section>

<!-- 5. Outro -->
<section class="scene" data-start="{r(S[4])}" data-end="{r(total + 0.2)}" data-keep="1">
  {endlogo}
  <p class="abs end-line muted" data-at="{r(S[4] + 0.85)}">{L['end']}</p>
  <p class="abs end-url gold" data-at="{r(S[4] + 1.05)}">merideladvisory.com</p>
</section>

<script src="engine.js"></script>
<script>
  const {{ ease, prog, NS, onSeek }} = window.T;{fmt_js}
  // Trucks: A gets one full truck, B gets eight part-loaded ones.
  function truck(w, load) {{
    return `<svg class="truck" width="${{w}}" height="${{(w * 64) / 120}}" viewBox="0 0 120 64" aria-hidden="true">
      <rect x="4" y="10" width="74" height="38" rx="3" fill="none" stroke="currentColor" stroke-width="3.5"/>
      <rect x="9" y="15" width="${{(64 * load).toFixed(1)}}" height="28" rx="1.5" class="load"/>
      <path d="M78 22h18l14 13v13H78z" fill="none" stroke="currentColor" stroke-width="3.5" stroke-linejoin="round"/>
      <circle cx="26" cy="54" r="7" fill="#14213a" stroke="currentColor" stroke-width="3.5"/>
      <circle cx="96" cy="54" r="7" fill="#14213a" stroke="currentColor" stroke-width="3.5"/>
    </svg>`;
  }}
  const weeks = [{weeks}];
  function strip(id, perWeek, size, load, t0, step) {{
    const el = document.getElementById(id);
    el.innerHTML = weeks
      .map((w, i) => {{
        const items = perWeek[i]
          .map((on, k) => (on ? `<div data-at="${{(t0 + (i * perWeek[i].length + k) * step).toFixed(2)}}" data-dy="-46" data-dur="0.45">${{truck(size, load)}}</div>` : ''))
          .join('');
        return `<div class="wk"><div class="trucks">${{items}}</div><span>${{w}}</span></div>`;
      }})
      .join('');
  }}
  strip('strip-a', [[0], [1], [0], [0]], 150, 1, {r(q['truck_a'])}, 0);
  strip('strip-b', [[1, 1], [1, 1], [1, 1], [1, 1]], 84, 0.28, {r(q['trucks_b'])}, 0.13);

  // B's slow payment turns red when the voice says it.
  const payB = document.getElementById('pay-b');
  const mix = (p) => `rgb(${{[[180, 232], [192, 101], [214, 90]].map(([a, b]) => Math.round(a + (b - a) * p)).join(',')}})`;

  // Bars that lose each cost as its table row appears.
  const scale = 640 / 3000, zero = 220;
  const steps = [
{steps_js},
  ];
  function drawBar(key, v) {{
    const fill = document.getElementById('fill-' + key);
    const neg = document.getElementById('neg-' + key);
    const val = document.getElementById('val-' + key);
    fill.style.width = Math.max(v, 0) * scale + 'px';
    const n = Math.min(v, 0) * scale;
    neg.style.width = -n + 'px';
    neg.style.left = zero + n + 'px';
    val.style.left = zero + Math.max(v, 0) * scale + 22 + 'px';
    val.textContent = window.fmt(v);
    val.style.color = v < 0 ? 'var(--madder)' : 'var(--text)';
  }}

  // Outro: the Meridel mark draws itself, and the name appears underneath.
  const endSvg = document.querySelector('#endlogo svg');
  const mark = endSvg.querySelector(':scope > g');
  const merids = [...mark.querySelectorAll('path')];
  const goldMer = merids.find((p) => !p.hasAttribute('stroke-opacity'));
  const hairs = merids.filter((p) => p !== goldMer);
  const [outerRing, innerRing, point] = mark.querySelectorAll(':scope > circle');
  const [wordmark, subline] = endSvg.querySelectorAll(':scope > path');
  for (const el of [...merids, outerRing, innerRing]) {{
    el.setAttribute('pathLength', '100');
    el.style.strokeDasharray = '100';
  }}
  point.style.transformBox = 'fill-box';
  point.style.transformOrigin = 'center';
  const draw = (el, at, dur) => (el.style.strokeDashoffset = 100 * (1 - ease.inOut(prog(t0, at, dur))));
  let t0 = 0;
  const E = {r(S[4])};

  onSeek((t) => {{
    document.getElementById('brand').style.opacity = 1 - ease.inOut(prog(t, E - 0.4, 0.4));
    payB.style.color = mix(ease.inOut(prog(t, {r(q['pay_b'])}, 0.5)));

    let a = 3000, b = 3000;
    for (const s of steps) {{
      const p = ease.inOut(prog(t, s.at + 0.15, 0.7));
      a -= s.a * p; b -= s.b * p;
    }}
    drawBar('a', a); drawBar('b', b);

    t0 = t;
    draw(outerRing, E + 0.0, 0.9);
    draw(innerRing, E + 0.12, 0.9);
    hairs.forEach((p, i) => draw(p, E + 0.2 + i * 0.07, 0.6));
    draw(goldMer, E + 0.5, 0.6);
    const pop = ease.out(prog(t, E + 0.95, 0.4));
    point.style.opacity = pop;
    point.style.transform = `scale(${{(0.3 + 0.7 * pop).toFixed(3)}})`;
    const w1 = ease.out(prog(t, E + 0.25, 0.6)), w2 = ease.out(prog(t, E + 0.4, 0.6));
    wordmark.style.opacity = w1;
    wordmark.style.transform = `translateY(${{((1 - w1) * 10).toFixed(2)}}px)`;
    subline.style.opacity = w2;
    subline.style.transform = `translateY(${{((1 - w2) * 10).toFixed(2)}}px)`;
  }});

  window.DURATION = {r(total)};
  window.SCENES = {json.dumps([[round(a, 3), round(a + n, 3)] for a, n in zip(starts, scene_len)])};
  seek(0);
</script>
</body>
</html>
'''
    out = HERE / L['page']
    out.write_text(page, encoding='utf-8')
    print(f'wrote {out.relative_to(ROOT)}: {total:.2f}s, scenes start at {[round(s, 2) for s in S]}')
    print('render: python3 social/video/render.py video', out.relative_to(ROOT), f'OUT.mp4 {audio.relative_to(ROOT)}', pace)


if __name__ == '__main__':
    args = sys.argv[1:]
    if len(args) == 2 and args[0] in LANGS and args[1] not in LANGS:
        build(args[0], args[1])
    else:
        for code in args or ['en', 'az']:
            build(code)
