"""Photo posts for Instagram (Azerbaijani with English) and LinkedIn (English).

  python3 social/posts/build_posts.py [slug ...]   (no slugs: build every post)

Each post in POSTS becomes two 1080 x 1350 images in social/out/posts/:
<n>-<slug>-instagram.png and <n>-<slug>-linkedin.png. Captions are in captions.md
next to them.
"""
import html
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / 'social/photos/raw'
OUT = ROOT / 'social/out/posts'
FONTS = ROOT / 'node_modules/@fontsource-variable'
LOGO = (ROOT / 'public/brand/meridel-logo-ivory.svg').read_text(encoding='utf-8')

POSTS = [
    dict(
        slug='otif', photo='delivery-7363098.jpg', focus=(48, 45),
        label=('Logistika KPI-ları', 'Logistics KPIs'),
        head=('Vaxtında çatdı. Bəs tam çatdı?', 'On time. But in full?'),
        stats=[('92%', 'Vaxtında', 'On time'), ('90%', 'Tam', 'In full'), ('≈85%', 'Hər ikisi: OTIF', 'Both: OTIF')],
        note=('OTIF sifarişi yalnız hər iki şərt ödənəndə sayır.',
              'OTIF counts an order only when it arrives on the agreed date and complete.'),
    ),
    dict(
        slug='abc-xyz', photo='team-4481329.jpg', focus=(42, 50),
        label=('Ehtiyat', 'Inventory'),
        head=('Bütün məhsullara eyni qayda? Bu, pul itkisidir.', 'Same rules for every item? That costs money.'),
        stats=[('≈80%', 'A məhsulları', 'A items'), ('≈15%', 'B məhsulları', 'B items'), ('≈5%', 'C məhsulları', 'C items')],
        stats_caption=('Satış dəyərindəki pay', 'Share of sales value'),
        note=('ABC-XYZ hər qrupa öz ehtiyat siyasətini verir.',
              'ABC-XYZ analysis gives each group of items its own stock policy.'),
    ),
    dict(
        slug='warehouse-location', photo='forklift-1267338.jpg', focus=(45, 55),
        label=('Şəbəkə dizaynı', 'Network design'),
        head=('Anbarın yeri xərclərinizi on il müəyyən edir.', 'Where you put a warehouse sets your costs for ten years.'),
        stats=[('01', 'Daşıma xərci', 'Transport cost'), ('02', 'Çatdırılma müddəti', 'Delivery time'), ('03', 'İşçi qüvvəsi', 'Staff and labour')],
        note=('Qərardan əvvəl real məkanları ümumi xərc və xidmətə görə müqayisə edin.',
              'Compare real sites on total cost and service before you decide.'),
    ),
    dict(
        slug='cost-per-order', chart=dict(
            title=('Nümunə: hər sifarişin logistika xərci 15 ₼', 'Example: logistics cost of 15 per order'),
            sub=('Sifariş dəyərində payı', 'Share of the order value'),
            unit=('₼', ''),
            rows=[(50, 30), (100, 15), (250, 6), (500, 3)],
        ),
        label=('Xidmət xərci', 'Cost to serve'),
        head=('Kiçik sifarişlər marjanı sakitcə yeyir.', 'Small orders quietly eat your margin.'),
        stats=[],
        note=('Toplama, qablaşdırma və çatdırılma hər sifarişdə təxminən eyni qalır. Sifariş kiçildikcə bu xərcin payı böyüyür.',
              'Picking, packing and delivery cost about the same for every order. The smaller the order, the bigger their share.'),
    ),
    dict(
        slug='safety-stock', photo='warehouse-4483608.jpg', focus=(50, 50),
        label=('Ehtiyat', 'Inventory'),
        head=('Xidməti 95%-dən 99%-ə qaldırmaq ehtiyatı ≈40% artırır.', 'From 95% to 99% service: about 40% more safety stock.'),
        stats=[('1,65', 'z, 95% xidmət', 'z at 95% service'), ('2,33', 'z, 99% xidmət', 'z at 99% service'), ('+41%', 'Təhlükəsizlik ehtiyatı', 'Safety stock')],
        stats_en=[('1.65', None, None), ('2.33', None, None), ('+41%', None, None)],
        stats_caption=('Eyni tələb və eyni çatdırılma müddəti ilə', 'Same demand and same lead time'),
        note=('Xidmət səviyyəsi texniki rəqəm deyil, biznes qərarıdır. Hər qrup məhsul üçün ayrıca seçin.',
              'Service level is a business decision, not a technical setting. Choose it for each group of items.'),
    ),
    dict(
        slug='route-transit', photo='barge-9552905.jpg', focus=(50, 45),
        label=('Daşıma və dəhlizlər', 'Transport and corridors'),
        head=('Ucuz tarif hələ ucuz yol demək deyil.', 'A cheap freight rate is not a cheap route.'),
        stats=[('13–17', 'gün: operator', 'days: rail operator'), ('47–50', 'gün: Dünya Bankı', 'days: World Bank'), ('≈45', 'gün: dəniz yolu', 'days: by sea')],
        stats_caption=('Orta Dəhliz, Çin–Avropa, sentyabr 2026-da dərc olunan rəqəmlər (Trend.az)',
                       'Middle Corridor, China–Europe, figures published in September 2026 (Trend.az)'),
        note=('Eyni marşrut, fərqli rəqəmlər. Qərarı tarifə yox, öz yüklərinizin qapıdan qapıya müddətinə və ümumi xərcinə görə verin.',
              'Same corridor, very different numbers. Decide on your own door-to-door days and total landed cost, not on the rate.'),
    ),
    dict(
        slug='freight-audit', photo='truck-9195241.jpg', focus=(60, 25),
        label=('Logistika xərcləri', 'Logistics costs'),
        head=('Daşıma hesablarını yoxlamadan ödəyirsiniz?', 'Paying freight invoices without checking them?'),
        stats=[('01', 'Köhnə və ya səhv tarif', 'Old or wrong rate'), ('02', 'Yanacaq əlavəsində səhv', 'Fuel surcharge errors'), ('03', 'İki dəfə yazılan hesab', 'Duplicate invoices')],
        stats_caption=('Daşıma hesablarında tez-tez rast gəlinən səhvlər', 'Common errors on freight invoices'),
        note=('Hər hesab sətrini müqavilədəki tariflə müqayisə edin. Bir daşıyıcı və üç aylıq hesablarla başlamaq kifayətdir.',
              'Check every invoice line against the contracted rate. One carrier and three months of invoices is enough to start.'),
    ),
    dict(
        slug='dead-stock', chart=dict(
            title=('Nümunə: 100 000 ₼-lik satılmayan mal', 'Example: 100,000 of stock that does not sell'),
            sub=('Yığılan saxlama xərci, ₼, ildə ≈25%', 'Cumulative holding cost at about 25% a year'),
            labels=True, bar_max=520,
            rows=[('6 ay', '6 months', 12500, '12 500', '12,500'),
                  ('1 il', '1 year', 25000, '25 000', '25,000'),
                  ('2 il', '2 years', 50000, '50 000', '50,000'),
                  ('3 il', '3 years', 75000, '75 000', '75,000')],
        ),
        label=('Ehtiyat', 'Inventory'),
        head=('Satılmayan mal anbarda pulsuz yatmır.', 'Stock that does not sell is not free to keep.'),
        stats=[],
        note=('Kapital, anbar yeri, sığorta, xarab olma və köhnəlmə: bu xərclər hər ay yazılır, mal satılmasa da.',
              'Capital, space, insurance, damage and ageing: these costs run every month, whether the stock sells or not.'),
    ),
    dict(
        slug='freight-co2', photo='wind-5569023.jpg', focus=(50, 40),
        label=('Logistika emissiyaları', 'Logistics emissions'),
        head=('Müştəri daşımaların CO₂ hesabatını istəsə, hazırsınız?', 'If a customer asks for your freight CO₂, are you ready?'),
        stats=[('01', 'Çəki, ton', 'Weight, tonnes'), ('02', 'Məsafə, km', 'Distance, km'), ('03', 'Nəqliyyat növü', 'Transport mode')],
        stats_caption=('CO₂ bazası üçün bir illik daşımalar kifayətdir', 'One year of shipments is enough for a CO₂ baseline'),
        note=('Tonna-kilometr × emissiya əmsalı. Hesablama ISO 14083 və GLEC Framework-ə əsaslanır.',
              'Tonne-kilometres × emission factor, calculated under ISO 14083 and the GLEC Framework.'),
    ),
    dict(
        slug='profit-curve', chart=dict(
            title=('Nümunə: müştərilər logistikadan sonrakı mənfəətə görə sıralanıb',
                   'Example: customers ranked by profit after logistics'),
            sub=('Müştərilərin yığılan mənfəəti, ümumi mənfəətin %-i', 'Cumulative profit of the customers, % of total profit'),
            labels=True, bar_max=470,
            rows=[('İlk 20%', 'First 20%', 140, '140%', '140%'),
                  ('İlk 50%', 'First 50%', 165, '165%', '165%'),
                  ('İlk 80%', 'First 80%', 130, '130%', '130%'),
                  ('Hamısı', 'All', 100, '100%', '100%')],
        ),
        label=('Xidmət xərci', 'Cost to serve'),
        head=('Bəzi müştərilər mənfəət gətirir, bəziləri onu əridir.', 'Some customers make your profit. Others melt it away.'),
        stats=[],
        note=('Çatdırılma, anbar və xidmət xərcləri müştərilərə bölünəndə zərər gətirən müştərilər görünür. Həll çox vaxt onları itirmək yox, xidmət qaydasını dəyişməkdir.',
              'Assign delivery, warehouse and service costs to each customer and the loss-makers show up. The fix is rarely dropping them; it is changing how you serve them.'),
    ),
    dict(
        slug='manual-report', photo='data-3183126.jpg', focus=(45, 40),
        label=('Məlumat təhlili və panellər', 'Data analysis and dashboards'),
        head=('Aylıq hesabatı hələ də əllə yığırsınız?', 'Still building the monthly report by hand?'),
        stats=[('01', 'Mənbələri sadalayın', 'List the sources'), ('02', 'Çıxarışı avtomatlaşdırın', 'Automate the exports'), ('03', 'Vahid məlumat modeli', 'Build one data model')],
        stats_caption=('Avtomatik hesabata ilk addımlar', 'First steps to an automated report'),
        note=('Vaxt rəqəmləri yığmağa yox, rəqəmlərin doğurduğu suallara getsin. Üstəlik, hər şöbə eyni rəqəmlərlə işləyir.',
              'Spend the time on the questions the numbers raise, not on producing them. And every team works from the same numbers.'),
    ),
    dict(
        slug='delivery-frequency', chart=dict(
            title=('Nümunə: həftədə 1 500 ₼-lik satış, bir çatdırılma 15 ₼',
                   'Example: a shop buys 1,500 a week, one delivery costs 15'),
            sub=('Həftəlik çatdırılma xərci, satışın %-i', 'Weekly delivery cost, % of sales'),
            labels=True, bar_max=520,
            rows=[('Həftədə 5', '5 a week', 5, '5%', '5%'),
                  ('Həftədə 3', '3 a week', 3, '3%', '3%'),
                  ('Həftədə 2', '2 a week', 2, '2%', '2%'),
                  ('Həftədə 1', '1 a week', 1, '1%', '1%')],
        ),
        label=('Xidmət xərci', 'Cost to serve'),
        head=('Hər gün çatdırılma: ehtiyacdır, yoxsa vərdiş?', 'Delivering every day: need or habit?'),
        stats=[],
        note=('Satış eyni qalır, çatdırılma xərci isə hər səfərlə artır. Hər müştəriyə nə qədər tez-tez getdiyinizi xərclə birlikdə yoxlayın.',
              'The sales stay the same; the delivery cost grows with every trip. Check how often you visit each customer against what it costs.'),
    ),
    dict(
        slug='dashboards', photo='code-577210.jpg', focus=(62, 45),
        label=('Yenilənən modellər və panellər', 'Refreshable models and dashboards'),
        head=('Logistika panelinə kim baxır?', 'Who actually opens your logistics dashboard?'),
        stats=[('01', 'Bir səhifə, bir qərar', 'One page, one decision'),
               ('02', 'Hədəfli 3–5 KPI', '3–5 KPIs with targets'),
               ('03', 'Yenilənmə vaxtı görünür', 'Last refresh on the page')],
        stats_caption=('İstifadə olunan panelin üç qaydası', 'Three rules for a dashboard people use'),
        note=('Hər rəqəmin arxasındakı sifarişləri açmaq mümkün olanda insanlar rəqəmlərə etibar edir.',
              'When anyone can open the orders behind a number, people start to trust it.'),
    ),
]


