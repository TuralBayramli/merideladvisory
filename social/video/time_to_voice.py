"""Time a video page to its voiceover.

  python3 social/video/time_to_voice.py PAGE SCRIPT VOICE [--target SECONDS]
                                        [--lead 0.2] [--gap 0.1] [--hold 1.4] [--max-pause 0.4]

PAGE is a page in social/video/ whose scenes (the .scene elements, in order) match the
paragraphs of social/voice/SCRIPT.txt, read by the voice in social/audio/SCRIPT/VOICE/.
Elements say when they appear with data-cue="2|words" (when paragraph 2 reaches those
words; "2|words|end" for when it finishes them) or data-rel="0.3" (seconds after their
scene starts), and the page's script asks T.cue('2|words') (see timing.js).

This writes window.TIMING into the page: each scene lasts as long as its paragraph needs
(with the pauses below) and each cue sits where the voice says its words (sentences are
matched to the voice's pauses, then words placed inside them by their syllables). Videos
take as long as the voice needs; only with --target is the voice sped up, just enough to
stay under that many seconds. It prints the render command, which uses the same pauses.
Run it again whenever the voice or the script changes.
"""
import argparse
import json
import math
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import render  # noqa: E402
from build_cost_to_serve_30 import paragraphs, segments  # noqa: E402

VOWELS = set('aeəıioöuüyAEƏIİOÖUÜY')
WORD = re.compile(r'[^\W\d_]+|\d+')
PUNCT = re.compile(r'[.,?!:;—]')


def units(word, lang='az'):
    """Rough syllable count. Letters of an abbreviation (FTL, AZN) are said one by one; in English
    a run of vowels is one syllable and a final silent e is none; in Azerbaijani every vowel counts."""
    if word.isdigit():
        return 2 * len(word)
    if word.isupper() and 1 < len(word) <= 5:
        return len(word)
    if lang.startswith('en'):
        w = word.lower()
        n = len(re.findall(r'[aeiouy]+', w))
        if w.endswith('e') and n > 1 and not w.endswith(('le', 'ee')):
            n -= 1
        return n or 1
    return sum(ch in VOWELS for ch in word) or 1


def align(text, segs, sub, end=False, lang='az'):
    """When, in the clip, the voice reaches the start (or end) of `sub` in `text`.

    The text is split into phrases at punctuation, and the breaks between phrases are matched
    to the pauses in the voice (in order, by where the syllables say they should fall). A word
    is then placed by its syllables inside its own phrase, so it never jumps across a pause."""
    off = text.find(sub)
    if off < 0:
        raise SystemExit(f'"{sub}" is not in the script paragraph: {text}')
    if end:
        off += len(sub)
    words = [(m.start(), m.end(), units(m.group(), lang)) for m in WORD.finditer(text)]
    total_units = sum(u for *_, u in words)
    # Phrase breaks: text offsets right after punctuation that has a word after it.
    breaks = sorted({m.end() for m in PUNCT.finditer(text) if any(w0 >= m.end() for w0, *_ in words)})
    before = lambda o: sum(u for w0, _, u in words if w0 < o)
    speech, spoken = 0.0, []
    for a0, b0 in segs:
        spoken.append((speech, a0, b0))
        speech += b0 - a0
    expect = [speech * before(o) / total_units for o in breaks]          # speech-only time of each break
    pauses = [done + (b0 - a0) for done, a0, b0 in spoken[:-1]]          # speech-only time of each pause
    # Match breaks to pauses in order (an edit-distance table): a break may have no pause, and a
    # pause may belong to no break (a breath), each for a small cost.
    NB, NP = len(expect), len(pauses)
    MISS_B, MISS_P = 0.45, 0.2
    cost = [[0.0] * (NP + 1) for _ in range(NB + 1)]
    step = [[None] * (NP + 1) for _ in range(NB + 1)]
    for i in range(NB + 1):
        for k in range(NP + 1):
            if i == k == 0:
                continue
            opts = []
            if i and k:
                opts.append((cost[i - 1][k - 1] + abs(expect[i - 1] - pauses[k - 1]), 'match'))
            if i:
                opts.append((cost[i - 1][k] + MISS_B, 'break'))
            if k:
                opts.append((cost[i][k - 1] + MISS_P, 'pause'))
            cost[i][k], step[i][k] = min(opts)
    match, i, k = {}, NB, NP
    while i or k:
        how = step[i][k]
        if how == 'match':
            match[i - 1] = k - 1
            i, k = i - 1, k - 1
        elif how == 'break':
            i -= 1
        else:
            k -= 1
    # Speech-only start and end of the phrase that holds `off`, and its syllables.
    j = sum(1 for o in breaks if o <= off) if not end else sum(1 for o in breaks if o < off)
    lo_off = breaks[j - 1] if j else 0
    hi_off = breaks[j] if j < NB else len(text)
    lo = (pauses[match[j - 1]] if (j - 1) in match else expect[j - 1]) if j else 0.0
    hi = (pauses[match[j]] if j in match else expect[j]) if j < NB else speech
    u_lo, u_hi = before(lo_off), before(hi_off)
    if end and off >= max((w1 for w0, w1, _ in words if w0 < hi_off), default=off):
        goal = hi                                                        # the end of its phrase
    else:
        goal = lo + (hi - lo) * ((before(off) - u_lo) / (u_hi - u_lo) if u_hi > u_lo else 0)
    # Speech-only time -> clip time. A phrase that starts after a matched pause starts when the voice resumes.
    if not end and before(off) == u_lo and j and (j - 1) in match:
        return spoken[match[j - 1] + 1][1]
    if end and goal == hi and j < NB and j in match:
        return spoken[match[j]][2]
    for done, a0, b0 in spoken:
        if goal <= done + (b0 - a0) + 1e-9:
            return a0 + max(0.0, goal - done)
    return segs[-1][1]

