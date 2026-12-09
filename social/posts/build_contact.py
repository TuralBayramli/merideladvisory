"""The "where to find us" card, in Azerbaijani and English, in the light illustrated look of the videos.

  python3 social/posts/build_contact.py

Writes to social/out/posts/: contact-az-post.png and contact-en-post.png (1080 x 1350, for the
Instagram and LinkedIn feeds) and contact-az-story.png and contact-en-story.png (1080 x 1920,
for stories and an Instagram highlight). The contacts are the ones the website uses
(src/i18n/ui.ts): keep them in step if they change.
"""
import json
import re
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
VIDEO = ROOT / 'social/video'
OUT = ROOT / 'social/out/posts'

CONTACTS = {
    'instagram': '@merideladvisory',
    'linkedin': 'Meridel Advisory',
    'web': 'merideladvisory.com',
    'email': 'hello@merideladvisory.com',
}
TEXT = {
    'az': {
        'title': 'Bizi burada tapın',
        'sub': 'Təchizat zənciri sadə dillə: videolar, məqalələr və praktik nümunələr.',
        'rows': {
            'instagram': 'Instagram-da qısa videolar',
            'linkedin': 'LinkedIn-də şirkət səhifəmiz',
            'web': 'Saytda məqalələr və kalkulyatorlar',
            'email': 'Ödənişsiz 20 dəqiqəlik görüş üçün yazın',
        },
        'foot': 'İzləyin və sualınızı bizə yazın.',
    },
    'en': {
        'title': 'Where to find us',
        'sub': 'Supply chain, explained simply: videos, articles and practical examples.',
        'rows': {
            'instagram': 'Short videos on Instagram',
            'linkedin': 'Our company page on LinkedIn',
            'web': 'Articles and calculators on our website',
            'email': 'Write to us for a free 20-minute call',
        },
        'foot': 'Follow us, and send us your question.',
    },
}

# Plain line icons in the brand's ink; no platform logos.
ICONS = {
    'instagram': ('#dbe6fb', '<rect x="10" y="16" width="44" height="34" rx="8" fill="none" stroke="#14213a" stroke-width="4.5"/>'
                             '<path d="M28 25v16l13-8z" fill="#14213a"/>'),
    'linkedin': ('#ecdcb9', '<rect x="9" y="22" width="46" height="30" rx="6" fill="none" stroke="#14213a" stroke-width="4.5"/>'
                            '<path d="M24 22v-6a4 4 0 0 1 4-4h8a4 4 0 0 1 4 4v6M9 34h46" fill="none" stroke="#14213a" stroke-width="4.5"/>'),
    'web': ('#e3e7ef', '<circle cx="32" cy="32" r="21" fill="none" stroke="#14213a" stroke-width="4.5"/>'
                       '<ellipse cx="32" cy="32" rx="9" ry="21" fill="none" stroke="#14213a" stroke-width="3.5"/>'
                       '<path d="M12 32h40" stroke="#14213a" stroke-width="3.5"/>'),
    'email': ('#f7d6d1', '<rect x="9" y="16" width="46" height="32" rx="6" fill="none" stroke="#14213a" stroke-width="4.5"/>'
                         '<path d="M11 19l21 16 21-16" fill="none" stroke="#14213a" stroke-width="4.5" stroke-linejoin="round"/>'),
}


def person_svg():
    """The waving business owner from the ABC-XYZ video, with its colours filled in."""
    src = (VIDEO / 'abc-xyz-en.html').read_text(encoding='utf-8')
    body = re.search(r'function person\(\) \{\s*return `(.*?)`;\s*\}', src, re.S).group(1)
    colours = {'ink': '#14213a', 'card': '#fbf8f2', 'gold': '#c2a574', 'skin': '#e8c3a0'}
    return re.sub(r'\$\{C\.(\w+)\}', lambda m: colours[m.group(1)], body)


