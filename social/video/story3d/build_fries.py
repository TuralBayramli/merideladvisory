"""Builds social/video/fries-by-plane-en.html and -az.html ("True stories", story 5).

Run from the repo root: python3 social/video/story3d/build_fries.py
base3d.html is the shell for 3D stories, kit.js the models, fries_shots.js this story. Sources: social/voice/fries-by-plane-en.txt.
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
 'en': dict(lang='en', title='The fries that flew to Japan', follow='Follow for more stories', place='Japan, December 2014',
  head=[['No large', 210, INK], ['fries', 210, INK], ['in Japan', 230, RED]], only='Only small', onlyz=200, rest='restaurants', tons='tons, by plane', jan='January 2015', janz=170, planb='No plan B', planbz=210, ask=[['What is your', 170], ['French fry?', 210]],
  cues=dict(ask='1|and ask', sorry='1|Sorry', small1='1|only small', three='1|More than three', port='2|But a labor', slow='2|The trip', twice='2|twice as', exp='2|So McDonald', put='2|It put', tons='2|More than a thousand',
   many='3|You could buy', jan='3|In January', large='3|the large', again='3|But in twenty', again2='3|it happened', flood='3|This time', small='3|And again', twelve='4|twelve times', planb='4|That is', find='4|So find', keep='4|and keep', ask4='4|What is', fry='4|French fry', end='5|Meridel'),
  caps=[('1|Japan', '', ''), ('1|You walk', '', ''), ('1|and ask', '“Large fries, please”', ''), ('1|Sorry', '“Sorry, only small”', ''), ('1|More than three', 'They could soon run out of fries', ''),
   ('2|Why', 'Why?', ''), ('2|The fries', 'The fries came from America, by ship', ''), ('2|But a labor', 'A labor dispute slowed the West Coast ports', ''), ('2|The trip', 'The trip took twice as long, or more', ''), ('2|So McDonald', 'So they did something expensive', ''), ('2|It put', 'They put the fries on planes', ''), ('2|More than a thousand', '', ''),
   ('3|The funny', 'The funny part?', ''), ('3|You could buy', 'As many small ones as you wanted', ''), ('3|In January', 'The large ones came back', ''), ('3|But in twenty', 'It happened again', 'dark'), ('3|This time', 'This time: floods in Canada', ''), ('3|And again', '', ''),
   ('4|Flying', 'Flying can cost 12 times more than the sea', ''), ('4|That is', 'That is the price', ''), ('4|So find', 'Find the one product you cannot sell without', ''), ('4|and keep', 'and keep extra stock of it', ''), ('4|What is', '', '')]),
 'az': dict(lang='az', title='Yaponiyaya uçan kartof fri', follow='Yeni məlumatlar üçün<br>səhifəmizi izləməyə davam edin', place='Yaponiya, dekabr 2014',
  head=[['Yaponiyada', 200, INK], ['böyük fri', 210, INK], ['yoxdur', 230, RED]], only='Yalnız kiçik', onlyz=180, rest='restoran', tons='ton, təyyarə ilə', jan='Yanvar 2015', janz=180, planb='B planı yoxdur', planbz=160, ask=[['Bəs sizin', 180], ['kartof friniz', 180], ['nədir?', 180]],
  cues=dict(ask='1|McDonald', sorry='1|Cavab', small1='1|yalnız kiçik', three='1|Üç mindən', port='2|Amma qərb', slow='2|Yol iki', twice='2|iki dəfə', exp='2|Onda McDonald', put='2|kartofu təyyarə', tons='2|Min tondan',
   many='3|Kiçik kartofdan', jan='3|Yanvarda', large='3|böyük porsiyalar', again='3|Amma iki min', again2='3|hər şey', flood='3|Bu dəfə', small='3|Və yenə', twelve='4|on iki', planb='4|Ehtiyat planı', find='4|Ona görə', keep='4|və ondan', ask4='4|Bəs sizin', fry='4|kartof friniz', end='5|Meridel'),
  caps=[('1|Yaponiya', '', ''), ('1|McDonald', '“Böyük kartof fri, zəhmət olmasa”', ''), ('1|Cavab', '“Bağışlayın, yalnız kiçik var”', ''), ('1|Üç mindən', 'Kartof tezliklə tükənə bilərdi', ''),
   ('2|Niyə', 'Niyə?', ''), ('2|Kartof Amerikadan', 'Kartof Amerikadan gəmi ilə gəlirdi', ''), ('2|Amma qərb', 'Əmək mübahisəsi limanlarda işi ləngitdi', ''), ('2|Yol iki', 'Yol iki dəfə, bəzən daha çox uzandı', ''), ('2|Onda McDonald', 'Onda bahalı bir qərar verdilər', ''), ('2|kartofu təyyarə', 'Kartofu təyyarə ilə gətirdilər', ''), ('2|Min tondan', '', ''),
   ('3|Ən gülməlisi', 'Ən gülməlisi nə idi?', ''), ('3|Kiçik kartofdan', 'Kiçikdən istədiyiniz qədər ala bilərdiniz', ''), ('3|Yanvarda', 'Böyük porsiyalar geri qayıtdı', ''), ('3|Amma iki min', 'Hər şey təkrarlandı', 'dark'), ('3|Bu dəfə', 'Bu dəfə səbəb: Kanadada daşqınlar', ''), ('3|Və yenə', '', ''),
   ('4|Malı', 'Təyyarə gəmidən 12 dəfə baha başa gələ bilər', ''), ('4|Ehtiyat planı', 'Qiymət belə olur', ''), ('4|Ona görə', 'Onsuz satış edə bilmədiyiniz məhsulu tapın', ''), ('4|və ondan', 'və ondan əlavə ehtiyat saxlayın', ''), ('4|Bəs sizin', '', '')]),
}
tpl = (HERE / 'base3d.html').read_text(encoding='utf-8').replace('%SHOTS%', (HERE / 'fries_shots.js').read_text(encoding='utf-8')).replace(', D = %DATA%', '')
for k, d in L.items():
    h = tpl.replace('%LANG%', d['lang']).replace('%TITLE%', d['title']).replace('%FOLLOW%', d['follow'])
    h = h.replace('%BRAND%', BRAND).replace('%END%', END.replace('d-in', 'e-in').replace('d-gap', 'e-gap'))
    # Cues must be literal in the page, so time_to_voice.py finds them.
    h = h.replace('%CUES%', ', '.join(f"{n}: T.cue('{c}')" for n, c in d['cues'].items()))
    h = h.replace('%CAPS%', ', '.join(f"[T.cue('{c}'), {json.dumps(t, ensure_ascii=False)}, '{x}']" for c, t, x in d['caps']))
    h = h.replace('%L%', json.dumps({n: v for n, v in d.items() if n not in ('cues', 'caps')}, ensure_ascii=False))
    (OUT / f'fries-by-plane-{k}.html').write_text(h, encoding='utf-8')
    print('built', f'fries-by-plane-{k}.html')
