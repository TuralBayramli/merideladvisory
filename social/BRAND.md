# Meridel Advisory: brand guide for social content

Read this before making any post, story, video or caption. Read `CONTENT-LOG.md` too, so nothing is repeated.

## Who we are

Meridel Advisory is a supply chain and logistics consultancy. We design how goods move; we don't move them: we sell no transport, trucks or warehouse space. Our job is to find and fix logistics problems, above all **cost to serve**: what it really costs to deliver to each customer, product and channel, and where the margin leaks. Around that we build the models behind logistics decisions (stock, warehouse network, delivery, route and mode, freight emissions) and the dashboards to run them. Founder: Tural Bayramli. Based in Warsaw and Baku; meetings in person or online. Website: https://merideladvisory.com (English) and https://merideladvisory.com/az/ (Azerbaijani).

Slogan: "We find your position. Together, we chart the course." / "Mövqeyinizi müəyyən edirik. İstiqaməti birlikdə qururuq."

Region wording: "from Europe to Asia and the Gulf" / "Avropadan Asiyaya və Körfəzə qədər". Never "from Europe to China" alone: Dubai readers must see themselves in it.

## Services (use these names)

| English | Azerbaijani |
|---|---|
| Transport and corridors | Daşıma və dəhlizlər |
| Networks and warehouses | Şəbəkələr və anbarlar |
| Inventory | Ehtiyat |
| Cost to serve | Xidmət xərci |
| Logistics emissions | Logistika emissiyaları |
| Refreshable models and dashboards | Yenilənən modellər və panellər |
| Websites | Veb-saytlar |

Websites were added by Tural on 28 December 2026. They sit beside the supply chain work and never replace it: supply chain comes first in every introduction. Name no past website projects and no results for them. Content made with AI is not a service we offer: Tural removed it on 29 December 2026.

Starter offers to mention in posts and messages:

- **Cost-to-serve snapshot** (the core offer): which customers, products and channels lose money once delivery, warehousing and service costs are counted.
- **Free mini-analysis:** send 12 months of sales by item; within 5 days we send an ABC-XYZ chart and three findings.
- **Stock health check:** ABC-XYZ and safety stock review, showing where cash is stuck.
- **Logistics cost check:** cost per order, per drop and per delivery route, and where it can come down.
- **Refreshable reporting build (offer it with every analysis, Tural 15 December 2026):** we don't stop at consulting or a one-off report. We build the analysis as refreshable data flows and models (Power Query, Excel, Alteryx, Tableau Prep, Python) and interactive dashboards (Power BI, Tableau, Looker), so the client always sees the latest results. Mention it as an extra benefit in emails, one-pagers, posts and calls.
- **Warehouse location check (centre of gravity):** where a warehouse, hub or depot should sit, found from customer locations weighted by volume, then a comparison of the real candidate sites on transport cost and delivery time. It needs only delivery addresses (or towns) and volumes. Article: `/insights/warehouse-location/`.
- **Route and landed-cost comparison** for one trade lane, only for companies that already ship across borders.
- **Freight CO₂ baseline** with the GLEC Framework and ISO 14083.
- **Free first call** (20 minutes).

## Audiences and languages

| Market | Who | Language | Main channels |
|---|---|---|---|
| Azerbaijan (Baku) | Owners and directors of distributors, wholesalers, retail chains, e-commerce sellers, food producers and manufacturers | Azerbaijani first, English underneath | Instagram, WhatsApp, LinkedIn |
| UAE (Dubai) | Distributors, retailers, e-commerce and trading companies with real delivery and stock costs | English | LinkedIn |
| Poland | Distributors, manufacturers and e-commerce companies | English (Polish later) | LinkedIn |
| Türkiye | Food and beverage producers, exporters, manufacturers, distributors and retail chains | Turkish | Email, LinkedIn |

Who we look for: any company where logistics is a big cost or a daily headache, at home or across borders. Trading between countries is a plus, never a requirement.

Positioning everywhere: we find where logistics eats the margin and fix it, starting with cost to serve. Knowing the lanes between Europe, the Caspian, Central Asia and the Gulf is an extra for companies that trade across them, not the whole story. At most one post in three is about routes or corridors.

## Voice

