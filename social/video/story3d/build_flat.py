"""Builds social/video/flat-pack-en.html and -az.html ("True stories", story 4).

Run from the repo root: python3 social/video/story3d/build_flat.py
base3d.html is the shell for 3D stories, kit.js the models, flat_shots.js this story. Sources: social/voice/flat-pack-en.txt.
"""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE.parent
src = (OUT / 'freight-audit-en.html').read_text(encoding='utf-8')
BRAND = re.search(r'<div id="brand">(<svg.*?</svg>)</div>', src, re.S).group(1)
END = re.search(r'<div id="endlogo">(<svg.*?</svg>)</div>', src, re.S).group(1)
INK, RED = '#1d1206', '#e3271a'
L = {
 'en': dict(lang='en', title='The table that lost its legs', tape='True stories', follow='Follow for the next true story', place='Sweden, the 1950s',
  head=[['The table', 200, INK], ['that lost', 200, INK], ['its legs', 240, RED]], noinv="didn't invent the flat pack", noinvz=88, air='Mostly air', airz=200,
  youpay='You pay for', forair='the air too', forairz=176, stack='Flat boxes stack', stackz=150, hate=['We hate', 'AIR', 200, 330], halfn='Half the size', halfz=190, trucks='fewer trucks a year', trucksz=106, pct='−14%',
  ask=[['What are you', 170], ['paying for?', 190]], goods='Goods?', airq='Air?', goodsz=130,
  cues=dict(studio='1|had to take', nofit='1|But the table', idea='1|So he had', legs='1|Why not', off='1|take off', ikea='2|IKEA. It', noinv='2|It did not', prob='2|A table with', legson='2|legs on', air='2|mostly air', pay='2|and in a truck', payw='2|you pay',
   flat='2|Flat boxes', hate0='2|At IKEA they', hate='2|We hate', sofa='3|with a sofa', box='3|The new box', half='3|half the', num='3|Seven thousand', year='3|fewer trucks', price='3|And the price', pct='3|by fourteen',
   look='4|look inside', small='4|A smaller box', stack='4|or a better', ask='4|What are you', goods='4|goods or', airq='4|air?', end='5|Meridel'),
  caps=[('1|Sweden', '', ''), ('1|A man from', 'A small furniture company', ''), ('1|had to take', 'The table had to get to a photo studio', ''), ('1|But the table', 'It did not fit in the car', ''), ('1|So he had', 'Then, a simple idea', ''), ('1|Why not', 'Why not take off the legs?', ''),
   ('2|The company', '', ''), ('2|but it understood', 'but it understood the real problem', ''), ('2|A table with', 'A table with its legs on', ''), ('2|and in a truck', '', ''), ('2|Flat boxes', '', ''), ('2|and fewer', 'and fewer tables break', ''), ('2|At IKEA they', 'A saying at IKEA', ''), ('2|We hate', '', ''),
   ('3|In twenty', '', ''), ('3|they did it', 'They did it again, with a sofa', 'dark'), ('3|The new box', 'The new box', ''), ('3|half the', '', ''), ('3|Seven thousand', '', ''), ('3|And the price', 'The price of the sofa fell', ''),
   ('4|So before', 'Before you ask for a cheaper rate,', ''), ('4|look inside', 'look inside your own truck', ''), ('4|A smaller box', 'A smaller box,', ''), ('4|or a better', 'a better way to stack', ''), ('4|can save', 'can save more than a discount', ''), ('4|What are you', '', '')]),
 'az': dict(lang='az', title='Ayaqları çıxarılan masa', tape='Olmuş hadisə', follow='Növbəti hadisə üçün izləyin', place='İsveç, 1950-ci illər',
  head=[['Ayaqları', 220, INK], ['çıxarılan', 220, INK], ['masa', 250, RED]], noinv='bunu icad etməyib', noinvz=110, air='Çoxu havadır', airz=180,
  youpay='Siz havanın da', forair='pulunu ödəyirsiniz', forairz=132, stack='Yastı qutular yığılır', stackz=124, hate=['Biz havaya', 'nifrət edirik', 190, 200], halfn='2 dəfə kiçik', halfz=190, trucks='yük maşını az, hər il', trucksz=110, pct='−14%',
  ask=[['Nəyin pulunu', 176], ['ödəyirsiniz?', 190]], goods='Malın?', airq='Havanın?', goodsz=124,
  cues=dict(studio='1|masanı foto', nofit='1|Amma masa', idea='1|Ağlına sadə', legs='1|bəlkə ayaqlarını', off='1|çıxaraq', ikea='2|IKEA idi', noinv='2|Yastı qablaşdırmanı', prob='2|Ayaqları üstündə', legson='2|olan masanın', air='2|çoxu havadır', pay='2|Yük maşınında', payw='2|siz o havanın',
   flat='2|Yastı qutular', hate0='2|IKEA-da belə', hate='2|biz havaya', sofa='3|divanda', box='3|Yeni qutu', half='3|iki dəfə', num='3|yeddi min', year='3|yük maşını az', price='3|Divanın qiyməti', pct='3|on dörd',
   look='4|öz yük', small='4|Daha kiçik', stack='4|daha yaxşı', ask='4|Siz nəyin', goods='4|malın', airq='4|havanın', end='5|Meridel'),
  caps=[('1|İsveç', '', ''), ('1|Kiçik bir', 'Kiçik bir mebel şirkəti', ''), ('1|masanı foto', 'Masa foto studiyasına getməlidir', ''), ('1|Amma masa', 'Amma avtomobilə sığmır', ''), ('1|Ağlına sadə', 'Sadə bir fikir gəldi', ''), ('1|bəlkə ayaqlarını', 'Bəlkə ayaqlarını çıxaraq?', ''),
   ('2|Bu şirkət', '', ''), ('2|amma əsas', 'amma əsas problemi gördü', ''), ('2|Ayaqları üstündə', 'Ayaqları üstündə olan masa', ''), ('2|Yük maşınında', '', ''), ('2|Yastı qutular', '', ''), ('2|masalar da', 'masalar da az zədələnir', ''), ('2|IKEA-da belə', 'IKEA-da belə deyirlər', ''), ('2|biz havaya', '', ''),
   ('3|İki min', '', ''), ('3|eyni üsulu', 'Eyni üsulu divanda sınadılar', 'dark'), ('3|Yeni qutu', 'Yeni qutu', ''), ('3|iki dəfə', '', ''), ('3|İldə yeddi', '', ''), ('3|Divanın qiyməti', 'Divanın qiyməti ucuzlaşdı', ''),
   ('4|Ona görə', 'Endirim istəməzdən əvvəl', ''), ('4|öz yük', 'öz yük maşınınızın içinə baxın', ''), ('4|Daha kiçik', 'Daha kiçik qutu,', ''), ('4|daha yaxşı', 'daha yaxşı yığım', ''), ('4|endirimdən çox', 'endirimdən çox qənaət edə bilər', ''), ('4|Siz nəyin', '', '')]),
}
tpl = (HERE / 'base3d.html').read_text(encoding='utf-8').replace('%SHOTS%', (HERE / 'flat_shots.js').read_text(encoding='utf-8')).replace(', D = %DATA%', '')
for k, d in L.items():
    h = tpl.replace('%LANG%', d['lang']).replace('%TITLE%', d['title']).replace('%TAPE%', d['tape']).replace('%FOLLOW%', d['follow'])
    h = h.replace('%BRAND%', BRAND).replace('%END%', END.replace('d-in', 'e-in').replace('d-gap', 'e-gap'))
    # Cues must be literal in the page, so time_to_voice.py finds them.
    h = h.replace('%CUES%', ', '.join(f"{n}: T.cue('{c}')" for n, c in d['cues'].items()))
    h = h.replace('%CAPS%', ', '.join(f"[T.cue('{c}'), {json.dumps(t, ensure_ascii=False)}, '{x}']" for c, t, x in d['caps']))
    h = h.replace('%L%', json.dumps({n: v for n, v in d.items() if n not in ('cues', 'caps')}, ensure_ascii=False))
    (OUT / f'flat-pack-{k}.html').write_text(h, encoding='utf-8')
    print('built', f'flat-pack-{k}.html')
