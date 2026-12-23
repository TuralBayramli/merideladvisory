# Video queue

Finished videos waiting to be posted, in date order. Each goes out at 09:30 Baku time on its day (Monday, Wednesday or Friday, Tural's decision of 9 December 2026): the Azerbaijani version as an Instagram Reel, the English version on the LinkedIn company page. Tural posts both by hand. (Typefully can't upload video from the cloud sessions, and its free plan has only 10 posts a month, which the Tuesday and Thursday picture posts use.)

The "Meridel daily content" task sends Tural the day's two files and texts at about 07:20 Baku. Files are in this folder, named `<date>-<slug>-az.mp4` and `<date>-<slug>-en.mp4` (1080×1920). The Monday planning run deletes the files and the section of every video whose date has passed; its row in `../CONTENT-LOG.md` stays.

New videos are made to the standard in `../BRAND.md` ("Videos"), at least a few days before their date. Add each one here with both captions.

Every video also goes into the Meridel video library (Tural's request, 15 December 2026): a private page with all videos and both captions, https://claude.ai/artifact/P8aPM932NnpHnoSGR3UvWt (slug b337d4d2-0a39-423c-990e-25074bb68ed1). After adding a video's section here, run `python3 social/library/add_to_library.py <id> <date> "<Title>" <az.mp4> <en.mp4> "<queue heading>"`, then publish `videos.json` and the two new `videos/<id>-az.mp4` / `-en.mp4` files from /home/claude/library to that artifact with publish_files (mode patch, base_version from get_artifact). The library keeps its own copies, so the Monday clean-up here doesn't remove anything from it.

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

## Mon 2026-12-28: Centre of gravity

- Instagram Reel: `2026-12-28-centre-of-gravity-az.mp4` (54 s, Azerbaijani)
- LinkedIn video: `2026-12-28-centre-of-gravity-en.mp4` (40 s, English)

Instagram caption:

```
Anbarınız harada olmalıdır? Xəritənin ortası çox vaxt yanlış yerdir.

Nümunə: dörd müştəri. Üçü həcmin 10%-ni, biri isə 70%-ni alır.
Sadə orta nöqtə onların tam arasındadır. Amma hər müştəriyə həcminə görə çəki versəniz, mərkəz böyük müştəriyə tərəf sürüşür: bu, ağırlıq mərkəzidir.

Bu nümunədə ağırlıq mərkəzindən çıxan yük maşınları təxminən 32% az ton-kilometr qət edir.

Bu, başlanğıc nöqtəsidir: yolları, tarifləri və real yerləri nəzərə almır. Sonra real yerləri ümumi xərc və xidmət üzrə müqayisə edin.

Ətraflı: link bioda.

—
Where should your warehouse go? Weight customers by volume and the centre moves: in this example, about a third fewer tonne-kilometres. Then compare real sites on cost and service. Link in bio.

#logistika #anbar #ağırlıqmərkəzi #təchizatzənciri #warehouse #supplychain
```

LinkedIn text:

```
Where should your warehouse go? The middle of the map is often the wrong answer.

An example with four customers. Three take 10% of the volume each; one takes 70%.

• The plain middle sits right between them.
• Weight each customer by its volume, and the centre moves towards the big one. That is the centre of gravity.
• In this example, trucks from the centre of gravity drive about a third fewer tonne-kilometres (−32%).

It is a starting point, not the answer. It uses straight lines, treats every lane as the same rate, and may land where no warehouse is for rent. Use it to see where your demand really sits, then compare a short list of real sites on total cost and delivery service.

How to go from one point to a real site decision:
https://merideladvisory.com/insights/warehouse-location/

We also build this as a refreshable model: update the shipments and the rates, and the comparison updates with them.

#Logistics #SupplyChain #Warehousing #NetworkDesign
```

## Wed 2026-12-30: Landed cost

- Instagram Reel: `2026-12-30-landed-cost-az.mp4` (52 s, Azerbaijani)
- LinkedIn video: `2026-12-30-landed-cost-en.mp4` (40 s, English)

Instagram caption:

```
Təchizatçı deyir: bir ədədi 10 manat. Amma məhsul sizə bu qiymətə başa gəlmir.

Daşıma, sığorta, gömrük rüsumu, liman və gömrük xərcləri, anbara daşıma və saxlama: hamısı birlikdə çatdırılma dəyəridir (landed cost).

Nümunə rəqəmlər:
📦 Təchizatçı A, uzaq: qiymət 10,00 ₼, çatdırılma dəyəri 15,00 ₼ (+50%)
📦 Təchizatçı B, yaxın, rüsum yoxdur: qiymət 12,00 ₼, çatdırılma dəyəri 14,20 ₼

Ucuz qiymət baha məhsul çıxır. Təchizatçıları qiymətə görə yox, çatdırılma dəyərinə görə müqayisə edin və hesablamanı yeniləyin: tariflər və rüsumlar dəyişir.

—
A $10 product can really cost $15 once freight, duty, fees and storage are added. Compare suppliers on landed cost, not on price.

#logistika #idxal #təchizatzənciri #satınalma #landedcost #supplychain
```

LinkedIn text:

```
Your supplier quotes $10 a unit. That is not what the product costs you.

Add freight, insurance, duty, port and customs fees, transport to your warehouse and storage, and you get the landed cost.

An example (per unit):
• Supplier A, far away: price $10.00, landed cost $15.00, 50% above the invoice
• Supplier B, closer and with no duty: price $12.00, landed cost $14.20

The cheaper price is the more expensive product.

So compare suppliers on landed cost, not on price, and keep the numbers current: freight rates and duties change. We build this as a refreshable model, so the comparison updates when rates do.

https://merideladvisory.com/

#Procurement #SupplyChain #Logistics #Import #Sourcing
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

## Wed 2027-01-06: Freight audit

- Instagram Reel: `2027-01-06-freight-audit-az.mp4` (58 s, Azerbaijani)
- LinkedIn video: `2027-01-06-freight-audit-en.mp4` (43 s, English)

Instagram caption:

```
Daşıma fakturalarını sətir-sətir yoxlayırsınız, yoxsa yalnız yekun məbləğə baxırsınız?

Adətən bu, fırıldaq yox, səhvdir:
⚖️ yanlış çəki dərəcəsi
⛽ köhnə yanacaq əlavəsi
➕ heç kimin istəmədiyi xidmət
📄 iki dəfə hesablanmış eyni yük

Nümunə rəqəmlər: daşıyıcı 518 ₼ hesablayır, müqaviləyə görə isə 448 ₼ olmalıdır. Bir fakturada 70 ₼ artıq.

Müqaviləni cədvələ köçürün, hər göndərişin dəyərini hesablayın və ödənişdən əvvəl faktura ilə müqayisə edin. Bir daşıyıcı və üç aylıq faktura ilə başlayın.

Ətraflı: link bioda.

—
Do you check freight invoices line by line, or just the total? Wrong weight bands, old fuel surcharges and duplicates add up. Compare every invoice with the contract before you pay. Link in bio.

#logistika #daşıma #xərc #təchizatzənciri #freight #supplychain
```

LinkedIn text:

```
Do you check your freight invoices, or just the total?

It is rarely fraud. It is usually one of four mistakes:
• the wrong weight band
• an old fuel surcharge
• an extra service nobody asked for
• the same shipment billed twice

An example, one shipment: the carrier bills $518, the contract says $448. That is $70 too much on a single invoice.

The check is simple. Put the contract into a table, calculate what every shipment should cost, and compare it with the invoice before you pay.

You win twice: money back now, and clean lane-by-lane cost data for your next freight tender. Start with one carrier and three months of invoices.

How to set it up:
https://merideladvisory.com/insights/freight-audit/

We also build this check as a refreshable model, so every new invoice batch is compared automatically.

#Logistics #Freight #SupplyChain #CostControl
```

## Still to make

One a working day is enough to stay ahead (the Gemini voice allows about 10 lines a day). Make them in this order:

| Date | Topic | Article to link |
|---|---|---|
| Fri 2027-01-08 | Logistics emissions: how to count CO2 per shipment (tonne-km × emission factor), and why mode and load factor matter most | `/insights/logistics-emissions/` |

No posts on Thursday 31 December or Friday 1 January (New Year and World Azerbaijanis Solidarity Day).
