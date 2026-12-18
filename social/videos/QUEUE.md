# Video queue

Finished videos waiting to be posted, in date order. Each goes out at 09:30 Baku time on its day (Monday, Wednesday or Friday, Tural's decision of 9 December 2026): the Azerbaijani version as an Instagram Reel, the English version on the LinkedIn company page. Tural posts both by hand. (Typefully can't upload video from the cloud sessions, and its free plan has only 10 posts a month, which the Tuesday and Thursday picture posts use.)

The "Meridel daily content" task sends Tural the day's two files and texts at about 07:20 Baku. Files are in this folder, named `<date>-<slug>-az.mp4` and `<date>-<slug>-en.mp4` (1080×1920). The Monday planning run deletes the files and the section of every video whose date has passed; its row in `../CONTENT-LOG.md` stays.

New videos are made to the standard in `../BRAND.md` ("Videos"), at least a few days before their date. Add each one here with both captions.

Every video also goes into the Meridel video library (Tural's request, 15 December 2026): a private page with all videos and both captions, https://claude.ai/artifact/P8aPM932NnpHnoSGR3UvWt (slug b337d4d2-0a39-423c-990e-25074bb68ed1). After adding a video's section here, run `python3 social/library/add_to_library.py <id> <date> "<Title>" <az.mp4> <en.mp4> "<queue heading>"`, then publish `videos.json` and the two new `videos/<id>-az.mp4` / `-en.mp4` files from /home/claude/library to that artifact with publish_files (mode patch, base_version from get_artifact). The library keeps its own copies, so the Monday clean-up here doesn't remove anything from it.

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

## Wed 2026-12-16: Incoterms

- Instagram Reel: `2026-12-16-incoterms-az.mp4` (87 s, Azerbaijani)
- LinkedIn video: `2026-12-16-incoterms-en.mp4` (67 s, English)

There is no Incoterms article yet, so the posts link the website, not an article.

Instagram caption:

```
Eyni qiymət, eyni şərt? Həmişə yox.

İki tədarükçü eyni qiyməti verir. Birinin təklifində EXW yazılıb, digərində DDP. Bu, tamamilə fərqli sövdələşmədir.

İnkoterms iki suala cavab verir:
1. Yolun hər hissəsinin xərcini kim ödəyir?
2. Risk satıcıdan alıcıya harada keçir?

EXW: bütün yolu alıcı ödəyir, risk satıcının anbarında keçir.
FCA: satıcı ixrac üçün gömrük rəsmiləşdirməsini edir və yükü alıcının daşıyıcısına verir. Risk orada keçir.
CPT / CIP: əsas daşımanı (CIP-də sığortanı da) satıcı ödəyir, amma risk ilk daşıyıcıda keçir.
DAP: satıcı yükü qapınıza qədər gətirir, idxal rüsumunu alıcı ödəyir.
DDP: rüsum da daxil olmaqla hər şeyi satıcı ödəyir.

Təklifləri eyni şərtlə müqayisə edin və sizə qalan xərcləri əlavə edin: daşıma, sığorta, rüsum və yoldakı risk.

Ətraflı: link bioda.

—
Same price, same deal? Not always. Incoterms decide who pays for each leg and where the risk passes. Under CPT and CIP the seller pays the main freight, but the risk is already yours. Compare quotes on the same term. Link in bio.

#logistika #incoterms #ixrac #idxal #təchizatzənciri #supplychain
```

LinkedIn text:

```
Two suppliers quote the same price. One quote says EXW, the other DDP. They are not the same deal.

Incoterms answer two questions in every trade contract: who pays for each leg of the journey, and where the risk passes from seller to buyer.

- EXW: you pay for every leg, and the risk is yours from the seller's premises.
- FCA: the seller clears export and hands the goods to your carrier. The risk passes there.
- CPT / CIP: the seller pays the main freight (with CIP, insurance too), but the risk has already passed at the first carrier. If the goods are damaged on the way, the claim is yours.
- DAP: the seller delivers to your door, and you pay the import duty.
- DDP: the seller pays everything, duty included.

So before comparing prices, put the quotes on the same term and add what each one leaves to you: freight, insurance, duty and the risk on the road. That is the first step to the real landed cost of a product.

https://merideladvisory.com

#Incoterms #Logistics #SupplyChain #Procurement
```

## Fri 2026-12-18: Cross-docking

- Instagram Reel: `2026-12-18-cross-docking-az.mp4` (60 s, Azerbaijani)
- LinkedIn video: `2026-12-18-cross-docking-en.mp4` (45 s, English)

There is no cross-docking article yet; the LinkedIn text links the closest one, warehouse location.

Instagram caption:

```
Hər tədarükçü hər mağazaya özü çatdırır? Onda gündə qırxa qədər kiçik çatdırılma olur.

Kross-dokinq: yük anbarda saxlanmır, sadəcə oradan keçir. Tədarükçülər yükü bir terminala gətirir, yük mağazalar üzrə çeşidlənir və bir neçə saat ərzində yola düşür.

Nümunə: 5 tədarükçü və 8 mağaza. Birbaşa çatdırılmada 40-a qədər maşın, kross-dokinqlə 5 gələn və 8 çıxan, cəmi 13 maşın.

Nə vaxt sərfəlidir: tələb sabitdir, məhsul tez satılır, maşınlar hər iki tərəfdə dolu gedir.
Nə vaxt sərfəli deyil: tələb qeyri-sabitdir, həcm kiçikdir, tədarükçülər gecikir. Onda ehtiyat saxlamaq lazımdır.

Ətraflı: link bioda.

—
Cross-docking: goods go through the warehouse, not into it. In this example, 5 suppliers and 8 stores need 13 trucks instead of up to 40. It pays with steady, fast-moving flows and full trucks, not with erratic demand or late suppliers. Link in bio.

#logistika #crossdocking #anbar #təchizatzənciri #logistics #supplychain
```

LinkedIn text:

```
Five suppliers, eight stores, and every supplier delivers to every store: up to 40 small deliveries a day.

Cross-docking changes the picture. All five suppliers deliver to one dock, the goods are sorted by store, and they leave within hours without going into storage. In this example, that is 5 trucks in and 8 trucks out: 13 instead of up to 40.

It pays when flows are steady and large:
- fast-moving products
- many suppliers and many stores
- full trucks on both sides

It doesn't pay when demand is erratic, volumes are small or suppliers arrive late. Then you need stock as a buffer anyway.

So the first step is not a new building but a look at your flows: which products move fast and steadily enough to skip the shelf, and which belong in stock.

Where your warehouses and docks should sit:
https://merideladvisory.com/insights/warehouse-location/

#Logistics #CrossDocking #SupplyChain #Warehousing
```

## Mon 2026-12-21: Reorder point

- Instagram Reel: `2026-12-21-reorder-point-az.mp4` (53 s, Azerbaijani)
- LinkedIn video: `2026-12-21-reorder-point-en.mp4` (40 s, English)

Instagram caption:

```
Sifarişi nə vaxt vermək lazımdır? Rəf boşalanda yox: o zaman növbəti yük hələ yolda olur.

Sifariş nöqtəsi = çatdırılma müddətindəki tələb + sığorta ehtiyatı.

Nümunə: gündə 20 qutu satırsınız, çatdırılma 6 gün çəkir. Gözlədiyiniz müddətdə 120 qutu satılır. Üstünə 40 qutu sığorta ehtiyatı: sifariş nöqtəsi 160 qutu.

Ehtiyat 160-a düşəndə sifariş verirsiniz, yük isə düz sığorta ehtiyatına çatanda gəlir.

Satış və ya çatdırılma müddəti dəyişəndə bu rəqəmi yeniləyin.

Ətraflı: link bioda.

—
When to reorder? Not when the shelf is empty. Reorder point = demand during the delivery time + safety stock. Example: 20 boxes a day × 6 days = 120, plus 40 safety stock = 160. Link in bio.

#logistika #ehtiyat #anbar #təchizatzənciri #inventory #supplychain
```

LinkedIn text:

```
When should you reorder? Not when the shelf is empty. By then, the next delivery is still days away.

The reorder point answers it in two steps:

1. Demand during the delivery time. In our example, 20 boxes a day and 6 days to deliver: 120 boxes will sell while you wait.
2. Safety stock for the days that go wrong. Here, 40 boxes.

Reorder point: 160. When stock falls to 160, you order, and the delivery arrives just as you reach the safety stock.

The number is only as good as its inputs. When sales or delivery times change, update it: last year's reorder point orders too late, or far too early, and both cost money.

How to size the safety stock part:
https://merideladvisory.com/insights/safety-stock/

#Inventory #SupplyChain #Logistics #Procurement
```

## Wed 2026-12-23: EOQ

- Instagram Reel: `2026-12-23-eoq-az.mp4` (66 s, Azerbaijani)
- LinkedIn video: `2026-12-23-eoq-en.mp4` (51 s, English)

Instagram caption:

```
Bir dəfəyə nə qədər sifariş vermək lazımdır?

Az-az sifariş versəniz, il boyu sifarişlərə pul ödəyirsiniz. Çox sifariş versəniz, ehtiyatı saxlamağa ödəyirsiniz. Optimal sifariş miqdarı (EOQ) bu iki xərcin cəminin ən aşağı olduğu nöqtədir.

Nümunə: ildə 2 400 qutu, bir sifariş 50 ₼, bir qutunu bir il saxlamaq 6 ₼. Hər dəfə 200 qutu: ildə 12 sifariş, cəmi 1 200 ₼. Hər dəfə 50 və ya 800 qutu isə 2 550 ₼.

Əyri dibə yaxın düzdür: təxmini rəqəm də kifayətdir. Pulsuz EOQ kalkulyatorumuz saytımızdadır.

Ətraflı: link bioda.

—
How much to order at a time? Ordering cost against holding cost: the lowest point of the total is the EOQ. Example: 200 boxes, 12 orders a year, 1,200 in total. Free calculator: link in bio.

#logistika #ehtiyat #təchizatzənciri #satınalma #inventory #supplychain
```

LinkedIn text:

```
How much should you order at a time?

Order too little, and you pay for orders all year. Order too much, and you pay to keep the stock. The economic order quantity (EOQ) is the order size where the two costs together are lowest.

An example: 2,400 boxes a year, $50 per order, $6 to keep one box for a year.

• 50 at a time: 48 orders = $2,400 in ordering, $2,550 in total
• 800 at a time: $2,400 in holding, $2,550 in total
• 200 at a time: 12 orders a year, $1,200 in total

The total cost curve is flat near the bottom, so 150 or 300 boxes cost only a little more. Close is good enough; far off is expensive.

Try it with your own numbers in our free calculator:
https://merideladvisory.com/insights/tools/

And if you want the answer to stay current, we build refreshable models that recalculate as demand and costs change.

#Inventory #SupplyChain #Procurement #Logistics
```

## Fri 2026-12-25: Forecast accuracy

- Instagram Reel: `2026-12-25-forecast-accuracy-az.mp4` (56 s, Azerbaijani)
- LinkedIn video: `2026-12-25-forecast-accuracy-en.mp4` (46 s, English)

Instagram caption:

```
Proqnozunuz nə qədər yaxşıdır? Tək "orta xəta" rəqəmi ən baha problemi gizlədə bilər.

Nümunə: həftədə 100 qutu satırsınız.
A proqnozu: 110, 90, 110... Orta xəta 10%, amma xətalar bir-birini sıfırlayır.
B proqnozu: hər həftə 105. Orta xəta 5%, iki dəfə yaxşı görünür.

Amma B həmişə artıq göstərir: hər həftə rəfə 5 artıq qutu, ildə 260 lazımsız qutu.

İki şeyi ölçün: orta xətanı və meyli (həmişə artıq və ya əskik). Əvvəlcə meyli düzəldin.

Ətraflı: link bioda.

—
Is your forecast any good? Forecast B has half the average error of A, but it is always too high: 260 extra boxes a year. Measure the bias too. Link in bio.

#logistika #proqnoz #ehtiyat #təchizatzənciri #forecasting #supplychain
```

LinkedIn text:

```
Forecast B has half the average error of forecast A. It is still the worse forecast.

An example: you sell 100 boxes a week.

• Forecast A says 110, then 90, then 110 again. Average error: 10%. But the errors cancel out over time.
• Forecast B says 105, every single week. Average error: 5%. It looks twice as good.

B is always too high. Every week, five extra boxes land on the shelf: 260 a year that nobody needed, tying up cash and space.

So measure two things:
1. The average error: how far off the forecast is.
2. The bias: whether it is always too high, or always too low.

Fix the bias first. It is usually the cheaper problem to solve, and the more expensive one to ignore.

How to measure both:
https://merideladvisory.com/insights/forecast-accuracy/

We also build refreshable forecast reports, so the error and the bias update every week without anyone rebuilding them.

#Forecasting #SupplyChain #Inventory #Planning
```

## Mon 2027-01-04: The Middle Corridor (data video)

First "Supply chain in numbers" video: real figures, a map, sources on screen. One every other week in place of an explainer.

- Instagram Reel: `2027-01-04-middle-corridor-az.mp4` (63 s, Azerbaijani)
- LinkedIn video: `2027-01-04-middle-corridor-en.mp4` (51 s, English)
- Sources: Kazakhstan Ministry of Transport, March 2026 (cargo 2019–2025: 0.8, 0.8, 0.6, 1.5, 2.8, 4.5, 4.1 million tonnes; about 77,000 TEU in 2025); Azerbaijan Railways (ADY), January 2026 (18–25 days by block train, 35–45 days by sea via Suez). Map: Natural Earth.

Instagram caption:

```
Çindən Avropaya iki yol var: dənizlə, Süveyş kanalından keçərək, və ya Azərbaycandan keçən Orta Dəhlizlə.

📍 Marşrut: Qazaxıstan boyunca qatarla, Xəzərdən bərə ilə Bakıya, sonra Gürcüstan və Türkiyə üzərindən Avropaya.
⏱ Konteyner blok-qatarları: 18–25 gün. Dənizlə: 35–45 gün.
📈 Yük həcmi: 2019-da 0,8 milyon ton, indi ildə 4 milyon tondan çox. 2025-də təxminən 77 000 konteyner (TEU).

Şirkətlər üçün bu, yeni imkan və müqayisə ediləcək yeni xərclər deməkdir: hər sərhəd, hər təhvil-təslim, Xəzər keçidi. Yalnız daşıma tarifini yox, tam çatdırılma dəyərini müqayisə edin.

Mənbələr: Qazaxıstan Nəqliyyat Nazirliyi (2026), Azərbaycan Dəmir Yolları (yanvar 2026).

—
China to Europe in 18–25 days through Azerbaijan, against 35–45 by sea. Cargo on the Middle Corridor grew from 0.8 to over 4 million tonnes a year. Compare the full landed cost, not just the freight rate.

#ortadəhliz #logistika #Azərbaycan #Bakı #təchizatzənciri #middlecorridor #supplychain
```

LinkedIn text:

```
China to Europe: 18–25 days by train through Azerbaijan, against 35–45 days by sea via Suez.

The Middle Corridor runs by rail across Kazakhstan, by ferry over the Caspian Sea to Baku, then on through Georgia and Türkiye.

The numbers:
• Cargo on the corridor grew from 0.8 million tonnes in 2019 to 4.5 million in 2024, and about 4.1 million in 2025.
• About 77,000 containers (TEU) used it in 2025.
• Block trains reach Europe in 18–25 days.

Faster is not automatically cheaper. Each border, each handover between rail and ferry, and the Caspian crossing add cost and risk. Before moving a flow, compare the full landed cost of each route, not just the freight rate.

That comparison is a refreshable model we build: change the rates or the volumes, and the answer updates.

Sources: Kazakhstan Ministry of Transport (March 2026); Azerbaijan Railways, ADY (January 2026).

https://merideladvisory.com/

#MiddleCorridor #Logistics #SupplyChain #Azerbaijan #Freight
```

## Still to make

One a working day is enough to stay ahead (the Gemini voice allows about 10 lines a day). Make them in this order:

| Date | Topic | Article to link |
|---|---|---|
| Mon 2026-12-28 | Centre of gravity: where demand really sits once customers are weighted by volume, and where a warehouse should go | `/insights/warehouse-location/` |
| Wed 2026-12-30 | Landed cost: the real cost of an imported product (freight, duty, insurance, storage) | none yet (write one) |

No posts on Thursday 31 December or Friday 1 January (New Year and World Azerbaijanis Solidarity Day).
