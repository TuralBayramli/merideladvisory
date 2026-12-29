"""Builds social/video/new-year-2027-en.html and -az.html: the New Year greeting (31 December 2026).

Run from the repo root: python3 social/video/story3d/build_newyear.py
base3d.html is the shell for 3D stories, here with three scenes instead of five; the logo comes in over the last picture.
"""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE.parent
src = (OUT / 'freight-audit-en.html').read_text(encoding='utf-8')
BRAND = re.search(r'<div id="brand">(<svg.*?</svg>)</div>', src, re.S).group(1)
END = re.search(r'<div id="endlogo">(<svg.*?</svg>)</div>', src, re.S).group(1)
L = {
 'en': dict(lang='en', title='Happy New Year 2027',
  head=[['2026 is', 230], ['almost', 230], ['delivered', 230]], greet=[['Happy', 200], ['New Year!', 200]],
  cues=dict(thank='1|Thank', goods='2|may your goods', shelves='2|your shelves', costs='2|and your costs', happy='2|Happy'),
  caps=[('1|Thank', 'Thank you for being with us', 'dark'), ('2|In twenty', 'In 2027, may your goods', 'dark'), ('2|arrive', 'arrive on time', 'dark'), ('2|your shelves', 'your shelves stay full', ''), ('2|and your costs', 'and your costs stay low', ''), ('2|Happy', '', '')]),
 'az': dict(lang='az', title='Yeni iliniz mübarək', 
  head=[['Köhnə ili', 230], ['yola', 230], ['salırıq', 230]], greet=[['Həmrəylik Gününüz və', 92], ['yeni iliniz', 170], ['mübarək!', 170]],
  cues=dict(thank='1|Bu il', goods='2|yükünüz', shelves='2|rəfləriniz', costs='2|xərcləriniz', happy='2|Həmrəylik'),
  caps=[('1|Bu il', 'Bizimlə olduğunuz üçün təşəkkür edirik', 'dark'), ('2|Yeni ildə', 'Yeni ildə yükünüz vaxtında çatsın', 'dark'), ('2|rəfləriniz', 'rəfləriniz dolu', ''), ('2|xərcləriniz', 'xərcləriniz az olsun', ''), ('2|Həmrəylik', '', '')]),
}
def sub(s, a, b):
    assert a in s, a
    return s.replace(a, b)
tpl = (HERE / 'base3d.html').read_text(encoding='utf-8')
sec = '<section class="scene" data-fade="0.01" data-keep="1" id="S%d">'
tpl = sub(tpl, sec % 3 + '</section>\n' + sec % 4 + '</section>\n', '')
tpl = re.sub(re.escape(sec % 5) + r'.*?</section>', lambda _: sec % 3 + '\n  <div id="endlogo" style="left:370px;top:1465px;width:340px;z-index:3;color:#14213a;--logo-gold:#8a6a35">%END%</div>\n</section>', tpl, flags=re.S)
tpl = sub(tpl, '.cap.dark{text-shadow:none}', '.cap.dark{text-shadow:none;color:#14213a}#endlogo svg > path:first-of-type,#endlogo svg > g > circle:last-of-type{fill:#14213a!important}')
tpl = sub(sub(tpl, 'S(5)[0]', 'S(3)[0]'), 'n <= 4', 'n <= 2')
# The last picture runs on under the logo: no cut, flash or thud there
tpl = sub(tpl, 'shots.map((s) => s.from).filter', 'shots.filter((s) => !s.soft).map((s) => s.from).filter')
tpl = sub(tpl, 'window.SHOTS = shots.map', 'window.SHOTS = shots.filter((s) => !s.soft).map')
tpl = sub(tpl, '(s.from > .1 ? 1 : 0)', '(s.from > .1 && !s.soft ? 1 : 0)')
tpl = tpl.replace('%SHOTS%', (HERE / 'newyear_shots.js').read_text(encoding='utf-8')).replace(', D = %DATA%', '')
for k, d in L.items():
    h = tpl.replace('%LANG%', d['lang']).replace('%TITLE%', d['title'])
    h = h.replace('%BRAND%', BRAND).replace('%END%', END.replace('d-in', 'e-in').replace('d-gap', 'e-gap'))
    h = h.replace('%CUES%', ', '.join(f"{n}: T.cue('{c}')" for n, c in d['cues'].items()))
    h = h.replace('%CAPS%', ', '.join(f"[T.cue('{c}'), {json.dumps(t, ensure_ascii=False)}, '{x}']" for c, t, x in d['caps']))
    h = h.replace('%L%', json.dumps({n: v for n, v in d.items() if n not in ('cues', 'caps')}, ensure_ascii=False))
    (OUT / f'new-year-2027-{k}.html').write_text(h, encoding='utf-8')
    print('built', f'new-year-2027-{k}.html')
