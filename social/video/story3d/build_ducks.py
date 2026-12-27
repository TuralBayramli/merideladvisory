"""Builds social/video/rubber-ducks-en.html and -az.html ("True stories", story 3, first one in 3D).

Run from the repo root: python3 social/video/story3d/build_ducks.py
base3d.html is the shell for 3D stories, kit.js the models, ducks_shots.js this story. Sources: social/voice/rubber-ducks-en.txt.
"""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE.parent
src = (OUT / 'freight-audit-en.html').read_text(encoding='utf-8')
BRAND = re.search(r'<div id="brand">(<svg.*?</svg>)</div>', src, re.S).group(1)
END = re.search(r'<div id="endlogo">(<svg.*?</svg>)</div>', src, re.S).group(1)
AMB = '#ffc414'
L = {
 'en': dict(lang='en', title='28,800 bath toys lost at sea', tape='True stories', follow='Follow for the next true story', place='Pacific Ocean, January 1992',
  head=[['28,800', 250, AMB], ['bath toys', 190], ['lost at sea', 190]], months='10 months', lost='containers lost at sea', lostd='in 2025, World Shipping Council',
  loss='Your loss', pays=['Carrier', 'pays'], ask=[['Who insures', 196], ['your cargo?', 206]], you='You?', sup=['Your', 'supplier?'],
  cues=dict(fall='1|threw twelve', one='1|One of them', num='1|Twenty-eight', d='1|ducks', tu='1|turtles', fr='1|frogs', be='1|beavers',
   sink='2|but the toys', holes='2|They had no', away='2|so they just', ten='2|Ten months', land='2|the first ones',
   use='3|They used', years='3|And for years', num4='4|almost one thousand', carrier='4|And the carrier', before='4|So before', who='4|Who insures', you='4|you or', end='5|Meridel'),
  caps=[('1|In January', '', ''), ('1|One of them', 'One was full of bath toys', ''), ('1|Twenty-eight', '', ''), ('1|ducks', 'ducks, turtles,', ''), ('1|frogs', 'frogs and beavers', ''),
   ('2|The container', 'The container opened', ''), ('2|but the toys', 'but the toys did not sink', ''), ('2|They had no', 'No holes, no water inside', ''), ('2|so they just', 'so they just floated away', ''),
   ('2|Ten months', 'from the storm to the first beach', ''), ('2|the first ones', 'The first ones landed in Alaska', ''),
   ('3|Scientists', 'Scientists loved it', ''), ('3|They used', 'The toys showed how ocean currents move', ''), ('3|And for years', 'For years, people kept finding them', ''),
   ('4|It still', 'It still happens', ''), ('4|And the carrier', 'The carrier pays only a limited amount', ''), ('4|So before', 'Before you ship, ask:', ''), ('4|Who insures', '', '')]),
 'az': dict(lang='az', title='28 800 oyuncaq okeanda itdi', tape='Olmuş hadisə', follow='Növbəti hadisə üçün izləyin', place='Sakit okean, yanvar 1992',
  head=[['28 800', 250, AMB], ['oyuncaq', 196], ['okeanda itdi', 176]], months='10 ay', lost='konteyner dənizdə itdi', lostd='2025-ci ildə, World Shipping Council',
  loss='Zərəriniz', pays=['Daşıyıcı', 'ödəyir'], ask=[['Yükü kim', 220], ['sığortalayır?', 196]], you='Siz?', sup=['Təchizatçı?'],
  cues=dict(fall='1|on iki konteyneri', one='1|Onlardan biri', num='1|iyirmi səkkiz', d='1|ördək', tu='1|tısbağa', fr='1|qurbağa', be='1|qunduz',
   sink='2|amma oyuncaqlar', holes='2|Onların deşiyi', away='2|ona görə də', ten='2|On ay', land='2|ilk oyuncaqlar',
   use='3|Onlar oyuncaqların', years='3|İnsanlar isə', num4='4|min beş yüzə', carrier='4|Daşıyıcı isə', before='4|Ona görə yük', who='4|yükü kim', you='4|siz, yoxsa', end='5|Meridel'),
  caps=[('1|Min doqquz', '', ''), ('1|Onlardan biri', 'Biri vanna oyuncaqları ilə dolu idi', ''), ('1|iyirmi səkkiz', '', ''), ('1|ördək', 'ördək, tısbağa,', ''), ('1|qurbağa', 'qurbağa və qunduz', ''),
   ('2|Konteyner açıldı', 'Konteyner açıldı', ''), ('2|amma oyuncaqlar', 'amma oyuncaqlar batmadı', ''), ('2|Onların deşiyi', 'Deşik yoxdur, su da girmir', ''), ('2|ona görə də', 'ona görə üzüb getdilər', ''),
   ('2|On ay', 'fırtınadan ilk sahilə qədər', ''), ('2|ilk oyuncaqlar', 'İlk oyuncaqlar Alyaskaya çıxdı', ''),
   ('3|Alimlər', 'Alimlər çox sevindi', ''), ('3|Onlar oyuncaqların', 'Oyuncaqlar okean axınlarını göstərdi', ''), ('3|İnsanlar isə', 'İnsanlar illərlə onları tapdı', ''),
   ('4|Bu, indi', 'Bu, indi də baş verir', ''), ('4|Daşıyıcı isə', 'Daşıyıcı yalnız məhdud hissəni ödəyir', ''), ('4|Ona görə yük', 'Yük yola çıxmazdan əvvəl soruşun:', ''), ('4|yükü kim', '', '')]),
}
tpl = (HERE / 'base3d.html').read_text(encoding='utf-8').replace('%SHOTS%', (HERE / 'ducks_shots.js').read_text(encoding='utf-8')).replace(', D = %DATA%', '')
for k, d in L.items():
    h = tpl.replace('%LANG%', d['lang']).replace('%TITLE%', d['title']).replace('%TAPE%', d['tape']).replace('%FOLLOW%', d['follow'])
    h = h.replace('%BRAND%', BRAND).replace('%END%', END.replace('d-in', 'e-in').replace('d-gap', 'e-gap'))
    # Cues must be literal in the page, so time_to_voice.py finds them.
    h = h.replace('%CUES%', ', '.join(f"{n}: T.cue('{c}')" for n, c in d['cues'].items()))
    h = h.replace('%CAPS%', ', '.join(f"[T.cue('{c}'), {json.dumps(t, ensure_ascii=False)}, '{x}']" for c, t, x in d['caps']))
    h = h.replace('%L%', json.dumps({n: v for n, v in d.items() if n not in ('cues', 'caps')}, ensure_ascii=False))
    (OUT / f'rubber-ducks-{k}.html').write_text(h, encoding='utf-8')
    print('built', f'rubber-ducks-{k}.html')
