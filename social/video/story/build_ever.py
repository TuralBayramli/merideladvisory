"""Builds social/video/ever-given-en.html and -az.html ("True stories", story 2: the Ever Given).

Run from the repo root: python3 social/video/story/build_ever.py
base.html is the shared shell for every story from this one on; ever_shots.js holds this story's drawings.
Sources are listed in social/voice/ever-given-en.txt.
"""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE.parent
src = (OUT / 'freight-audit-en.html').read_text(encoding='utf-8')
BRAND = re.search(r'<div id="brand">(<svg.*?</svg>)</div>', src, re.S).group(1)
END = re.search(r'<div id="endlogo">(<svg.*?</svg>)</div>', src, re.S).group(1)
L = {
 'en': dict(lang='en', title='One ship blocked the Suez Canal', tape='True stories', follow='Follow for the next true story',
  place='Egypt, March 2021', head=[['1 ship', 232], ['blocked the', 178], ['Suez Canal', 196]], tower='Eiffel Tower', ship='Ever Given',
  asia='Asia', eu='Europe', suez='Suez', me='Me', todo=['Everything I have', 'to do today'],
  wait='ships waiting', waitd='both ends of the canal, 29 March 2021', gnome=['Sorry,', "I'm late"], box='CHAIR', bag='COFFEE',
  lesson=[['Any route', 236], ['can close', 236], ['without', 236], ['warning', 236]], only='only via Suez', stock='safety stock', r1='Route 1', r2='Route 2',
  ask=[['What would', 210], ['you', 300], ['run out of', 226], ['first?', 300]],
  cues=dict(block='1|blocked the Suez', long='1|It was longer', side='1|and it was stuck', ship='2|The Ever Given', wind='2|Early in the', hit='2|it ran into', pct='2|About twelve', stop='2|Now, nothing',
   dig='3|One small digger', net='3|and the whole', q='3|On both sides', more='3|more than four', a='3|Furniture', b='3|coffee', c='3|even garden',
   six='4|After six', free='4|pulled it free', lesson='4|The lesson', any='4|Any route', know='4|Know which', keep='4|Keep safety', second='4|and have a second', ask='4|What would', end='5|Meridel'),
  caps=[('1|In March', '', ''), ('1|It was longer', 'It was longer than the Eiffel Tower', ''), ('1|and it was stuck', 'and stuck sideways', ''),
   ('2|The Ever Given', 'The Ever Given, on its way from Asia to Europe', ''), ('2|Early in the', 'Early morning, strong wind', ''), ('2|it ran into', 'It ran into the bank', ''),
   ('2|About twelve', 'goes through this canal', ''), ('2|Now, nothing', 'Now nothing could pass', ''),
   ('3|One small digger', 'One small digger started to dig', 'dark'), ('3|and the whole', 'and the whole internet laughed', 'dark'), ('3|On both sides', '', ''),
   ('3|Furniture', 'Furniture,', ''), ('3|coffee', 'coffee,', 'dark'), ('3|even garden', 'even garden gnomes were late', ''),
   ('4|After six', 'After six days, tugboats and a high tide', ''), ('4|pulled it free', 'pulled it free', ''), ('4|The lesson', '', ''),
   ('4|Know which', 'Know what comes only one way', ''), ('4|Keep safety', 'Keep safety stock for it', ''), ('4|and have a second', 'Have a second route ready', ''), ('4|What would', '', '')]),
 'az': dict(lang='az', title='Bir gəmi Süveyş kanalını bağladı', tape='Olmuş hadisə', follow='Növbəti hadisə üçün izləyin',
  place='Misir, mart 2021', head=[['1 gəmi', 232], ['Süveyş kanalını', 142], ['bağladı', 200]], tower='Eyfel qülləsi', ship='Ever Given',
  asia='Asiya', eu='Avropa', suez='Süveyş', me='Mən', todo=['Bu gün görməli', 'olduğum işlər'],
  wait='gəmi gözləyirdi', waitd='kanalın hər iki tərəfində, 29 mart 2021', gnome=['Bağışlayın,', 'gecikdim'], box='KRESLO', bag='QƏHVƏ',
  lesson=[['İstənilən yol', 178], ['xəbərdarlıqsız', 160], ['bağlana', 236], ['bilər', 236]], only='yalnız Süveyşlə', stock='sığorta ehtiyatı', r1='1-ci yol', r2='2-ci yol',
  ask=[['Bəs sizdə', 230], ['ilk olaraq', 220], ['nə', 320], ['bitərdi?', 250]],
  cues=dict(block='1|bir gəmi', long='1|Gəmi Eyfel', side='1|kanalda köndələn', ship='2|Ever Given', wind='2|Səhər tezdən', hit='2|sahilə çırpıldı', pct='2|Dünya ticarətinin', stop='2|İndi isə',
   dig='3|Kiçik bir', net='3|və bütün', q='3|Hər iki', more='3|dörd yüzdən', a='3|Mebel', b='3|qəhvə', c='3|hətta bağça',
   six='4|Altı gündən', free='4|onu azad', lesson='4|Nəticə', any='4|İstənilən yol', know='4|Hansı malların', keep='4|Onlar üçün', second='4|və ikinci', ask='4|Bəs sizdə', end='5|Meridel'),
  caps=[('1|İki min', '', ''), ('1|Gəmi Eyfel', 'Gəmi Eyfel qülləsindən uzun idi', ''), ('1|kanalda köndələn', 'və kanalda köndələn qalmışdı', ''),
   ('2|Ever Given', 'Ever Given Asiyadan Avropaya gedirdi', ''), ('2|Səhər tezdən', 'Səhər tezdən, güclü külək', ''), ('2|sahilə çırpıldı', 'Gəmi sahilə çırpıldı', ''),
   ('2|Dünya ticarətinin', 'bu kanaldan keçir', ''), ('2|İndi isə', 'İndi isə heç kim keçə bilmirdi', ''),
   ('3|Kiçik bir', 'Kiçik bir ekskavator qazmağa başladı', 'dark'), ('3|və bütün', 'və bütün internet güldü', 'dark'), ('3|Hər iki', '', ''),
   ('3|Mebel', 'Mebel,', ''), ('3|qəhvə', 'qəhvə,', 'dark'), ('3|hətta bağça', 'hətta bağça cırtdanları da gecikdi', ''),
   ('4|Altı gündən', 'Altı gündən sonra yedək gəmiləri və qabarma', ''), ('4|onu azad', 'onu azad etdi', ''), ('4|Nəticə', '', ''),
   ('4|Hansı malların', 'Yalnız bir yolla gələn malları bilin', ''), ('4|Onlar üçün', 'Onlar üçün ehtiyat saxlayın', ''), ('4|və ikinci', 'İkinci yolu hazır saxlayın', ''), ('4|Bəs sizdə', '', '')]),
}
tpl = (HERE / 'base.html').read_text(encoding='utf-8').replace('%SHOTS%', (HERE / 'ever_shots.js').read_text(encoding='utf-8'))
for k, d in L.items():
    h = tpl.replace('%LANG%', d['lang']).replace('%TITLE%', d['title']).replace('%TAPE%', d['tape']).replace('%FOLLOW%', d['follow'])
    h = h.replace('%BRAND%', BRAND).replace('%END%', END.replace('d-in', 'e-in').replace('d-gap', 'e-gap')).replace('%DATA%', (HERE / 'world_map.json').read_text())
    # Cues must be literal in the page, so time_to_voice.py finds them.
    h = h.replace('%CUES%', ', '.join(f"{n}: T.cue('{c}')" for n, c in d['cues'].items()))
    h = h.replace('%CAPS%', ', '.join(f"[T.cue('{c}'), {json.dumps(t, ensure_ascii=False)}, '{x}']" for c, t, x in d['caps']))
    h = h.replace('%L%', json.dumps({n: v for n, v in d.items() if n not in ('cues', 'caps')}, ensure_ascii=False))
    (OUT / f'ever-given-{k}.html').write_text(h, encoding='utf-8')
    print('built', f'ever-given-{k}.html')