- Plain, practical and specific. One idea per post. A concrete example or number in every post.
- Talk about money and time: stock tied up, cost per order, transit days, late deliveries.
- No hype words: revolutionize, unlock, game-changer, synergy, cutting-edge, leverage (as a verb).
- Numbers must be defensible. Use ranges ("around 80%"), label examples as examples, and never invent statistics or results.
- No emojis on LinkedIn. At most one or two on Instagram.
- Azerbaijani must read as if written in Azerbaijani, not translated word for word. Use the service names above. Write "Bakı", "Varşava", "Dubay".
- LinkedIn posts go on the Meridel Advisory company page, not a personal profile: write as the company ("we", "at Meridel"), sharing what we see in practice. Tural can be named as founder where it helps, never as "I".

## Never

- Sound like a freight forwarder, carrier or 3PL. We don't quote freight, move cargo or rent space.
- Name clients, past or current employers, or the logistics companies and carriers we work with.
- Claim results we can't prove, or show client data.
- Use third-party logos or brand marks, or draw known characters.
- Use photos from anywhere except Pexels (record each in `photos/CREDITS.md`) or our own drawings and charts.
- Use music with lyrics, or tracks registered for copyright claims. Calm instrumentals only.

## Look

- Colours: navy `#14213a`, gold `#c2a574`, ivory `#efe9dd`; light grey-blue `#b9c2d3` and `#9aa6bd` for secondary text. Nothing else.
- Type: Newsreader (headings, big numbers) and IBM Plex Sans (everything else), from `node_modules/@fontsource-variable`.
- Story frames: flat navy background, no gradients or glows (they band after WhatsApp and Instagram compression).
- Logo: `public/brand/meridel-logo-ivory.svg` (horizontal) and `meridel-logo-stacked-ivory.svg`. The mark is the gold globe with one gold meridian and a point at Baku's latitude.

## Formats and builders

| Format | Size | Builder |
|---|---|---|
| Photo post (Instagram AZ+EN, LinkedIn EN) | 1080 × 1350 | `posts/build_posts.py` (add an entry to `POSTS`) |
| Pinned Instagram row | 3 × 1080 × 1440 | `posts/build_pinned.py` |
| Contact card ("where to find us"), post and story, Azerbaijani and English | 1080 × 1350 and 1080 × 1920 | `posts/build_contact.py` |
| Story frame | 1080 × 1920; keep text between y 250 and 1660 | `stories/build_stories.py` |
| Reel / video | 1080 × 1920 | `video/` (see `README.md`) |

Everything renders with Python Playwright into `social/out/` (git-ignored). New photos: find a Pexels photo ID, then run the **Fetch photos** workflow with `name|pexels-id`.

## Videos

Tural's standard for every new video (8 and 9 December 2026), as in `video/ftl-ltl-en.html` and `video/ftl-ltl-az.html`:

- Vertical 1080 × 1920. Make both versions of every video: English for LinkedIn, Azerbaijani for Instagram (as a Reel) and WhatsApp.
- Usually 25 to 40 seconds (30 December 2026, see "Made for Instagram's ranking"). The voice is not sped up.
- Always a spoken voice-over, with a calm instrumental track quietly underneath (`add_music.py --under-voice`; `elegant.mp3` is the track for the illustrated videos from 21 December 2026: Tural chose this lighter corporate track, kept well under the voice).
- English voice: Azure `en-US-AndrewMultilingualNeural` at rate +12%, if the key works: since 27 December 2026 Azure answers 401 (key refused), so English uses `gemini:Charon` with an English style line until Tural renews it. Azerbaijani voice: Google Gemini `gemini:Charon`, with the style line in `voice/xidmet-xerci-30.txt`. Never Azure's Babek for Azerbaijani: Tural found its pronunciation and intonation poor.
- The Gemini key is free and allows about 10 speech requests a day (one per paragraph), so keep a script to about 5 paragraphs and make one video a day (4 or 5 lines in each language). The limit resets at midnight Pacific time (09:00 Warsaw).
- Look: light and illustrated, not dark navy. Ivory paper, navy ink, gold for "yours", sky and grey-blue for shared or other companies, madder for cost; cartoon people, trucks and pallets drawn in the page; the series label at the top ("Supply chain explained" / "Təchizat zənciri sadə dillə").
- Teach, don't only sell: explain one supply chain idea simply (FTL and LTL, ABC-XYZ, safety stock, reorder point, OTIF, Incoterms, cross-docking), with a worked example. The Azerbaijani audience comes first.
- Write the script first, one paragraph per scene, numbers as words. Time the page to the voice with `video/time_to_voice.py` (see `README.md`), so words, rows and figures appear when the voice says them.
- Label example figures as examples, on screen and in the caption. In the Azerbaijani version, use manat (AZN).
- Every video comes with three texts: Azerbaijani Instagram, English Instagram and LinkedIn, as below.
- Every video also goes on the website: the matching article in `src/content/insights/en/` and `az/` (a new article if there is none) gets a 720p copy and a poster in `public/videos/` through its `video` field.
- After each new video, update the notes of Tural's private team room page (artifact 19744851-e570-4ea2-8dbc-fa1816b2b294): db_get then db_write `reports/video` (finished videos with dates, next topics) and `reports/insta` (this week's videos), with today's date in `updated`. Its `decisions` collection holds tasks from his meetings there: start them only when he writes "do the team decisions" in the main chat.