CUE = re.compile(r'''data-cue=["']([^"']+)["']|T\.cue\(\s*["']([^"']+)["']\s*\)''')
BLOCK = re.compile(r'<script id="timing">.*?</script>\n', re.S)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('page')
    ap.add_argument('script')
    ap.add_argument('voice')
    ap.add_argument('--target', type=float, default=None, help='longest the video may be, in seconds (speeds the voice up)')
    ap.add_argument('--lead', type=float, default=0.2)
    ap.add_argument('--gap', type=float, default=0.1)
    ap.add_argument('--hold', type=float, default=1.4)
    ap.add_argument('--max-pause', type=float, default=0.4)
    a = ap.parse_args()

    page = Path(a.page)
    html = page.read_text(encoding='utf-8')
    audio = ROOT / 'social/audio' / a.script / a.voice
    clips = sorted([*audio.glob('p*.mp3'), *audio.glob('p*.wav')])
    script_text = (ROOT / 'social/voice' / f'{a.script}.txt').read_text(encoding='utf-8')
    texts = paragraphs(script_text)
    m = re.search(r'^#\s*lang:\s*(\S+)', script_text, re.M)
    lang = m.group(1) if m else 'az-AZ'
    n_scenes = len(re.findall(r'<section class="scene\b', html))
    if not clips:
        raise SystemExit(f'no voice clips in {audio.relative_to(ROOT)}')
    if not len(clips) == len(texts) == n_scenes:
        raise SystemExit(f'{n_scenes} scenes on the page, {len(texts)} paragraphs in the script, {len(clips)} voice clips')

    segs = [segments(c) for c in clips]
    fade = render.FADE
    overhead = (len(clips) - 1) * (a.lead + a.gap + fade + 0.01) + a.lead + a.hold

    def trimmed(tempo):
        with tempfile.TemporaryDirectory() as tmp:
            return [render.audio_length(t) for t in render.trim_clips(clips, Path(tmp), max_pause=a.max_pause, tempo=tempo)]

    tempo, lengths = 1.0, trimmed(1.0)
    if a.target and sum(lengths) + overhead > a.target:
        tempo = math.ceil(sum(lengths) / (a.target - overhead) * 100) / 100
        lengths = trimmed(tempo)
        while sum(lengths) + overhead > a.target:
            tempo = round(tempo + 0.01, 2)
            lengths = trimmed(tempo)
    keeps = [render.keep_intervals(c, max_pause=a.max_pause) for c in clips]
    moved = lambda keep, x: sum(max(0.0, min(b, x) - s) for s, b in keep if s < x) / tempo

    scenes, starts, t = [], [], 0.0
    for i, v in enumerate(lengths):
        n = a.lead + v + a.hold if i == len(lengths) - 1 else a.lead + v + a.gap + fade + 0.01
        starts.append(t)
        scenes.append([round(t, 3), round(t + n, 3)])
        t += n

    cues = {}
    for m in CUE.finditer(html):
        name = m.group(1) or m.group(2)
        if name in cues:
            continue
        num, _, rest = name.partition('|')
        words, _, end = rest.partition('|')
        i = int(num) - 1
        if not 0 <= i < len(texts):
            raise SystemExit(f'cue "{name}": there is no paragraph {num}')
        x = align(texts[i], segs[i], words, end == 'end', lang)
        cues[name] = round(starts[i] + a.lead + moved(keeps[i], x), 3)

    pace = (f'--trim --lead {a.lead} --gap {a.gap} --hold {a.hold} --max-pause {a.max_pause}'
            + (f' --tempo {tempo:.2f}' if tempo != 1.0 else ''))
    voice_dir = audio.relative_to(ROOT)
    timing = {'voice': str(voice_dir), 'render': pace, 'scenes': scenes, 'total': round(t, 3), 'cues': cues}
    block = ('<script id="timing">window.TIMING = '
             + json.dumps(timing, ensure_ascii=False, indent=1).replace('\n', '\n  ') + ';</script>\n')
    if BLOCK.search(html):
        html = BLOCK.sub(lambda _: block, html, count=1)
    elif '<script src="engine.js"></script>' in html:
        html = html.replace('<script src="engine.js"></script>', block + '<script src="engine.js"></script>', 1)
    else:
        raise SystemExit('the page has no <script src="engine.js"></script> to put the timing before')
    page.write_text(html, encoding='utf-8')
    print(f'timed {page.name} to {voice_dir}: {t:.2f}s, {len(cues)} cues, voice tempo {tempo:.2f}')
    print(f'render: python3 social/video/render.py video {page.relative_to(ROOT) if page.is_absolute() else page} '
          f'OUT.mp4 {voice_dir} {pace}')


if __name__ == '__main__':
    main()