def chart(c, az):
    """Horizontal bars: share of the order value taken by a fixed cost per order."""
    e = html.escape
    title = e(c['title'][0 if az else 1]) + (f'<i>{e(c["title"][1])}</i>' if az else '')
    sub = e(c['sub'][0] + ' / ' + c['sub'][1] if az else c['sub'][1])
    if c.get('labels'):
        return labelled_chart(c, az, title, sub)
    top = max(pct for _, pct in c['rows'])
    unit = c['unit'][0 if az else 1]
    word = ('Sifariş', 'Order') if az else ('Order', None)
    rows = ''.join(
        f'<li><span class="ov">{word[0]} {v}{(" " + unit) if unit else ""}'
        + (f'<small>{word[1]} {v}</small>' if word[1] else '') + '</span>'
        f'<span class="track"><i class="bar" style="width:{pct / top * 600:.0f}px"></i><b class="pct">{pct}%</b></span></li>'
        for v, pct in c['rows'])
    return f'<div class="chart"><p class="ct">{title}</p><p class="cs">{sub}</p><ul class="bars">{rows}</ul></div>'


def labelled_chart(c, az, title, sub):
    """Horizontal bars with their own labels and value texts.

    c['labels'] is True and each row is (label_az, label_en, value, text_az, text_en).
    """
    e = html.escape
    top = max(r[2] for r in c['rows'])
    width = c.get('bar_max', 440)
    rows = ''.join(
        f'<li><span class="ov">{e(la if az else le)}' + (f'<small>{e(le)}</small>' if az else '') + '</span>'
        f'<span class="track"><i class="bar" style="width:{v / top * width:.0f}px"></i>'
        f'<b class="pct">{e(ta if az else te)}</b></span></li>'
        for la, le, v, ta, te in c['rows'])
    return f'<div class="chart"><p class="ct">{title}</p><p class="cs">{sub}</p><ul class="bars">{rows}</ul></div>'