### Made for Instagram's ranking (every new video)

Tural, 30 December 2026: make the videos the way that works best with Instagram's algorithm. Instagram names watch time, likes and sends as its strongest signals, and sends count most for reaching people who don't follow us. Where an older line in this guide differs, this section wins.

- **First second:** the most surprising sentence is spoken and shown at once, with something moving. No logo, date, series label or title card at the start. The logo comes only at the end.
- **Hook:** name a thing everybody knows (a food, a shop, a brand, a ship) and leave a question open. "KFC ran out of chicken. The chicken was not the problem." Not "What is OTIF?". It must be true: no invented danger, no health claims, no "they hide this from you".
- **Length:** 25 to 40 seconds, one idea. About 60 to 90 spoken words in English; cut the script, never speed up the voice. Go longer only when the story really needs it.
- **Pace:** a new picture every 2 to 3 seconds, and one new fact in every scene. The answer to the hook comes near the end, not in the second scene.
- **Without sound:** every line is on screen in big letters, inside the safe area (y 250 to 1660).
- **End:** one line that gives a reason to send it, for example "Send this to a friend who loves KFC" / "Bunu KFC sevən dostunuza göndərin", then the usual last line. No long business lesson: one short sentence is enough, the rest goes in the caption.
- **Caption:** the first line is a second hook with the words people search for. Then 2 to 4 short lines, one easy question, and 3 to 5 exact hashtags.
- **Cover:** a clear picture with at most 5 big words.
- **Honest label:** if a video has realistic scenes that were generated, switch on Instagram's AI label when posting (`isAiGenerated: true` under `metadata.instagram` in Buffer). Realistic AI video without the label is not recommended to new people. Real Pexels clips and cartoon or toy looks don't need it.
- **Check before rendering:** would someone with no interest in logistics stop in the first second, and who would they send it to? If there is no clear answer, rewrite the hook.

### True stories (Monday, Wednesday, Friday, Sunday)

Tural's decisions: 23 December 2026, the explainers teach but followers come for something different; 27 December, four stories a week, because the first one (KFC) brought about 2,000 views on Instagram and new followers, and "more cool, 2D or 3D". Series name: "True stories" / "Olmuş hadisə".