def page(lang, story):
    t = TEXT[lang]
    brand = re.search(r'<div id="brand">.*?</div>', (VIDEO / 'ftl-ltl-en.html').read_text(encoding='utf-8'), re.S).group(0)
    rows = ''.join(
        f'''<div class="row"><svg class="icon" viewBox="0 0 64 64"><circle cx="32" cy="32" r="31" fill="{ICONS[k][0]}"/>{ICONS[k][1]}</svg>
          <div><p class="label">{t['rows'][k]}</p><p class="value">{CONTACTS[k]}</p></div></div>'''
        for k in ('instagram', 'linkedin', 'web', 'email'))
    w, h = (1080, 1920) if story else (1080, 1350)
    return f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<link rel="stylesheet" href="{(VIDEO / 'fonts.css').as_uri()}">
<style>
  html, body {{ margin: 0; width: {w}px; height: {h}px; background: #efe9dd; color: #14213a; overflow: hidden; }}
  body {{ position: relative; font-family: 'IBM Plex Sans Variable', sans-serif; }}
  #brand {{ position: absolute; left: 96px; top: {110 if story else 70}px; color: #14213a; --logo-gold: #9a7a48; }}
  #brand svg {{ height: {86 if story else 76}px; width: auto; display: block; }}
  h1 {{ position: absolute; left: 96px; top: {300 if story else 200}px; width: 620px; margin: 0;
        font: 500 {104 if story else 100}px/1 'Newsreader Variable', serif; letter-spacing: -0.02em; text-wrap: balance; }}
  .sub {{ position: absolute; left: 96px; top: {540 if story else 420}px; width: 600px; margin: 0;
         font: 400 {38 if story else 36}px/1.3 'IBM Plex Sans Variable', sans-serif; color: #3a4a6b; }}
  #person {{ position: absolute; right: 40px; top: {250 if story else 150}px; width: {330 if story else 300}px; }}
  #person svg {{ display: block; width: 100%; height: auto; }}
  .rows {{ position: absolute; left: 96px; right: 96px; top: {880 if story else 708}px; display: flex; flex-direction: column; gap: {22 if story else 16}px; }}
  .row {{ display: flex; align-items: center; gap: 26px; height: {150 if story else 128}px; padding: 0 28px;
          border: 3px solid #14213a; border-radius: 28px; background: #fbf8f2; box-sizing: border-box; }}
  .icon {{ flex: none; width: {88 if story else 80}px; height: {88 if story else 80}px; }}
  .label {{ margin: 0 0 6px; font: 400 {31 if story else 29}px/1.15 'IBM Plex Sans Variable', sans-serif; color: #3a4a6b; }}
  .value {{ margin: 0; font: 600 {48 if story else 44}px/1.1 'IBM Plex Sans Variable', sans-serif; }}
  .foot {{ position: absolute; left: 96px; right: 96px; top: 1580px; margin: 0; font: 500 44px/1.25 'IBM Plex Sans Variable', sans-serif; }}
</style></head><body>
{brand}
<h1>{t['title']}</h1>
<p class="sub">{t['sub']}</p>
<div id="person">{person_svg()}</div>
<div class="rows">{rows}</div>
{f'<p class="foot">{t["foot"]}</p>' if story else ''}
</body></html>'''


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = VIDEO / '_contact.html'
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for lang in ('az', 'en'):
            for story in (False, True):
                w, h = (1080, 1920) if story else (1080, 1350)
                tmp.write_text(page(lang, story), encoding='utf-8')
                pg = browser.new_page(viewport={'width': w, 'height': h})
                pg.goto(tmp.as_uri())
                pg.evaluate('document.fonts.ready')
                pg.wait_for_timeout(200)
                out = OUT / f'contact-{lang}-{"story" if story else "post"}.png'
                pg.screenshot(path=str(out))
                pg.close()
                print('wrote', out.relative_to(ROOT))
        browser.close()
    tmp.unlink()


if __name__ == '__main__':
    main()
