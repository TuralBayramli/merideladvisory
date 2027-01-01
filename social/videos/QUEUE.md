# Video queue

Finished videos waiting to be posted, in date order (Tural's schedule of 27 December 2026; Baku times since 29 December: Azerbaijani Instagram at 13:00 Monday to Friday and 20:00 on Sunday; English Instagram at 18:30 (new videos at 13:00 up to 11 January 2027, while older ones use 18:30); LinkedIn at 09:30): true stories on Monday, Wednesday, Friday and Sunday, knowledge videos on Tuesday and Thursday, nothing on Saturday. The Azerbaijani version is a Reel on the Azerbaijani Instagram, the English version a Reel on the English Instagram (new, 27 December) and a video on the LinkedIn company page. Claude posts on both Instagram accounts through Buffer (Tural's standing yes, 29 December 2026). LinkedIn goes out through Typefully while its free plan has posts left (10 a month); after that he posts it himself.

The dates in the headings and in "Still to make" are the LinkedIn dates. Instagram takes the finished videos in this order a few days earlier and does not stop on public holidays (Tural, 29 December 2026).

The "Meridel daily video" task schedules every finished video here on both Instagram accounts, with the captions copied exactly, so check a caption before you push it. Files are in this folder, named `<date>-<slug>-az.mp4` and `<date>-<slug>-en.mp4` (1080×1920). The Monday planning run deletes the files and the section of every video whose date has passed; its row in `../CONTENT-LOG.md` stays.

New videos are made to the standard in `../BRAND.md` ("Videos"), at least a few days before their date. Add each one here with both captions.