- 3D is the look from story 3 on: `video/story3d/` (`kit.js` has the toys, sea, ship, container, globe, beach, studio and light; `base3d.html` is the shell; copy `build_ducks.py` and write new shots like `ducks_shots.js`). It is drawn with three.js, about half a second a frame here, so a video takes 15 to 25 minutes to render: run it in the background. Then re-encode the final once with `-c:v libx264 -b:v 3800k -maxrate 6000k -bufsize 9000k -c:a copy` (3D files come out at about 40 MB; the library takes at most 32 MB a file and 64 MB a save). The 2D stories are in `video/story/` (`build_ever.py`, `ever_shots.js`, `base.html`); use 2D shots where 3D adds nothing.
- Look: cinematic, saturated, full-colour screens, Anton in big sizes, hard cuts every 2 to 4 seconds, a caption for every line so it works without sound. The hook is on screen in the first frame.
- Shape: what happened (hook), why, how bad it got (with one funny true detail), one short sentence on what we take from it, then a reason to send it. The question to the viewer goes in the caption. The last line is "Follow for more stories" / "Yeni məlumatlar üçün səhifəmizi izləməyə davam edin" (Tural, 28 December 2026; never "Növbəti hadisə üçün izləyin").
- No series label on the video: "True stories" and "Olmuş hadisə" are only our own name for the series (Tural, 28 December 2026).
- Only real, well-documented events. Check every date and number against at least two reliable reports and list them at the top of the voice script. Naming the well-known company in the story is fine; leave out logistics providers' names. Never clients, employers or partners. Neutral and good-humoured, never mocking.
- Draw no real logos, mascots, packaging or adverts.
- Voice: the storyteller style lines in `voice/rubber-ducks-az.txt` and `-en.txt`, both `gemini:Charon`. Only 4 paragraphs a language go to Gemini; the closing "Meridel Advisory." is copied from an earlier video.
- Check with `video/story/check.py` (one small sheet per language); after render.py, mix quiet sound effects with `video/story/sfx.py`, then `add_music.py --under-voice` with `digital.mp3`.

## Captions

**Instagram, two accounts:** the Azerbaijani account (@merideladvisory) gets an Azerbaijani caption only, the English account (@merideladvisory.en) an English one (from 27 December 2026; before that one caption held both languages). 3 to 5 hashtags each, for example `#logistika #təchizatzənciri #anbar` and `#supplychain #logistics #business`. Links aren't clickable in captions, so say "link bioda" / "link in bio".

**LinkedIn (company page):** English, 120 to 220 words. The first line has to make people stop scrolling. Use short paragraphs and one concrete example. Link the matching article and add 3 or 4 hashtags (`#SupplyChain #Logistics #Inventory #MiddleCorridor`).

Suggested times (Baku time; Dubai is the same time zone, UTC+4):