def page(p, mode):
    """mode: 'ig' = Azerbaijani with English under it; 'li' = English only."""
    e = html.escape
    az = mode == 'ig'
    label = p['label'][0] if az else p['label'][1]
    head = e(p['head'][0] if az else p['head'][1])
    sub = f'<p class="sub">{e(p["head"][1])}</p>' if az else ''
    stats_src = p['stats'] if az else [(en[0], a, b) for en, (_, a, b) in zip(p.get('stats_en') or p['stats'], p['stats'])]
    stats = ''.join(
        f'<li><b>{e(v)}</b><span>{e(a if az else b)}</span>' + (f'<i>{e(b)}</i>' if az else '') + '</li>'
        for v, a, b in stats_src
    )
    stats_html = f'<ul>{stats}</ul>' if stats else ''
    cap = p.get('stats_caption')
    cap_html = f'<p class="cap">{e(cap[0] + " / " + cap[1] if az else cap[1])}</p>' if cap else ''
    note = e(p['note'][0] if az else p['note'][1])
    note_en = f'<p class="note en">{e(p["note"][1])}</p>' if az else ''
    if p.get('chart'):
        top = chart(p['chart'], az)
    else:
        fx, fy = p['focus']
        top = (f'<div class="pic"><img src="{(RAW / p["photo"]).as_uri()}" '
               f'style="object-position: {fx}% {fy}%"></div>')
    return f'''<!doctype html><html lang="{'az' if az else 'en'}"><head><meta charset="utf-8">
<link rel="stylesheet" href="{(FONTS / 'newsreader/opsz.css').as_uri()}">
<link rel="stylesheet" href="{(FONTS / 'ibm-plex-sans/wght.css').as_uri()}">
<style>
  html, body {{ margin: 0; }}
  body {{ width: 1080px; height: 1350px; overflow: hidden; background: #14213a; color: #efe9dd;
         font-family: 'IBM Plex Sans Variable', sans-serif; display: flex; flex-direction: column; }}
  .pic {{ position: relative; flex: 1; min-height: 560px; }}
  .pic img {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }}
  .pic::after {{ content: ''; position: absolute; inset: 0;
           background: linear-gradient(180deg, rgba(20,33,58,0) 55%, rgba(20,33,58,.75) 85%, #14213a 100%); }}
  .text {{ position: relative; margin-top: -90px; padding: 0 72px; }}
  .label {{ display: inline-block; font-size: 24px; font-weight: 500; color: #c2a574; letter-spacing: .02em; margin: 0 0 18px; }}
  h1 {{ margin: 0; font-family: 'Newsreader Variable', serif; font-weight: 420; font-size: {58 if len(head) > 44 else 66}px;
        line-height: 1.08; letter-spacing: -.01em; text-wrap: balance; color: #ffffff; }}
  .sub {{ margin: 14px 0 0; font-family: 'Newsreader Variable', serif; font-style: italic; font-size: 32px; color: #b9c2d3; }}
  ul {{ list-style: none; margin: 36px 0 0; padding: 26px 0 0; display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px;
        border-top: 1px solid rgba(194,165,116,.45); }}
  li b {{ display: block; font-family: 'Newsreader Variable', serif; font-weight: 400; font-size: 58px; line-height: 1; color: #c2a574; }}
  li span {{ display: block; margin-top: 10px; font-size: 24px; font-weight: 500; color: #ffffff; }}
  li i {{ display: block; margin-top: 2px; font-style: normal; font-size: 20px; color: #9aa6bd; }}
  .cap {{ margin: 14px 0 0; font-size: 18px; color: #9aa6bd; }}
  .note {{ margin: 30px 0 0; font-size: 25px; line-height: 1.4; color: #d5dcea; max-width: 880px; }}
  .note.en {{ margin-top: 6px; font-size: 21px; color: #9aa6bd; }}
  .chart {{ flex: 1; min-height: 560px; padding: 40px 72px 70px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: center; }}
  .chart .ct {{ margin: 0; font-size: 34px; font-weight: 500; color: #ffffff; }}
  .chart .ct i {{ display: block; margin-top: 4px; font-style: normal; font-size: 22px; font-weight: 400; color: #9aa6bd; }}
  .chart .cs {{ margin: 34px 0 18px; font-size: 21px; color: #9aa6bd; letter-spacing: .02em; }}
  .bars {{ list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: 1fr; gap: 36px; border: 0; }}
  .bars li {{ display: grid; grid-template-columns: 170px 1fr; align-items: center; gap: 18px; }}
  .bars .ov {{ margin: 0; font-weight: 400; font-size: 27px; color: #d5dcea; text-align: right; }}
  .bars .ov small {{ display: block; font-size: 17px; color: #9aa6bd; }}
  .bars .track {{ margin: 0; display: flex; align-items: center; gap: 18px; }}
  .bars .bar {{ height: 66px; background: #c2a574; border-radius: 3px; }}
  .bars .pct {{ font-family: 'Newsreader Variable', serif; font-size: 56px; line-height: 1; color: #c2a574; }}
  .chart + .text {{ margin-top: 0; }}
  .foot {{ display: flex; justify-content: space-between; align-items: center; padding: 40px 72px 48px; font-size: 22px; color: #b9c2d3; }}
  .foot svg {{ height: 54px; width: auto; display: block; }}
</style></head><body>
{top}
<div class="text">
  <p class="label">{e(label)}</p>
  <h1>{head}</h1>{sub}
  {stats_html}{cap_html}
  <p class="note">{note}</p>{note_en}
</div>
<div class="foot"><div class="logo">{LOGO}</div><span>merideladvisory.com</span></div>
</body></html>'''


def main():
    import sys
    only = set(sys.argv[1:])
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = OUT / '.post.html'
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        pg = browser.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=1)
        for n, p in enumerate(POSTS, 1):
            if only and p['slug'] not in only:
                continue
            for mode, name in (('ig', 'instagram'), ('li', 'linkedin')):
                tmp.write_text(page(p, mode), encoding='utf-8')
                pg.goto(tmp.as_uri())
                pg.evaluate('document.fonts.ready')
                pg.wait_for_timeout(200)
                out = OUT / f'{n}-{p["slug"]}-{name}.png'
                pg.screenshot(path=str(out))
                print(out.relative_to(ROOT))
        browser.close()
    tmp.unlink(missing_ok=True)


if __name__ == '__main__':
    main()
