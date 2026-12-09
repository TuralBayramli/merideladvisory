# Video queue

Finished videos waiting to be posted, in date order. Each goes out at 09:30 Baku time on its day (Monday, Wednesday or Friday, Tural's decision of 9 December 2026): the Azerbaijani version as an Instagram Reel, the English version on the LinkedIn company page. Tural posts both by hand. (Typefully can't upload video from the cloud sessions, and its free plan has only 10 posts a month, which the Tuesday and Thursday picture posts use.)

The "Meridel daily content" task sends Tural the day's two files and texts at about 07:20 Baku. Files are in this folder, named `<date>-<slug>-az.mp4` and `<date>-<slug>-en.mp4` (1080×1920). The Monday planning run deletes the files and the section of every video whose date has passed; its row in `../CONTENT-LOG.md` stays.

New videos are made to the standard in `../BRAND.md` ("Videos"), at least a few days before their date. Add each one here with both captions.

## Fri 2026-12-11: FTL vs LTL

- Instagram Reel: `2026-12-11-ftl-ltl-az.mp4` (39 s, Azerbaijani, manat)
- LinkedIn video: `2026-12-11-ftl-ltl-en.mp4` (28 s, English)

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

## Mon 2026-12-14: ABC-XYZ analysis

- Instagram Reel: `2026-12-14-abc-xyz-az.mp4` (66 s, Azerbaijani)
- LinkedIn video: `2026-12-14-abc-xyz-en.mp4` (49 s, English)

Instagram caption:

```
Minlərlə məhsul, hamısı üçün bir qayda?

Onda bəzi mallarda artıq ehtiyat yığılır, bəzilərində isə mal qurtarır.

ABC məhsulları dəyərinə görə sıralayır: az sayda A məhsulu satışların təxminən 80%-ini gətirir, B 15%-ini, uzun C siyahısı isə cəmi 5%-ini.
XYZ tələbin nə qədər sabit olduğuna baxır: X bərabər satılır, Y enib-qalxır, Z-ni proqnozlaşdırmaq çətindir.

İkisini birləşdirəndə hər qrup öz qaydasını alır. Məsələn, dəyərli və sabit mallarda ehtiyatı az saxlayın və sifarişi avtomatlaşdırın; ucuz və qeyri-sabit malları sifarişlə alın.

Ətraflı: link bioda.

—
Thousands of products, one rule for all? ABC sorts items by value (about 80/15/5% of sales), XYZ by how steady demand is. Combine them and every group gets its own stock rule. Link in bio.

#ehtiyat #anbar #logistika #ABCXYZ #inventory #supplychain
```

LinkedIn text:

```
Thousands of products, and one stock rule for all of them? Then some items pile up while others run out.

ABC-XYZ analysis fixes that in two steps.

ABC sorts items by value. Typically a small group of A items brings about 80% of sales, B items 15%, and the long tail of C items only 5%.

XYZ sorts them by how steady demand is. X items sell evenly, Y items go up and down, Z items are hard to predict.

Put the two together and every group gets its own rule:
- AX, valuable and steady: lean stock, automatic reordering.
- AZ, valuable but erratic: safety stock and a close weekly review.
- CZ, cheap and erratic: order on demand, or take it out of the range.

The result: less cash tied up in stock that hardly moves, and fewer shortages on the items that matter.

All it takes to start is 12 months of sales by item. How it works:
https://merideladvisory.com/insights/abc-xyz-analysis/

#Inventory #SupplyChain #ABCXYZ #Distribution
```

## Still to make

One a working day is enough to stay ahead (the Gemini voice allows about 10 lines a day). Make them in this order:

| Date | Topic | Article to link |
|---|---|---|
| Wed 2026-12-16 | Safety stock: working it out from demand swings and lead time, with a worked example (the 95% vs 99% angle was already a picture post on 2 December) | `/insights/safety-stock/` |
| Fri 2026-12-18 | OTIF: how to measure it per order and per line, and why one delivery can score 100% or 60% ("On time. But in full?" was already a picture post on 25 November) | `/insights/logistics-kpis/` |
| Mon 2026-12-21 | Incoterms: who pays for what, and where the risk passes to the buyer | none yet (write one) |
| Wed 2026-12-23 | Cross-docking: goods that go through the warehouse without being stored | none yet (write one) |
| Fri 2026-12-25 | Reorder point: when to order, from demand during the lead time plus safety stock | `/insights/safety-stock/` (or a new one) |
| Mon 2026-12-28 | EOQ: how much to order at a time, ordering cost against holding cost | `/insights/tools/` (EOQ calculator) |
| Wed 2026-12-30 | Forecast accuracy: measuring it, and why bias matters more than the average error | `/insights/forecast-accuracy/` |

No posts on Thursday 31 December or Friday 1 January (New Year and World Azerbaijanis Solidarity Day).
