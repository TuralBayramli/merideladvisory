"""Builds social/video/kfc-chicken-en.html and -az.html ("True stories", story 1: KFC runs out of chicken).

Run from the repo root: python3 social/video/story/build_kfc.py
Then time_to_voice.py on each page, stills, render.py and add_music.py as for every video.
Edit template.html here, never the two built pages. Sources are listed in social/voice/kfc-chicken-en.txt.
"""
import json, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
OUT = HERE.parent
src = (OUT / 'freight-audit-en.html').read_text(encoding='utf-8')
BRAND = re.search(r'<div id="brand">(<svg.*?</svg>)</div>', src, re.S).group(1)
END = re.search(r'<div id="endlogo">(<svg.*?</svg>)</div>', src, re.S).group(1)
UK = (HERE / 'uk_map.json').read_text()

# Cue = the words in the voice script where a shot or caption starts. Captions: (cue, text, extra class).
L = {
 'en': dict(
  lang='en', title='KFC ran out of chicken', tape='True stories', neon='CHICKEN', door=['Sorry,', 'no chicken'], place='Britain, February 2018',
  head=['KFC', 'ran out of', 'chicken'], bucket='CHICKEN', open='OPEN',
  cues=dict(out='1|ran out', b='1|A chicken restaurant', none='1|with no chicken',
   move='2|It had just', new='2|to a new logistics', before='2|Before', now='2|Now, about', one='2|depended on one', slow='2|The warehouse could', fresh='2|and fresh chicken',
   mon='3|By Monday', closed='3|restaurants were closed', pol='3|The police', stop='3|to stop calling', sorry='3|And KFC', empty='3|with an empty',
   weeks='4|Weeks later', part='4|got part', lesson='4|The lesson', never='4|Never switch', oneday='4|in one day', few='4|Start with', keep='4|and keep', would='4|Would your', end='5|Meridel'),
  caps=[('1|A chicken restaurant', 'A chicken restaurant', 'dark'), ('1|with no chicken', 'with no chicken', 'dark'),
   ('2|It had just', 'It had just moved its deliveries', ''), ('2|to a new logistics', 'to a new logistics company', ''),
   ('2|Before', 'Before: several warehouses', ''), ('2|Now, about', 'Now: about 900 restaurants', ''), ('2|depended on one', 'and one warehouse', ''),
   ('2|The warehouse could', 'The warehouse could not keep up', ''), ('2|and fresh chicken', 'Fresh chicken did not arrive', ''),
   ('3|By Monday', '', ''), ('3|The police', 'The police had to ask people', ''), ('3|to stop calling', 'to stop calling about chicken', ''),
   ('3|And KFC', 'KFC said sorry in the newspapers', ''), ('3|with an empty', 'with an empty bucket', ''),
   ('4|Weeks later', 'Weeks later, the old company', ''), ('4|got part', 'got part of the work back', ''),
   ('4|The lesson', '', ''), ('4|Start with', 'Start with a few shops', ''), ('4|and keep', 'Keep the old supplier ready', ''), ('4|Would your', '', '')],
  mapone='1 warehouse, near Rugby', closed='restaurants closed', of='of about 900 in the UK, Monday 19 February 2018', call=['Hello, police?', "There's no chicken!"], paper='THE DAILY PAPER', sorry='SORRY',
  upto='up to 350 restaurants', lesson=['Never', 'switch', 'everything', 'in one day'], ask=['Would', 'your company', 'survive', 'a week', 'like that?'], follow='Follow for the next true story', planb='Plan B', src='Map dots are illustrative'),
 'az': dict(
  lang='az', title='KFC-də toyuq bitdi', tape='Olmuş hadisə', neon='TOYUQ', door=['Üzr istəyirik,', 'toyuq yoxdur'], place='Britaniya, fevral 2018',
  head=['KFC-də', 'toyuq', 'qurtardı'], bucket='TOYUQ', open='AÇIQ',
  cues=dict(out='1|toyuq qurtardı', b='1|Toyuq restoranı', none='1|amma toyuq',
   move='2|Şirkət çatdırılmanı', new='2|yeni logistika', before='2|Əvvəl', now='2|İndi isə', one='2|bir anbardan asılı', slow='2|Anbar işin', fresh='2|və təzə toyuq',
   mon='3|Bazar ertəsi', closed='3|restoran bağlı', pol='3|Polis', stop='3|toyuğa görə', sorry='3|KFC isə', empty='3|boş toyuq',
   weeks='4|Bir neçə həftə', part='4|köhnə şirkətə', lesson='4|Nəticə', never='4|Heç vaxt', oneday='4|bir gündə', few='4|Bir neçə mağazadan', keep='4|və köhnə təchizatçını', would='4|Bəs sizin', end='5|Meridel'),
  caps=[('1|Toyuq restoranı', 'Toyuq restoranı', 'dark'), ('1|amma toyuq', 'amma toyuq yoxdur', 'dark'),
   ('2|Şirkət çatdırılmanı', 'Çatdırılma təzəcə', ''), ('2|yeni logistika', 'yeni logistika şirkətinə verilmişdi', ''),
   ('2|Əvvəl', 'Əvvəl: bir neçə anbar', ''), ('2|İndi isə', 'İndi: 900-ə yaxın restoran', ''), ('2|bir anbardan asılı', 'və cəmi bir anbar', ''),
   ('2|Anbar işin', 'Anbar işin öhdəsindən gələ bilmədi', ''), ('2|və təzə toyuq', 'Təzə toyuq çatmadı', ''),
   ('3|Bazar ertəsi', '', ''), ('3|Polis', 'Polis insanlardan xahiş etdi ki,', ''), ('3|toyuğa görə', 'toyuğa görə zəng etməsinlər', ''),
   ('3|KFC isə', 'KFC qəzetlərdə üzr istədi:', ''), ('3|boş toyuq', 'boş toyuq qutusu ilə', ''),
   ('4|Bir neçə həftə', 'Bir neçə həftə sonra', ''), ('4|işin bir hissəsi', 'işin bir hissəsi köhnə şirkətə qayıtdı', ''),
   ('4|Nəticə', '', ''), ('4|Bir neçə mağazadan', 'Bir neçə mağazadan başlayın', ''), ('4|və köhnə təchizatçını', 'Köhnə təchizatçını ehtiyatda saxlayın', ''), ('4|Bəs sizin', '', '')],
  mapone='1 anbar, Raqbi yaxınlığında', closed='restoran bağlı idi', of='Böyük Britaniyadakı 900-ə yaxın restorandan, 19 fevral 2018', call=['Alo, polisdir?', 'Toyuq yoxdur!'], paper='GÜNDƏLİK QƏZET', sorry='ÜZR İSTƏYİRİK',
  upto='350-yə qədər restoran', lesson=['Hər şeyi', 'bir gündə', 'dəyişməyin'], ask=['Sizin şirkət', 'belə bir', 'həftəyə', 'tab gətirər?'], follow='Növbəti hadisə üçün izləyin', planb='B planı', src='Xəritədəki nöqtələr təxminidir'),
}
tpl = (HERE / 'template.html').read_text(encoding='utf-8')
for k, d in L.items():
    h = tpl.replace('%LANG%', d['lang']).replace('%TITLE%', d['title']).replace('%TAPE%', d['tape']).replace('%FOLLOW%', d['follow'])
    h = h.replace('%BRAND%', BRAND).replace('%END%', END.replace('d-in', 'e-in').replace('d-gap', 'e-gap')).replace('%UK%', UK)
    # Cues must be literal in the page, so time_to_voice.py finds them.
    h = h.replace('%CUES%', ', '.join(f"{n}: T.cue('{c}')" for n, c in d['cues'].items()))
    h = h.replace('%CAPS%', ', '.join(f"[T.cue('{c}'), {json.dumps(t, ensure_ascii=False)}, '{x}']" for c, t, x in d['caps']))
    h = h.replace('%L%', json.dumps({n: v for n, v in d.items() if n not in ('cues', 'caps')}, ensure_ascii=False))
    assert '%' + 'L%' not in h
    p = OUT / f'kfc-chicken-{k}.html'
    p.write_text(h, encoding='utf-8')
    print('built', p.name)
