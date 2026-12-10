# Video queue

Finished videos waiting to be posted, in date order. Each goes out at 09:30 Baku time on its day (Monday, Wednesday or Friday, Tural's decision of 9 December 2026): the Azerbaijani version as an Instagram Reel, the English version on the LinkedIn company page. Tural posts both by hand. (Typefully can't upload video from the cloud sessions, and its free plan has only 10 posts a month, which the Tuesday and Thursday picture posts use.)

The "Meridel daily content" task sends Tural the day's two files and texts at about 07:20 Baku. Files are in this folder, named `<date>-<slug>-az.mp4` and `<date>-<slug>-en.mp4` (1080×1920). The Monday planning run deletes the files and the section of every video whose date has passed; its row in `../CONTENT-LOG.md` stays.

New videos are made to the standard in `../BRAND.md` ("Videos"), at least a few days before their date. Add each one here with both captions.

## Fri 2026-12-11: Safety stock

- Instagram Reel: `2026-12-11-safety-stock-az.mp4` (68 s, Azerbaijani)
- LinkedIn video: `2026-12-11-safety-stock-en.mp4` (56 s, English)

Instagram caption:

```
Vaxtında sifariş verdiniz, amma mal yenə qurtardı?

Səbəb sadədir: satış da, çatdırılma da heç vaxt plana tam uyğun getmir. Sığorta ehtiyatı (safety stock) məhz bu dəyişkənliyə qarşı buferdir.

Nümunə: gündə orta hesabla 100 qutu satılır, adi dəyişkənlik ±20 qutudur, çatdırılma 9 gün çəkir.
20 × √9 = 60
60 × 1,65 ≈ 100 qutu sığorta ehtiyatı (halların 95%-i üçün).
Sifariş anı: 900 + 100 = 1 000 qutu.

Az olsa, rəflər boşalır. Çox olsa, pul anbarda yatır.

Ətraflı: link bioda.

—
Ordered on time, still ran out? Safety stock is the buffer for swings in sales and delivery. Example: 100 boxes a day, ±20, 9 days' delivery, so 20 × √9 × 1.65 ≈ 100 boxes; reorder at 1,000. Link in bio.

#ehtiyat #anbar #logistika #safetystock #inventory #supplychain
```

LinkedIn text:

```
Ordered on time, and still ran out of stock?

Sales and deliveries never follow the plan exactly. Safety stock is the buffer for those swings, and it should be calculated, not guessed.

It depends on two things: how much daily sales go up and down, and how long the supplier takes to deliver.

An example: you sell about 100 boxes a day, with a typical swing of 20, and delivery takes 9 days.
- Over 9 days the swings partly cancel out, so the swing grows with the square root of the days: 20 × √9 = 60.
- To be covered in 95 cases out of 100, multiply by 1.65: about 100 boxes of safety stock.
- Reorder when stock falls to 1,000: 900 for the nine days of sales, plus the 100 buffer.

Too little, and the shelves run empty. Too much, and cash sits in the warehouse. A rule like "two weeks of cover for everything" usually gets both wrong at once.

How it works:
https://merideladvisory.com/insights/safety-stock/

#Inventory #SupplyChain #SafetyStock #Logistics
```

## Sat 2026-12-12: FTL vs LTL (Tural posts it himself; not in the daily task)

- Instagram Reel: `2026-12-12-ftl-ltl-az.mp4` (39 s, Azerbaijani, manat)
- LinkedIn video: `2026-12-12-ftl-ltl-en.mp4` (28 s, English)

Instagram caption:

```
Tam maşın, yoxsa yığma yük?

FTL (tam yük): bütün maşın sizindir. Daha sürətlidir, amma boş qalan yerin də pulunu ödəyirsiniz.
LTL (yığma yük): maşını başqaları ilə bölüşür, hər palet üçün ödəyirsiniz. Kiçik yük üçün ucuzdur, amma daha yavaşdır.

Nümunə: tam maşın 800 ₼, yığma yükdə bir palet 60 ₼. 14 paletdən başlayaraq tam maşın daha sərfəlidir (800 ÷ 60 ≈ 13,3).

Öz rəqəmlərinizlə hesablayın: sərfəlilik həddi tarifinizə görə dəyişir.

Ətraflı: link bioda.

—
Full truck or shared truck? Example: a full truck costs 800, a shared pallet 60, so from 14 pallets the full truck wins. Check it with your own rates. Link in bio.

#logistika #təchizatzənciri #daşıma #FTL #LTL #logistics
```