The weekly schedule (Tural's decision, 27 December 2026). Times since 29 December 2026: Azerbaijani Instagram at 13:00 Monday to Friday and 20:00 on Sunday; English Instagram at 18:30 (new videos at 13:00 up to 11 January 2027, while older ones use 18:30); LinkedIn at 09:30.

| Day | Azerbaijani Instagram | English Instagram | LinkedIn company page |
|---|---|---|---|
| Monday | True story, Reel | True story, Reel | True story (English) |
| Tuesday | Knowledge video, Reel | Knowledge video, Reel | Knowledge video (English) |
| Wednesday | True story, Reel | True story, Reel | True story (English) |
| Thursday | Knowledge video, Reel | Knowledge video, Reel | Knowledge video (English) |
| Friday | True story, Reel | True story, Reel | True story (English) |
| Saturday | nothing | nothing | nothing |
| Sunday | True story, Reel | True story, Reel | True story (English) |

- Claude posts every new video on both Instagram accounts through Buffer, without asking each time (Tural's standing yes, 29 December 2026). The "Meridel daily video" task does it, and no other task posts there. Tural posts on Facebook himself. LinkedIn goes out through Typefully; its free plan allows 10 posts a month, and when they are used up Tural posts the rest himself (his decision, 23 December 2026).
- No picture days any more. One knowledge video every other week is a data video. Finished videos and their captions wait in `videos/` (see `videos/QUEUE.md`).
- No stories for now (Tural, 9 December 2026: not worth it until there are more followers).
- Instagram does not stop on public holidays (Tural, 29 December 2026). It runs a few days ahead of the dates in the video queue, which are the LinkedIn dates.
- No LinkedIn posts on public holidays in Azerbaijan (31 December and 1 January, Novruz, Ramadan and Gurban holidays). Nothing anywhere on 20 January, a day of mourning, unless Tural decides otherwise.

## Outreach emails

First emails to companies Tural doesn't know yet. A scheduled task ("Meridel daily lead list") researches about 40 new companies every weekday at 12:38 Warsaw time, 200 a week (Tural's target, 10 December 2026), and drafts their emails in the private lead tracker. Tural approves each day's batch in his main Meridel chat, and Claude sends it the next working day from 10:00 Baku time. Nothing is sent without his OK on that batch.

- **Language:** Azerbaijani for Azerbaijani companies, Turkish for Turkish companies (their signature links to the Turkish site, merideladvisory.com/tr/). English for UAE and Polish companies, and for international groups' branches or plants in Azerbaijan or Türkiye (their managers often don't read the local language).
- **Length:** 90 to 150 words. Short paragraphs; no attachments; at most one link (the website, in the signature).
- **Sender:** Tural Bayramli <turalbayramli@merideladvisory.com>, sent from the company Gmail (merideladvisory@gmail.com), where replies also arrive.
- **Tone:** warm and respectful, never pushy. A formal greeting ("Hörmətli Fərhad bəy," / "Dear Mr Garashov,"; "Hörmətli həmkarlar," / "Dear team," when no name is known), one line on who Tural is, a sincere word about what they have achieved, and a thank-you at the end.
- **Order:** the specific reason you're writing (with what you read), one useful observation about where their logistics cost or margin may leak, what Meridel does (cost to serve first), the line that we don't sell transport, then one small ask: whether they'd like a one-page example for their case, built on illustrative numbers. The free 20-minute call comes after they reply.
- **Which observation:** cost to serve is the default. For distributors, retailers and producers with several warehouses, a new hub, a planned move or many delivery points, make it about warehouse location instead (centre of gravity: where demand really sits once each customer is weighted by volume, and what a better site would save in transport and delivery time). We don't mention this strength enough.
- **Refreshable tools (Tural, 15 December 2026):** where it fits, add one short clause that we don't stop at a one-off report: we can build a refreshable tool or dashboard, so the team always sees the latest cost-to-serve results as new orders come in. Use it in one-pagers, follow-ups and calls too. Azerbaijani: "birdəfəlik hesabatla kifayətlənmirik: yenilənən alət və ya panel qururuq ki, nəticələri həmişə görəsiniz". Turkish: "tek seferlik bir raporla kalmıyoruz: sonuçları her zaman görebilmeniz için güncellenebilir bir araç veya panel kuruyoruz".
- **Where we are based (Tural, 22 December 2026):** in emails to European companies (Poland, Czechia, Lithuania, Latvia, Estonia, Romania, Hungary and the rest of Europe) mention only Warsaw: "a supply chain consultancy in Warsaw", never Baku. Everywhere else (Azerbaijan, Türkiye, Georgia, Central Asia, the Gulf) keep "Baku and Warsaw". This also goes for drafts already in the tracker: correct them when sending.
- **No data in a first email:** never ask for data at first contact. The free mini-analysis is offered only after a first conversation, under an NDA, with item codes and monthly quantities only (no customer names or prices).
- **Seminars:** free seminars are only for groups (associations, chambers, trade houses): 30 minutes online, built on a made-up example, where attendees fill in their own numbers privately and share nothing.
- **Subject:** short and specific to them, for example "Karton qutu: hansı müştəri marjanı azaldır?" or "Surge: which markets really pay back?". No "Partnership opportunity", no capitals, no exclamation marks.
- **Addresses:** only general business addresses (info@, sales@, office@) published on the company's own website or an official listing (a government agency, chamber, stock-exchange disclosure or trade-fair page), with a note of where each was found. Never guess an address, never use a personal one, and never take one from contact-data sites or bought lists.
- **Sources (Tural's rule from 3 December 2026):** always use better and newer sources. Prefer the address on the company's own site; use an official listing only when it is recent (older lists, such as the Economic Zones resident list, produced bounces). Check the company is still operating, write only about recent, confirmed news, and never call something "planned" unless the source says so this year.
- **Pace:** up to 40 new emails a day across Azerbaijan, the UAE, Poland and Türkiye (Tural's decision, from 3 December 2026), each sent on its own (never in CC or BCC) and spaced a few minutes apart from 10:00 Baku time (Polish companies from 10:00 Warsaw time). The mailbox is checked three times each working day, around 10:00, 13:00 and 16:00 Warsaw time. If 3 or more emails bounce in a day, consider going back to 30. One reminder after 7 days in the same thread, then stop. Anyone who says no is never written to again.

**Reminders** (approved by Tural, 10 December 2026). Sent once, 7 days or more after the first email, as a reply in the same thread with the greeting from the first email, the logo signature and no web address. Partners that were offered a seminar get the second version.

```
Ötən həftə göndərdiyim məktubu qısaca xatırlatmaq istədim. Faydalı olarsa, sizin üçün şərti rəqəmlərlə bir səhifəlik nümunə hazırlaya bilərəm. Bu, pulsuzdur və sizdən heç bir məlumat tələb etmir.

Bu nümunəni sizə göndərməyimi istərdinizmi?
```

```
Geçen hafta gönderdiğim e-postayı kısaca hatırlatmak istedim. Faydalı olursa, sizin için örnek rakamlarla tek sayfalık bir örnek hazırlayabilirim. Ücretsizdir ve sizden herhangi bir veri gerektirmez.

Bu örneği size göndermemi ister misiniz?
```

```
A short follow-up to my email last week. If it would help, I can prepare the one-page example for your case, built on illustrative numbers. It's free and needs no data from your side.

Would that be useful for your team?
```

Partner version: "Faydalı olarsa, üzvləriniz üçün şərti nümunə üzərində 30 dəqiqəlik pulsuz onlayn seminarı məmnuniyyətlə keçirərəm; iştirakçılar heç bir məlumat paylaşmır. / Bu, üzvləriniz üçün maraqlı ola bilərmi?" and "If it would help, I'd be glad to run the free 30-minute online session I mentioned, built on a made-up example, where nobody shares any data. / Would this be of interest?". Each reminder ends with the usual opt-out line, thanks and signature, without the website line.

Azerbaijani ending:

```
Bu mövzu sizin üçün aktual deyilsə, sadəcə bildirin, bir daha narahat etmərəm. Vaxt ayırdığınız üçün təşəkkür edirəm.

Hörmətlə,
Tural Bayramlı
Təsisçi, Meridel Advisory
merideladvisory.com
```

Turkish ending:

```
Bu konu sizin için güncel değilse lütfen bildirin, bir daha rahatsız etmem. Zaman ayırdığınız için teşekkür ederim.

Saygılarımla,
Tural Bayramlı
Kurucu, Meridel Advisory
merideladvisory.com/tr/
```

English ending:

```
If this isn't relevant for you, just let me know and I won't write again. Thank you for your time.

Kind regards,
Tural Bayramli
Founder, Meridel Advisory
merideladvisory.com
```

**The website line and the Gmail connector.** The Gmail connector that makes the drafts turns every web address in a draft, even in plain text, into a long `https://www.google.com/url?q=…` redirect. Clicking it opens Google's "Redirect Notice" page instead of the site, and it reads like a phishing link to people and spam filters. It went out in 66 emails between 3 and 8 December 2026, and a test on 9 December showed the same. So:

- Drafts made through the connector leave out the last line of the ending (the website). The website link lives in the Gmail signature instead: since 11 December 2026 the signature is a linked "merideladvisory.com" line with the logo under it, and a test that day showed the connector keeps that link clean when it adds the signature (includeSignature true). Always send with the signature.
- When a draft needs the link (press, partners, a reply that asks for it), fix it in Gmail's own editor before Tural sends it: click the link, Change, set `https://merideladvisory.com` (or `https://merideladvisory.com/tr/`), Apply. Then check the saved draft: the link must read `https://merideladvisory.com`, with no `google.com/url` anywhere.

## Articles to link

| Topic | URL path (prefix `/az` for Azerbaijani) |
|---|---|
| ABC-XYZ analysis | `/insights/abc-xyz-analysis/` |
| Automated reporting | `/insights/automated-reporting/` |
| Cost to serve | `/insights/cost-to-serve/` |
| Forecast accuracy | `/insights/forecast-accuracy/` |
| Freight audit | `/insights/freight-audit/` |
| Logistics dashboards | `/insights/logistics-dashboards/` |
| Logistics emissions (GLEC, ISO 14083) | `/insights/logistics-emissions/` |
| Logistics KPIs (OTIF, fill rate, cost per order) | `/insights/logistics-kpis/` |
| Safety stock | `/insights/safety-stock/` |
| Warehouse location | `/insights/warehouse-location/` |
| Supply chain terms A–Z | `/insights/terms/` |
| Calculators (safety stock, EOQ) | `/insights/tools/` |