Every video also goes into the Meridel video library (Tural's request, 15 December 2026): a private page with all videos and both captions, https://claude.ai/artifact/P8aPM932NnpHnoSGR3UvWt (slug b337d4d2-0a39-423c-990e-25074bb68ed1). After adding a video's section here, run `python3 social/library/add_to_library.py <id> <date> "<Title>" <az.mp4> <en.mp4> "<queue heading>"`, then publish `videos.json` and the two new `videos/<id>-az.mp4` / `-en.mp4` files from /home/claude/library to that artifact with publish_files (mode patch, base_version from get_artifact). The library keeps its own copies, so the Monday clean-up here doesn't remove anything from it.

## Mon 2026-12-28: The Ever Given blocks the Suez Canal

"True stories" / "Olmuş hadisə", story 2 (`../video/story/build_ever.py`). English 48 s, Azerbaijani 61 s. Sources are listed in `../voice/ever-given-en.txt`.

- Instagram Reel: `2026-12-28-ever-given-az.mp4`
- LinkedIn video: `2026-12-28-ever-given-en.mp4`

Instagram caption (Azerbaijani account):

```
Bir gəmi, altı gün, 422 gözləyən gəmi. 🚢

Mart 2021. Eyfel qülləsindən uzun olan Ever Given Süveyş kanalında köndələn qaldı. Dünya ticarətinin təxminən 12%-i bu kanaldan keçir. Mebel, qəhvə, hətta bağça cırtdanları da gecikdi. Balaca ekskavator isə internetin ulduzuna çevrildi.

Nəticə: istənilən yol xəbərdarlıqsız bağlana bilər. Yalnız bir yolla gələn malları bilin, onlar üçün sığorta ehtiyatı yaradın və ikinci yolu hazır saxlayın.

Bəs sizdə ilk olaraq nə bitərdi? Şərhdə yazın 👇
Hər həftə 4 yeni hadisə. İzləyin.

#logistika #təchizatzənciri #biznes #EverGiven #supplychain
```

English Instagram caption (English account):

```
In March 2021, one ship blocked the Suez Canal for six days and 422 ships had to wait. Any route can close without warning: know what comes only one way, keep safety stock for it, and have a second route ready. What would you run out of first?

#EverGiven #supplychain #logistics #business
```

LinkedIn text:

```
One ship. Six days. 422 ships waiting.

In March 2021 the Ever Given, 400 metres long, ran aground in the Suez Canal in strong wind and stopped sideways. About 12% of world trade normally passes through that canal.

The photo of one small digger next to a giant hull made the whole internet laugh. For the companies waiting, it was less funny. Furniture, coffee and even garden gnomes arrived late.

Tugboats and a high tide freed the ship on 29 March. The queue took until 3 April to clear.

Nobody could have predicted the date. But any company could have known which of its products depended on that one route.

Three questions worth an hour of your time:
- Which products reach us by only one route, port or supplier?
- How many days of stock do we hold for them, and is that longer than a realistic delay?
- What is the second route, what does it cost, and who decides to use it?

Safety stock for everything is expensive. Safety stock for the few items with no alternative is cheap insurance.

How to calculate it:
https://merideladvisory.com/insights/safety-stock/

What would you run out of first?

#SupplyChain #Logistics #SafetyStock #RiskManagement
```

## Tue 2026-12-29: Centre of gravity

- Instagram Reel: `2026-12-29-centre-of-gravity-az.mp4` (54 s, Azerbaijani)
- LinkedIn video: `2026-12-29-centre-of-gravity-en.mp4` (40 s, English)

Instagram caption (Azerbaijani account):

```
Anbarınız harada olmalıdır? Xəritənin ortası çox vaxt yanlış yerdir.

Nümunə: dörd müştəri. Üçü həcmin 10%-ni, biri isə 70%-ni alır.
Sadə orta nöqtə onların tam arasındadır. Amma hər müştəriyə həcminə görə çəki versəniz, mərkəz böyük müştəriyə tərəf sürüşür: bu, ağırlıq mərkəzidir.

Bu nümunədə ağırlıq mərkəzindən çıxan yük maşınları təxminən 32% az ton-kilometr qət edir.

Bu, başlanğıc nöqtəsidir: yolları, tarifləri və real yerləri nəzərə almır. Sonra real yerləri ümumi xərc və xidmət üzrə müqayisə edin.

Ətraflı: link bioda.

#logistika #anbar #ağırlıqmərkəzi #təchizatzənciri #warehouse #supplychain
```

English Instagram caption (English account):

```
Where should your warehouse go? Weight customers by volume and the centre moves: in this example, about a third fewer tonne-kilometres. Then compare real sites on cost and service. Link in bio.

#warehouse #supplychain #logistics #business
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

## Wed 2026-12-30: 28,800 bath toys lost at sea

"True stories" / "Olmuş hadisə", story 3, the first one in 3D (`../video/story3d/build_ducks.py`). English 60 s, Azerbaijani 58 s. Sources are listed in `../voice/rubber-ducks-en.txt`.

- Azerbaijani Instagram Reel: `2026-12-30-rubber-ducks-az.mp4`
- English Instagram Reel and LinkedIn video: `2026-12-30-rubber-ducks-en.mp4`

Instagram caption (Azerbaijani account):

```
28 800 vanna oyuncağı okeanda itdi. 🦆

Yanvar 1992, Sakit okean. Fırtına bir gəmidən 12 konteyneri suya atdı. Birinin içində ördəklər, tısbağalar, qurbağalar və qunduzlar var idi. Oyuncaqlar batmadı: 10 ay sonra ilk dəfə Alyaskada sahilə çıxdılar. Alimlər isə onların köməyi ilə okean axınlarını öyrəndilər.

Bu, indi də baş verir: 2025-ci ildə 1 478 konteyner dənizdə itib (World Shipping Council).

Nəticə: daşıyıcının məsuliyyəti məhduddur. Yük yola çıxmazdan əvvəl soruşun: onu kim sığortalayır?

Sizin yükü kim sığortalayır: siz, yoxsa təchizatçı? Şərhdə yazın 👇
Hər həftə 4 yeni hadisə. İzləyin.

#logistika #təchizatzənciri #biznes #idxal #sığorta
```

English Instagram caption (English account):

```
28,800 bath toys lost at sea. 🦆

January 1992, the Pacific Ocean. A storm threw 12 containers off a ship, and one was full of ducks, turtles, frogs and beavers. They did not sink. Ten months later, the first ones landed in Alaska, and scientists used them to study ocean currents.

It still happens: 1,478 containers were lost at sea in 2025 (World Shipping Council).

The lesson: the carrier's liability is limited. Before you ship, ask who insures the cargo.

Who insures yours, you or your supplier? Tell us below 👇
Four new true stories every week. Follow for the next one.

#supplychain #logistics #shipping #business #truestory
```

LinkedIn text:

```
In January 1992, 28,800 bath toys went overboard in the Pacific.

A storm threw twelve containers off a ship. One of them was full of plastic ducks, turtles, frogs and beavers. The toys had no holes, so they did not sink. Ten months later the first ones washed up in Alaska, and oceanographers used them to study how currents move.

It is a funny story, unless it is your container.

It still happens. The World Shipping Council counted 1,478 containers lost at sea in 2025. That is a tiny share of more than 280 million transported, but for the company waiting for the goods it is 100% of the order.

Three things to check before your next shipment:
- Who carries the risk at each point of the journey? The Incoterm in your contract decides.
- Who insures the cargo, and for what value? The carrier's own liability is limited by law, and often far below the value of the goods.
- What happens to your customers if this one container never arrives?

Insurance pays for the goods. It does not fill the shelf.

https://merideladvisory.com/

Who insures your cargo, you or your supplier?

#SupplyChain #Logistics #CargoInsurance #RiskManagement
```

## Sun 2027-01-03: The table that lost its legs (IKEA, new version)

"True stories" / "Olmuş hadisə", story 4, realistic remake (Tural approved it on 31 December 2026; the old cartoon version is not posted anywhere). Real Pexels clips and five 3D scenes: `../video/blender/story_flat.py`. English 50 s, Azerbaijani 48 s. Sources are listed in `../voice/flat-pack-en.txt`.

LinkedIn: 3 January. Instagram: scheduled by hand for Monday 4 January, 13:00 Baku, on both pages, so the daily task must not schedule it again. Switch on Instagram's AI label (`isAiGenerated: true`): some scenes are realistic computer-made ones.

- Azerbaijani Instagram Reel: `2027-01-03-flat-pack-az.mp4`
- English Instagram Reel and LinkedIn video: `2027-01-03-flat-pack-en.mp4`

Instagram caption (Azerbaijani account):

```
Masa avtomobilə sığmadı. Ayaqlarını çıxardılar. 🪑

İsveç, 1950-ci illər. IKEA işçisi masanı foto studiyasına aparmalı idi. Amma ayaqları üstündə olan masanın tutduğu yerin çoxu havadır.

2010-cu ildə eyni üsulu divanda sınadılar: qutu iki dəfə kiçildi, qiymət 349 avrodan 299 avroya düşdü.

Evdə mebeli özünüz yığırsınız, yoxsa usta çağırırsınız? 👇
Bunu mebel yığmağı sevən dostunuza göndərin.

#IKEA #mebel #qablaşdırma #logistika #təchizatzənciri
```

English Instagram caption (English account):

```
The IKEA table that did not fit in the car. So they took off its legs. 🪑

Sweden, the 1950s. A man from IKEA had to take a table to a photo studio. But a table with its legs on is mostly air.

In 2010 they did it again with a sofa: half the box, 7,477 fewer trucks a year, and the price went from €349 to €299.

Do you build your own furniture, or call someone? 👇
Send this to a friend who always has one screw left over.

#IKEA #furniture #packaging #logistics #supplychain
```

LinkedIn text:

```
In the 1950s, a table did not fit in a small car. So a man took off its legs.

He worked for a small Swedish furniture company called IKEA, and the table had to get to a photo studio. IKEA did not invent the flat pack. But it understood what the problem really was: a table with its legs on is mostly air, and the truck charges for that air too.

In 2010 the company did it again with a sofa. The new package was half the size. By its own figures, that took 7,477 trucks a year off the road, and the price fell from €349 to €299.

Many companies negotiate hard on the freight rate and never measure how full the truck is.

Three things to check this week:
- How much of the truck's space do your last ten loads really fill?
- Which products travel in a box much bigger than the product?
- Can your pallets be stacked, or does every one block the space above it?

A discount lowers the price of each truck. A better box lowers the number of trucks.

More on paying for a full or a shared truck:
https://merideladvisory.com/insights/ftl-vs-ltl/

What are you paying for, goods or air?

#SupplyChain #Logistics #Packaging #Freight
```

## Mon 2027-01-04: McDonald's Japan flew in its fries (new version)

"True stories" / "Olmuş hadisə", story 5, remade from real filmed clips (`../video/blender/story_fries.py`, clips from Pexels; no AI label needed). English 42 s, Azerbaijani 41 s. Sources are listed in `../voice/fries-by-plane-en.txt`. Approved by Tural on 31 December 2026. Instagram: Friday 1 January, 13:00 Baku, both pages.

- Azerbaijani Instagram Reel: `2027-01-04-fries-by-plane-az.mp4`
- English Instagram Reel and LinkedIn video: `2027-01-04-fries-by-plane-en.mp4`

Instagram caption (Azerbaijani account):

```
McDonald's kartof frini təyyarə ilə gətirdi. Niyə? 🍟

Yaponiya, dekabr 2014. Üç mindən çox restoranda yalnız kiçik porsiya satılırdı. Kartof Amerikadan gəmi ilə gəlirdi, amma qərb sahilindəki limanlarda əmək mübahisəsi işi ləngitdi. Şirkət min tondan çox kartofu təyyarə ilə gətirdi.

2021-ci ilin sonunda böyük porsiyalar yenə yoxa çıxdı. Bu dəfə səbəb Kanadadakı daşqınlar idi.

Dünya Bankına görə, təyyarə ilə daşıma adətən gəmidən 12–16 dəfə bahadır.

Siz böyük kartof əvəzinə neçə kiçik alardınız? Şərhdə yazın 👇

#McDonalds #kartoffri #Yaponiya #logistika #təchizatzənciri
```

English Instagram caption (English account):

```
Why did McDonald's put its fries on planes? 🍟

Japan, December 2014. More than 3,000 restaurants sold only small fries. The fries came from America by ship, and a labor dispute had slowed the West Coast ports. So the company flew in more than 1,000 tons.

At the end of 2021 the large ones disappeared again, this time after floods in Canada.

Air freight is typically priced 12 to 16 times higher than sea freight (World Bank).

How many small fries would you buy instead of one large? Tell us below 👇

#McDonalds #fries #Japan #supplychain #truestory
```

LinkedIn text:

```
In December 2014, you could not buy large fries at McDonald's in Japan.

The fries came from the United States by ship. A labor dispute had slowed the West Coast ports, and transit times to Japan at least doubled. More than 3,000 restaurants switched to small portions only, because some could have run out around New Year.

Then the company did something expensive. It flew in more than 1,000 tons of frozen fries and sent another 1,600 tons by sea from the East Coast. By 5 January, all sizes were back.

Seven years later it happened again, this time after floods near the port of Vancouver.

Air freight is typically priced 12 to 16 times higher than sea freight, according to the World Bank. Sometimes it is still the right decision. It is better to make it before the shelf is empty.

Three things to check this week:
- Which one product can you not sell without?
- How many days of stock do you hold, and how many days late could the next delivery be?
- Which second route or supplier could you use, and at what cost?

How to size the extra stock:
https://merideladvisory.com/insights/safety-stock/

What is your French fry?

#SupplyChain #Logistics #SafetyStock #RiskManagement
```

## Tue 2027-01-05: Landed cost

- Instagram Reel: `2027-01-05-landed-cost-az.mp4` (52 s, Azerbaijani)
- LinkedIn video: `2027-01-05-landed-cost-en.mp4` (40 s, English)

Instagram caption (Azerbaijani account):

```
Təchizatçı deyir: bir ədədi 10 manat. Amma məhsul sizə bu qiymətə başa gəlmir.

Daşıma, sığorta, gömrük rüsumu, liman və gömrük xərcləri, anbara daşıma və saxlama: hamısı birlikdə çatdırılma dəyəridir (landed cost).

Nümunə rəqəmlər:
📦 Təchizatçı A, uzaq: qiymət 10,00 ₼, çatdırılma dəyəri 15,00 ₼ (+50%)
📦 Təchizatçı B, yaxın, rüsum yoxdur: qiymət 12,00 ₼, çatdırılma dəyəri 14,20 ₼

Ucuz qiymət baha məhsul çıxır. Təchizatçıları qiymətə görə yox, çatdırılma dəyərinə görə müqayisə edin və hesablamanı yeniləyin: tariflər və rüsumlar dəyişir.

#logistika #idxal #təchizatzənciri #satınalma #landedcost #supplychain
```

English Instagram caption (English account):

```
A $10 product can really cost $15 once freight, duty, fees and storage are added. Compare suppliers on landed cost, not on price.

#landedcost #supplychain #logistics #business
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

## Wed 2027-01-06: Target in Canada, empty shelves and full warehouses

"True stories" / "Olmuş hadisə", story 6, the first one with real filmed clips (`../video/blender/story_target2.py`, clips from Pexels). English 47 s, Azerbaijani 48 s. Sources are listed in `../voice/target-canada-en.txt`. Approved by Tural on 31 December 2026. Instagram: Sunday 3 January, English 13:00 and Azerbaijani 20:00 Baku.

- Azerbaijani Instagram Reel: `2027-01-06-target-canada-az.mp4`
- English Instagram Reel and LinkedIn video: `2027-01-06-target-canada-en.mp4`

Instagram caption (Azerbaijani account):

```
Rəflər boş, anbarlar dolu. Bu necə ola bilər? 🛒

Kanada, 2013-cü il. Target yeni mağazalarını açdı, amma alıcılar boş rəflər gördü. Mal isə anbarda idi. Təxminən 75 000 məhsulun məlumatı sistemə tələsik yazılmışdı və komandanın öz hesablamasına görə, yalnız 30%-ə yaxını düzgün idi.

2015-ci ildə Target 133 mağazanın hamısını bağladı. Səbəb təkcə səhv məlumat deyildi, amma o, səbəblərdən biri idi.

Sizin sistemdə 10 məhsuldan neçəsinin ölçüsü düzgündür? Şərhdə yazın 👇

#Target #təchizatzənciri #logistika #biznes #anbar
```

English Instagram caption (English account):

```
Empty shelves, full warehouses. How is that possible? 🛒

Canada, 2013. Target opened its new stores, and shoppers found empty shelves. The goods were in the warehouse. The details of about 75,000 products had been typed in a hurry, and by the team's own estimate only about 30% were correct.

In 2015, Target closed all 133 stores. Bad data was not the only reason, but it was one of them.

Measure ten products yourself. How many are right in your system? Tell us below 👇

#Target #supplychain #logistics #business #truestory
```

LinkedIn text:

```
Empty shelves in the stores. Warehouses so full that trucks waited outside.

That was Target in Canada in 2013. The goods were there. The data about them was wrong.

The details of about 75,000 products had been typed in under time pressure. Some sizes were in inches instead of centimetres. By the team's own estimate, only about 30% of the data was correct. So cartons did not fit the shelves, and the system could not find goods that were in the building.

In January 2015 Target announced that it would close all 133 Canadian stores. Data was not the only reason. But it was one of them.

A check that takes one hour:
- Pick ten products, some fast and some slow.
- Measure and weigh the carton, and count the units inside.
- Compare with your system. Count how many are fully right.

If it is fewer than nine, fix the data before you buy the next system.

How to build reports on data you can trust:
https://merideladvisory.com/insights/automated-reporting/

How many of your ten would be right?

#SupplyChain #Logistics #MasterData #Retail
```

## Thu 2027-01-07: The Middle Corridor (data video)

First "Supply chain in numbers" video: real figures, a map, sources on screen. One every other week in place of an explainer.

- Instagram Reel: `2027-01-07-middle-corridor-az.mp4` (63 s, Azerbaijani)
- LinkedIn video: `2027-01-07-middle-corridor-en.mp4` (51 s, English)
- Sources: Kazakhstan Ministry of Transport, March 2026 (cargo 2019–2025: 0.8, 0.8, 0.6, 1.5, 2.8, 4.5, 4.1 million tonnes; about 77,000 TEU in 2025); Azerbaijan Railways (ADY), January 2026 (18–25 days by block train, 35–45 days by sea via Suez). Map: Natural Earth.

Instagram caption (Azerbaijani account):

```
Çindən Avropaya iki yol var: dənizlə, Süveyş kanalından keçərək, və ya Azərbaycandan keçən Orta Dəhlizlə.

📍 Marşrut: Qazaxıstan boyunca qatarla, Xəzərdən bərə ilə Bakıya, sonra Gürcüstan və Türkiyə üzərindən Avropaya.
⏱ Konteyner blok-qatarları: 18–25 gün. Dənizlə: 35–45 gün.
📈 Yük həcmi: 2019-da 0,8 milyon ton, indi ildə 4 milyon tondan çox. 2025-də təxminən 77 000 konteyner (TEU).

Şirkətlər üçün bu, yeni imkan və müqayisə ediləcək yeni xərclər deməkdir: hər sərhəd, hər təhvil-təslim, Xəzər keçidi. Yalnız daşıma tarifini yox, tam çatdırılma dəyərini müqayisə edin.

Mənbələr: Qazaxıstan Nəqliyyat Nazirliyi (2026), Azərbaycan Dəmir Yolları (yanvar 2026).

#ortadəhliz #logistika #Azərbaycan #Bakı #təchizatzənciri #middlecorridor #supplychain
```

English Instagram caption (English account):

```
China to Europe in 18–25 days through Azerbaijan, against 35–45 by sea. Cargo on the Middle Corridor grew from 0.8 to over 4 million tonnes a year. Compare the full landed cost, not just the freight rate.

#middlecorridor #supplychain #logistics #business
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

## Fri 2027-01-08: A box gave away a secret atomic bomb (Kodak)

"True stories" / "Olmuş hadisə", story 7, the first of the 2-week Instagram test, made from real filmed clips with two drawn shots (`../video/blender/story_kodak.py`, `kodak_shots.py`). English 44 s, Azerbaijani 45 s. Sources are listed in `../voice/kodak-box-en.txt`. Instagram: Tuesday 5 January, 13:00 Baku, both pages. Switch on Instagram's AI label (`isAiGenerated: true`): the atomic explosion is a realistic computer-made clip.

- Azerbaijani Instagram Reel: `2027-01-08-kodak-box-az.mp4`
- English Instagram Reel and LinkedIn video: `2027-01-08-kodak-box-en.mp4`

Instagram caption (Azerbaijani account):

```
Bir karton qutu gizli atom bombasını necə ələ verdi? 📦

Amerika, 1945-ci il. Kodakın yeni rentgen plyonkaları ləkəli çıxırdı. Səbəb plyonka yox, onun kartonu idi: karton radioaktiv idi.

Onu İndiana ştatında çay kənarındakı fabrik hazırlamışdı. Üç həftə əvvəl isə Nyu-Meksikoda, 1 600 km-dən çox uzaqda, ilk atom bombası gizli sınaqdan keçirilmişdi. Külək və yağış tozu çaya gətirmişdi.

Kodakın alimi J. H. Webb bunu yalnız 1949-cu ildə dərc etdi.

Evinizdəki qutunun haradan gəldiyini bilirsiniz? Şərhdə yazın 👇

#Kodak #tarix #maraqlıfaktlar #təchizatzənciri #logistika
```

English Instagram caption (English account):

```
How did a cardboard box catch a secret atomic bomb? 📦

America, 1945. New Kodak X-ray film came out with spots. The film was not the problem. The cardboard around it was radioactive.

It came from a mill on a river in Indiana. Three weeks earlier, more than 1,000 miles away in New Mexico, the first atomic bomb had been tested in secret. Wind and rain brought the dust to the river.

Kodak's scientist, J. H. Webb, published the story only in 1949.

Do you know where the box in your kitchen comes from? Tell us below 👇

#Kodak #history #truestory #supplychain #atomicbomb
```

LinkedIn text:

```
In 1945, a cardboard box caught a secret atomic bomb.

Customers of Kodak complained that new X-ray film was already spoiled. The film was fine when it left the machine. The cardboard around it was radioactive.

That cardboard came from a paper mill in Vincennes, Indiana, on the Wabash River. The bad run was made on 6 August 1945. Three weeks earlier, more than 1,000 miles away in New Mexico, the first atomic bomb had been tested in secret. Wind and rain carried the dust to the river, and the mill used that water.

A Kodak scientist, J. H. Webb, worked it out and published it in 1949. In the 1950s the government warned film makers about expected fallout. The people who lived there were not warned.

Kodak already chose its cardboard with great care. The problem came from the supplier's water, which was on nobody's list.

Three questions for your most important product:
- Which mill, farm or factory makes the material behind your supplier?
- What does that place depend on: water, power, one road, one more supplier?
- If a batch is bad, can you find out which one it was, and where it went?

You can't check everything. Start with the one material you can't sell without.

https://merideladvisory.com/

How far back can you trace your main material?

Sources: Webb, Physical Review, 1949; ORAU Museum of Radiation and Radioactivity; Bulletin of the Atomic Scientists, 1997.

#SupplyChain #Procurement #Traceability #RiskManagement
```

## Sun 2027-01-10: A book about flies for $23,698,655.93 (Amazon)

"True stories" / "Olmuş hadisə", story 8, the second of the 2-week Instagram test, made from real filmed clips with drawn price counters (`../video/blender/story_fly.py`, `fly_shots.py`; no AI label needed). English 45 s, Azerbaijani 44 s. Sources are listed in `../voice/fly-book-en.txt`. Instagram: Wednesday 6 January, 13:00 Baku, both pages.

- Azerbaijani Instagram Reel: `2027-01-10-fly-book-az.mp4`
- English Instagram Reel and LinkedIn video: `2027-01-10-fly-book-en.mp4`

Instagram caption (Azerbaijani account):

```
Milçəklər haqqında kitab Amazonda niyə 23 milyon dollar idi? 🪰

Aprel 2011. İşlənmiş kitab təxminən 35 dollara satılırdı. Yenisini isə iki mağaza satırdı və qiyməti kompüter proqramları qoyurdu.

Biri həmişə o birindən bir az ucuz olurdu. O biri isə həmişə 27% baha. Beləcə, qiymət hər gün qalxdı və 23 698 655,93 dollara çatdı. Üstəgəl 3,99 dollar çatdırılma.

Kimsə baxanda qiymət 106 dollara düşdü.

İnternetdə gördüyünüz ən qəribə qiymət nə olub? Şərhdə yazın 👇

#Amazon #kitab #maraqlıfaktlar #dataanalitika #biznes
```

English Instagram caption (English account):

```
Why did a book about flies cost $23 million on Amazon? 🪰

April 2011. Used copies cost about $35. But two shops sold it new, and computer programs set their prices.

One was always a little cheaper than the other. The other was always 27% more expensive. So the price climbed every day, up to $23,698,655.93. Plus $3.99 shipping.

Then someone looked, and it fell to $106.

What is the strangest price you have seen online? Tell us below 👇

#Amazon #books #truestory #dataanalytics #business
```

LinkedIn text:

```
In April 2011, a book about flies cost $23,698,655.93 on Amazon. Plus $3.99 shipping.

It was a respected biology book, out of print. Used copies started at about $35. A scientist at Berkeley wanted one for his lab and noticed that two sellers offered it new, for more than a million dollars each.

He watched the prices and worked out the two rules:
- Seller one set its price at 0.9983 times the other's.
- Seller two set its price at about 1.27 times the first one's.

Each rule looks sensible alone. Together, they raise the price by about 27% every round. Nobody had set a maximum, and for days nobody looked. When someone finally did, the price fell to $106.23.

The programs did exactly what they were told. What was missing was a limit and a person.

Three checks for any automatic price, order or report:
- What is the highest and lowest result we would ever accept?
- Who gets a message when the result goes outside that range?
- Who looks at the numbers every week, even when nothing seems wrong?

Automate the calculation. Keep a person responsible for the result.

How we think about reports that build themselves:
https://merideladvisory.com/insights/automated-reporting/

Which of your numbers has nobody looked at this month?

Sources: Michael Eisen, April 2011; The Scholarly Kitchen; Techdirt.

#DataAnalytics #Automation #Pricing #SupplyChain
```

## Tue 2027-01-12: Freight audit

- Instagram Reel: `2027-01-12-freight-audit-az.mp4` (58 s, Azerbaijani)
- LinkedIn video: `2027-01-12-freight-audit-en.mp4` (43 s, English)

Instagram caption (Azerbaijani account):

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

#logistika #daşıma #xərc #təchizatzənciri #freight #supplychain
```

English Instagram caption (English account):

```
Do you check freight invoices line by line, or just the total? Wrong weight bands, old fuel surcharges and duplicates add up. Compare every invoice with the contract before you pay. Link in bio.

#freight #supplychain #logistics #business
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

One a day is enough to stay ahead (the Gemini voice allows about 10 lines a day). Make them in this order. The first nine rows are the 2-week Instagram test (Tural, 31 December 2026): surprising true stories about all our services, one a day on both pages except Saturday; the knowledge videos are paused on Instagram until he decides. The word in brackets is the service that the lesson connects to.

| LinkedIn | Instagram | Topic | Article to link |
|---|---|---|---|
| Mon 2027-01-11 | Thu 7 Jan | True story: thieves stole about 2,700 tonnes of maple syrup in Quebec (2011 to 2012, about 18 million Canadian dollars) and put water in the barrels, until a stock check found it. [Inventory] [Canadian Encyclopedia](https://thecanadianencyclopedia.ca/en/article/great-canadian-maple-syrup-heist), [Global News](https://globalnews.ca/news/1589998/how-did-18-million-dollars-worth-of-maple-syrup-go-missing-from-a-warehouse-in-quebec) | `/insights/abc-xyz-analysis/` or the closest |
| Wed 2027-01-13 | Fri 8 Jan | True story: Samoa deleted a Friday: it skipped 30 December 2011 to share working days with Australia and New Zealand; staff were still paid. [Trade and transport] [Irish Times](https://www.irishtimes.com/news/samoa-sacrifices-24-hours-to-boost-trade-with-its-neighbours-1.16576), [RNZ](https://www.rnz.co.nz/international/pacific-news/201742/samoa-to-skip-a-day-tonight) | the closest |
| Thu 2027-01-14 | Sun 10 Jan | True story: one man, a small cart and 99 phones made a traffic jam on Google Maps in Berlin (Simon Weckert, 2020). Google did not confirm it: write "he says" or "he showed". [Routes and data] [Irish Times](https://www.irishtimes.com/news/world/europe/berlin-artist-hacks-google-maps-to-cause-fake-traffic-alert-1.4161745), [9to5Google](https://9to5google.com/2020/02/04/google-maps-hack/) | `/insights/logistics-dashboards/` or the closest |
| Fri 2027-01-15 | Mon 11 Jan | True story: he bought unlimited first-class flights for life (American Airlines' AAirpass, more than 10,000 flights); the airline later estimated about $1 million a year. Neutral tone: they disagreed in court. No $21 million without a strong source. [Cost to serve] [The Hustle](https://thehustle.co/aairpass-american-airlines-250k-lifetime-ticket/), [NPR](https://www.npr.org/transcripts/152286127) | `/insights/cost-to-serve/` |
| Sun 2027-01-17 | Tue 12 Jan | True story: one map found a killer: London 1854, cholera, John Snow and the water pump. Serious tone; don't say the map ended it; no health advice. [Data visualization] [London Museum](https://www.londonmuseum.org.uk/collections/london-stories/john-snow-cholera-broad-street-pump/), [UCLA](https://epi-snow.ph.ucla.edu/Stream2_BSPoutbreak_a.html) | `/insights/logistics-dashboards/` |
| Mon 2027-01-18 | Wed 13 Jan | True story: a student bought google.com for $12 and had it for about a minute (Sanmay Ved, 2015); Google offered $6,006.13 and doubled it for charity. [Websites] [CNN](https://money.cnn.com/2016/01/29/technology/google-domain-purchase), [NBC News](https://www.nbcnews.com/tech/tech-news/google-gave-much-money-guy-who-owned-google-com-minute-n506216) | the services page |
| Instagram only | Thu 14 Jan | True story: KFC ran out of chicken, a new short cut with a new opening; facts from the existing KFC script. Heading: "## Instagram only, 2027-01-14: ..." | none |
| Tue 2027-01-19 | Fri 15 Jan | True story: a bank wanted to send $7.8 million and sent about $900 million, because of a confusing screen; three people had checked it (Citibank, August 2020; ruling for the bank in September 2022 over the roughly $500 million not returned). [Clear dashboards and screens] [CMSWire](https://www.cmswire.com/digital-experience/bad-ux-cost-citibank-500m-what-went-wrong/), [CNBC](https://www.cnbc.com/2022/09/08/citigroup-wins-appeal-over-mistaken-revlon-wire-transfer.html) | `/insights/logistics-dashboards/` |
| Thu 2027-01-21 | Sun 17 Jan | True story: France ordered 341 new trains that were too wide for about 1,300 platforms; fixing them cost about €50 million (2014). [Data and networks] [RTÉ](https://www.rte.ie/news/2014/0521/618723-france) and one more reliable report | `/insights/automated-reporting/` or the closest |
| Fri 2027-01-22 | after the test | True story: Hershey could not deliver its Halloween sweets after a new computer system (1999) | `/insights/logistics-dashboards/` or the closest |
| Sun 2027-01-24 | after the test | True story: the "Yellow Fleet", ships trapped in the Suez Canal for eight years (1967 to 1975) | `/insights/middle-corridor/` or the closest |
| Mon 2027-01-25 | after the test | True story: a small fire in a chip factory (2000), and why one phone maker recovered and the other did not (Nokia and Ericsson) | `/insights/safety-stock/` |
| Tue 2027-01-26 | after the test | True story: Malcom McLean and the steel box that made shipping cheap (1956) | `/insights/landed-cost/` |
| Wed 2027-01-27 | after the test | True story: 413,793 KitKat bars (12 tonnes) stolen on the way from Italy to Poland (March 2026), and the batch codes used to look for them. Check first whether they were found. Start from [ABC7](https://abc7news.com/post/nestl-says-413793-kitkat-candy-bars-stolen-en-route-italy-poland/18802601/) and [RTÉ](https://www.rte.ie/news/business/2026/0328/1565683-nestle-kitkat) | `/insights/safety-stock/` or the closest |
| Thu 2027-01-28 | after the test | Knowledge: logistics emissions, how to count CO2 per shipment (tonne-km × emission factor), and why mode and load factor matter most | `/insights/logistics-emissions/` |
| Fri 2027-01-29 | after the test | True story: the lunchbox carriers of Mumbai and their colour codes | `/insights/otif/` or the closest |
| Sun 2027-01-31 | after the test | True story: the FedEx founder and the blackjack table | `/insights/cost-to-serve/` |
| Mon 2027-02-01 | after the test | True story: Norway runs out of butter before Christmas (2011): a diet trend, a wet summer and an import tariff; a man was caught at the border with about 90 kg. Start from [NPR](https://www.npr.org/sections/money/2011/12/13/143632326/a-rich-country-runs-out-of-butter) and [Life in Norway](https://www.lifeinnorway.net/norwegian-butter-crisis/) | `/insights/forecast-accuracy/` |
| Tue 2027-02-02 | after the test | Knowledge, data analytics: the monthly report made by hand, and how it can build itself (list the sources, automate the import, clean once, one data model, scheduled refresh) | `/insights/automated-reporting/` |
| Wed 2027-02-03 | after the test | Knowledge, data visualization: why nobody opens your dashboard (one page, one decision, a few numbers with targets) | `/insights/logistics-dashboards/` |
| Thu 2027-02-04 | after the test | True story: no beer, no Marmite (2020): pubs closed, so the yeast left over from brewing ran short. Start from [Food Manufacture](https://foodmanufacture.co.uk/Article/2020/06/12/Brewing-slowdown-hits-Marmite-production) and [NPR](https://www.npr.org/transcripts/879041017) | `/insights/safety-stock/` |
| Fri 2027-02-05 | after the test | True story: an old Excel file ran out of rows, and 15,841 Covid cases in England went unreported (25 September to 2 October 2020). Serious tone, no jokes about the illness. Start from [iTnews](https://www.itnews.com.au/news/file-format-fail-behind-englands-covid-case-underreporting-554318) and [The Conversation](https://theconversation.com/why-you-should-never-use-excel-to-count-coronavirus-cases-147681) | `/insights/automated-reporting/` |
| Sun 2027-02-07 | after the test | True story: one chart shows how Napoleon lost his army in Russia (1812; drawn by Minard in 1869): 422,000 men left and 10,000 came back. These are the chart's own figures; historians' numbers differ. Start from [Linda Hall Library](https://lindahall.org/charles-joseph-minard) and [DataHub](https://datahub.io/commons/napoleon-march) | `/insights/logistics-dashboards/` |
| spare | spare | True story: Excel changed gene names into dates, so scientists renamed about 27 human genes. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8357140), [Vice](https://www.vice.com/en/article/scientists-rename-human-genes-so-microsoft-excel-spreadsheets-dont-get-confused) | the closest |
| spare | spare | True story: an airline group said it would fly 18,000 unneeded flights to keep its airport places (winter 2021 to 2022; disputed; for logistics emissions). [Fortune](https://fortune.com/2022/01/13/lufthansa-ryanair-europe-eu-ghost-flights-airport-slots-pandemic/) | the closest |
| spare | spare | True story: how old a "fresh" apple is | the closest |
| spare | spare | True story: why bananas travel green | the closest |
| spare | spare | True story: why milk is at the back of the shop | the closest |
| spare | spare | True story: how containers fall off ships | the closest |
| spare | spare | True story: bath toys in a new short cut (Instagram only) | the closest |

Every story: check the facts in at least two reliable reports before writing, and see "True stories" in `../BRAND.md`. If a story does not hold up, replace it. Check that the article exists before linking it.

No LinkedIn posts on Thursday 31 December or Friday 1 January (New Year and World Azerbaijanis Solidarity Day). Instagram goes on as usual.