LinkedIn text:

```
Full truck or shared truck? The answer is a number, not a habit.

FTL (full truckload): the whole truck is yours. It is faster and your goods are handled less, but you also pay for the space you don't fill.

LTL (less than truckload): you share the truck and pay per pallet. Cheaper for small loads, but slower, with more stops and more handling.

An example: a full truck costs €800 and a shared pallet €60. Divide one by the other and the break-even is about 13.3 pallets. From 14 pallets, the full truck is cheaper.

The real break-even depends on your rates, the lane and how urgent the delivery is. Many companies book one or the other out of habit and never check where the line sits on each route.

Worth checking on your main lanes before the next tender. How to compare the two per pallet:
https://merideladvisory.com/insights/ftl-vs-ltl/

#Logistics #Transport #SupplyChain #FreightCost
```

## Mon 2026-12-14: OTIF

- Instagram Reel: `2026-12-14-otif-az.mp4` (65 s, Azerbaijani)
- LinkedIn video: `2026-12-14-otif-en.mp4` (52 s, English)

Instagram caption:

```
Daşıma hesabatı: 98% vaxtında. Müştəri isə narazı. Niyə?

Çünki müştəri OTIF-ə baxır: vaxtında və tam (On Time, In Full). Sifariş razılaşdırılmış gündə, bütün məhsullar və bütün qutularla çatmalıdır.

Nümunə: 5 məhsul, hər birindən 10 qutu. Sifariş vaxtında çatır, amma bir məhsuldan 8 qutu gəlir.
Vaxta görə: 100%
Qutu sayına görə: 96%
Sətirlərə görə: 80%
Sifarişə görə: 0%

Bir çatdırılma, dörd nəticə. OTIF-i sifariş üzrə ölçün, müştərinin gördüyü kimi. Sonra əskik sətirlərin səbəbini tapın: ehtiyat, yığım, yoxsa daşıma.

Ətraflı: link bioda.

—
98% on time, and the customer is still unhappy? One delivery with one short line scores 100% on time, 96% by cases, 80% by lines and 0% by orders. Measure OTIF by order, the way the customer sees it. Link in bio.

#logistika #OTIF #təchizatzənciri #KPI #logistics #supplychain
```

LinkedIn text:

```
98% on time in the transport report. A customer who still says you let them down. Both can be true.

Customers count OTIF: on time, in full. The order arrives on the agreed day, with every product and every case, or it fails.

Take one order: five products, ten cases each. It arrives on the agreed day, but one product is two cases short. The same delivery scores:
- 100% on time
- 96% by cases (48 of 50)
- 80% by lines (4 of 5)
- 0% by orders, which is how the customer sees it

Reports that count cases or on-time arrivals can look good while customers walk away. Measure OTIF by order, then record why each line fell short: stock, picking or transport. That list tells you what to fix first.

The KPIs that matter, and how to define them:
https://merideladvisory.com/insights/logistics-kpis/

#Logistics #OTIF #SupplyChain #KPI
```

## Still to make

One a working day is enough to stay ahead (the Gemini voice allows about 10 lines a day). Make them in this order:

| Date | Topic | Article to link |
|---|---|---|
| Wed 2026-12-16 | Incoterms: who pays for what, and where the risk passes to the buyer | none yet (write one) |
| Fri 2026-12-18 | Cross-docking: goods that go through the warehouse without being stored | none yet (write one) |
| Mon 2026-12-21 | Reorder point: when to order, from demand during the delivery time plus safety stock | `/insights/safety-stock/` |
| Wed 2026-12-23 | EOQ: how much to order at a time, ordering cost against holding cost | `/insights/tools/` (EOQ calculator) |
| Fri 2026-12-25 | Forecast accuracy: measuring it, and why bias matters more than the average error | `/insights/forecast-accuracy/` |
| Mon 2026-12-28 | Centre of gravity: where demand really sits once customers are weighted by volume, and where a warehouse should go | `/insights/warehouse-location/` |
| Wed 2026-12-30 | Landed cost: the real cost of an imported product (freight, duty, insurance, storage) | none yet (write one) |

No posts on Thursday 31 December or Friday 1 January (New Year and World Azerbaijanis Solidarity Day).
