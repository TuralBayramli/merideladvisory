export const languages = { en: 'English', az: 'Azərbaycanca', tr: 'Türkçe' } as const;
export type Lang = keyof typeof languages;
export const defaultLang: Lang = 'en';
export const langList = Object.keys(languages) as Lang[];

/** Turkish has the main pages only; articles, terms and calculators stay in English for it. */
const TR_PAGES = ['/', '/services', '/about', '/contact'];
export function pageExists(lang: Lang, path: string): boolean {
  const clean = path.replace(/\/$/, '') || '/';
  return lang !== 'tr' || TR_PAGES.includes(clean);
}
/** The language whose articles, terms and calculators a page should link to. */
export const contentLang = (lang: Lang): Lang => (lang === 'tr' ? 'en' : lang);

export const EMAIL = 'hello@merideladvisory.com';
export const FOUNDER = 'Tural Bayramli';
/** Tural Bayramli's own LinkedIn profile (founder block, contact page). */
export const LINKEDIN = 'https://www.linkedin.com/in/turalbayramli/';
/** Meridel Advisory's company pages. */
export const COMPANY_LINKEDIN = 'https://www.linkedin.com/company/145515249/';
/** Two Instagram accounts: Azerbaijani posts, and English posts. */
export const INSTAGRAM = 'https://www.instagram.com/merideladvisory/';
export const INSTAGRAM_EN = 'https://www.instagram.com/merideladvisory.en/';
/** The links to show on a page: Azerbaijani pages get the Azerbaijani Instagram, the others the English one. */
export const social = (lang: Lang) => [
  { name: 'LinkedIn', href: COMPANY_LINKEDIN },
  { name: 'Instagram', href: lang === 'az' ? INSTAGRAM : INSTAGRAM_EN },
];
/** Every company account, for search engines. */
export const ACCOUNTS = [COMPANY_LINKEDIN, INSTAGRAM, INSTAGRAM_EN];

/** Build a URL for a language-neutral path such as "/services". */
export function localePath(lang: Lang, path = '/'): string {
  const clean = path === '/' ? '' : path.replace(/\/$/, '');
  if (lang === defaultLang) return clean || '/';
  return `/${lang}${clean}`;
}

export type ServiceId = 'transport' | 'network' | 'inventory' | 'cost-to-serve' | 'carbon' | 'data' | 'websites' | 'content';
export type Service = {
  id: ServiceId;
  /** Short name for tabs and menus. */
  tab: string;
  title: string;
  text: string;
  questions: string[];
  deliverables: string[];
};
type Mode = { key: 'sea-river' | 'rail' | 'road' | 'warehouse'; title: string; text: string };
type Step = { title: string; text: string };
type Engagement = { title: string; length: string; text: string };
type Market = { name: string; text: string };
type Starter = { title: string; tag: string; text: string };

export interface Dict {
  htmlLang: string;
  locale: string;
  skip: string;
  nav: {
    services: string;
    insights: string;
    about: string;
    contact: string;
    menu: string;
    main: string;
    close: string;
    bookCall: string;
    allServices: string;
    company: string;
  };
  switchLabel: string;
  switchShort: string;
  home: {
    title: string;
    description: string;
    h1: string;
    lead: string;
    ctaPrimary: string;
    ctaSecondary: string;
    adviseTitle: string;
    adviseText: string;
    servicesTitle: string;
    servicesLead: string;
    servicesMore: string;
    marketsTitle: string;
    marketsLead: string;
    marketsNote: string;
    markets: Market[];
    mapTitle: string;
    mapLead: string;
    lanes: { middle: string; south: string; europe: string };
    cities: Record<string, string>;
    regions: Record<string, string>;
    dataTitle: string;
    dataText: string;
    dataPoints: string[];
    toolsLabel: string;
    workshopTitle: string;
    workshopText: string;
    approachTitle: string;
    approachLead: string;
    engagementsTitle: string;
    engagementsLead: string;
    insightsTitle: string;
    insightsAll: string;
    founderTitle: string;
    founderText: string;
    founderMore: string;
    videoPause: string;
    videoPlay: string;
    bandText: string;
    bandCta: string;
  };
  modes: Mode[];
  services: Service[];
  questionsLabel: string;
  deliverablesLabel: string;
  steps: Step[];
  engagements: Engagement[];
  start: { title: string; lead: string; items: Starter[] };
  servicesPage: {
    title: string;
    description: string;
    h1: string;
    lead: string;
    independentTitle: string;
    independentText: string;
    workshopsTitle: string;
    workshopsText: string;
    workshopTopics: string[];
    pricingTitle: string;
    pricingText: string;
  };
  diagrams: {
    example: string;
    modes: { title: string; x: string; y: string; sea: string; river: string; rail: string; multimodal: string; road: string };
    network: { title: string; customers: string; sites: string; best: string };
    abc: { title: string; value: string; demand: string; rows: string[]; cols: string[]; cells: string[][] };
    cts: { title: string; a: string; b: string; margin: string; costs: string; net: string; currency: string };
    carbon: { title: string; note: string; rows: { label: string; value: number }[] };
    dash: {
      title: string;
      kpis: { label: string; value: string }[];
      funnelTitle: string;
      stages: string[];
      failTitle: string;
      fails: string[];
    };
    web: { title: string; address: string; menu: string[]; headline: string; button: string; cards: string[]; langs: string[] };
    content: { title: string; steps: { label: string; text: string; who: string }[]; note: string };
  };
  insights: {
    title: string;
    description: string;
    h1: string;
    lead: string;
    readMore: string;
    by: string;
    back: string;
    otherLang: string;
    keyTakeaways: string;
    contents: string;
    related: string;
    watch: string;
    watchText: string;
    minRead: string;
  };
  anim: {
    replay: string;
    cts: { title: string; a: string; b: string; margin: string; costs: string[]; net: string; note: string };
    safety: {
      title: string;
      stock: string;
      rop: string;
      ss: string;
      order: string;
      arrive: string;
      lead: string;
      time: string;
      note: string;
    };
    audit: {
      title: string;
      shipment: string;
      invoiced: string;
      contract: string;
      check: string;
      ok: string;
      found: string;
      rows: { lane: string; invoiced: number; contract: number; note: string }[];
    };
  };
  about: {
    title: string;
    description: string;
    h1: string;
    lead: string;
    bio: string[];
    industriesTitle: string;
    industries: string[];
    founderTitle: string;
    founderRole: string;
    credentialsTitle: string;
    credentials: string[];
    toolsTitle: string;
    languagesTitle: string;
    languages: string;
    principlesTitle: string;
    principles: Step[];
  };
  contact: {
    title: string;
    description: string;
    h1: string;
    lead: string;
    emailLabel: string;
    whatTitle: string;
    what: string[];
    locationTitle: string;
    location: string;
    linkedinLabel: string;
  };
  cta: { title: string; text: string; button: string };
  footer: { rights: string; tagline: string };
  notFound: { title: string; text: string; home: string };
}

const en: Dict = {
  htmlLang: 'en',
  locale: 'en-GB',
  skip: 'Skip to content',
  nav: {
    services: 'Services',
    insights: 'Insights',
    about: 'About',
    contact: 'Contact',
    menu: 'Menu',
    main: 'Main',
    close: 'Close menu',
    bookCall: 'Book a call',
    allServices: 'All services',
    company: 'Company',
  },
  switchLabel: 'Azərbaycanca',
  switchShort: 'AZ',
  home: {
    title: 'Meridel Advisory | Supply chain and logistics consulting',
    description:
      'Supply chain consulting from Warsaw and Baku for companies in Azerbaijan, the UAE, Poland and Türkiye. We find where logistics eats your margin, starting with cost to serve, and build the models behind stock, warehouse location, transport and emissions decisions.',
    h1: 'We find your position. Together, we chart the course.',
    lead:
      'Meridel Advisory is a supply chain consultancy. We find where logistics eats your margin and fix it, starting with cost to serve, then build the models behind your next decisions: stock, warehouse location, routes and freight emissions.',
    ctaPrimary: 'Book a free call',
    ctaSecondary: 'See our services',
    adviseTitle: 'We design how your goods move. We do not move them.',
    adviseText:
      'We are not a forwarder or a carrier, so we have nothing to sell you but the answer. We compare every way to move and store your goods on cost, time, risk and carbon, and recommend the one that fits.',
    servicesTitle: 'What we work on',
    servicesLead: 'Six supply chain and data areas come first, with one method: get the facts straight, model the options, recommend one direction. We also build websites and make content with AI.',
    servicesMore: 'All services in detail',
    marketsTitle: 'Who we work with',
    marketsLead:
      'Distributors, wholesalers, retail chains, e-commerce sellers, food producers and manufacturers: any company where logistics is a big cost or a daily headache.',
    marketsNote: 'Trading across borders is a plus, never a requirement.',
    markets: [
      { name: 'Azerbaijan', text: 'From Baku, in person or online, in Azerbaijani or English.' },
      { name: 'United Arab Emirates', text: 'Online, in English.' },
      { name: 'Poland', text: 'From Warsaw, in person or online, in English.' },
      { name: 'Türkiye', text: 'Online, in Turkish or English.' },
    ],
    mapTitle: 'From Europe to China and the Gulf, through the Caucasus and Central Asia',
    mapLead:
      'We work along the trade routes that connect Europe with Türkiye, the Caucasus, the Caspian, Central Asia, China and the Gulf. We know the operators and carriers on them, so every option we model is one you can actually book.',
    lanes: {
      middle: 'Middle Corridor: China, Kazakhstan, the Caspian, the Caucasus, Türkiye and Europe',
      south: 'North–South: from the Caspian to the Gulf',
      europe: 'Within Europe: road, rail and river',
    },
    cities: {
      rotterdam: 'Rotterdam',
      warsaw: 'Warsaw',
      istanbul: 'Istanbul',
      tbilisi: 'Tbilisi',
      baku: 'Baku',
      aktau: 'Aktau',
      almaty: 'Almaty',
      xian: 'Xi’an',
      dubai: 'Dubai',
    },
    regions: {
      europe: 'Europe',
      turkiye: 'Türkiye',
      caucasus: 'Caucasus',
      centralAsia: 'Central Asia',
      china: 'China',
      gulf: 'Gulf',
    },
    dataTitle: 'Data your team can act on',
    dataText:
      'We turn raw operational data into models and live dashboards that people keep using: clean, documented and easy to change, not a one-off spreadsheet.',
    dataPoints: [
      'Delivery and last-mile performance: where orders slow down, fail or get cancelled, from order to doorstep',
      'Logistics KPI frameworks and control-tower dashboards, with one view for management and one for daily operations',
      'Automated data preparation from ERP, TMS and spreadsheets, so the monthly report builds itself',
    ],
    toolsLabel: 'Tools we build in',
    workshopTitle: 'Workshops and training',
    workshopText:
      'Hands-on sessions for analysts and managers, built on your own data: dashboard design, data preparation and modelling, and how AI and automation are changing supply chain analytics.',
    approachTitle: 'How an engagement runs',
    approachLead: 'Every project follows the same three stages, so you always know where we are and what comes next.',
    engagementsTitle: 'Typical engagements',
    engagementsLead: 'Examples of the work we take on. Each is scoped to a clear question, timeline and fixed fee.',
    insightsTitle: 'Latest insights',
    insightsAll: 'All insights',
    founderTitle: 'Who we are',
    founderText:
      'We are a small team of supply chain, finance and data specialists, founded by Tural Bayramli. We have worked inside international companies in Poland and Azerbaijan, in banking, healthcare, retail, building materials manufacturing and on-demand delivery, so we know how these decisions look from the inside. Our network, cost-to-serve and inventory models have delivered over €700,000 in annual savings.',
    founderMore: 'More about us',
    videoPause: 'Pause background video',
    videoPlay: 'Play background video',
    bandText: 'Every container, ship and truck is a line in your data. We turn those lines into decisions.',
    bandCta: 'Start with a free 20-minute call.',
  },
  modes: [
    {
      key: 'sea-river',
      title: 'Sea and river',
      text: 'Container lines, Caspian ferries and river barges: the lowest cost per tonne when time allows.',
    },
    {
      key: 'rail',
      title: 'Rail',
      text: 'Block trains and wagons across Central Asia and the Caucasus, between China and Europe.',
    },
    {
      key: 'road',
      title: 'Road',
      text: 'Full truckloads and groupage for speed, flexibility and the last mile to the customer.',
    },
    {
      key: 'warehouse',
      title: 'Warehousing',
      text: 'Where your stock sits decides how fast, and how cheaply, you can serve each market.',
    },
  ],
  services: [
    {
      id: 'cost-to-serve',
      tab: 'Cost to serve',
      title: 'Cost to serve',
      text: 'The real profit of each customer, product and channel after order handling, warehousing, transport, returns and payment terms.',
      questions: [
        'Which customers cost more than they earn?',
        'What minimum order or delivery terms would fix it?',
        'Where should we price by service level?',
      ],
      deliverables: [
        'Cost-to-serve model by customer, product and route',
        'Profitability map with ranked actions',
        'Pricing and service-policy options',
      ],
    },
    {
      id: 'network',
      tab: 'Warehouses',
      title: 'Networks and warehouses',
      text: 'Where your warehouses, hubs and depots should be, how many you need and which flows go through them. We start from the centre of gravity, where demand really sits once each customer is weighted by volume, then test your real candidate sites on transport cost and delivery time.',
      questions: [
        'Is our warehouse in the right place for where our customers really are?',
        'Where should our next warehouse be?',
        'Should we serve this region ourselves or through a 3PL?',
        'Is our space in the right place for where demand is going?',
      ],
      deliverables: [
        'Network model with centre-of-gravity and site scenarios',
        'Warehouse capacity and flow review',
        '3PL options compared on total cost',
      ],
    },
    {
      id: 'inventory',
      tab: 'Inventory',
      title: 'Inventory',
      text: 'How much stock you need, where, and of which items. ABC-XYZ analysis sorts your range by value and by how steady demand is, so each group gets the right policy.',
      questions: [
        'Which items tie up cash without protecting service?',
        'How much safety stock do we really need?',
        'Which products should we stock, and which should we buy to order?',
      ],
      deliverables: [
        'ABC-XYZ segmentation of your range',
        'Safety stock and reorder points by item',
        'Stock and service-level dashboard',
      ],
    },
    {
      id: 'transport',
      tab: 'Transport',
      title: 'Transport and corridors',
      text: 'Which route and which mode: sea, river, rail, road or a combination. We compare corridors and carriers on landed cost, transit time, reliability and risk, then help you tender.',
      questions: [
        'Is the Middle Corridor faster and cheaper than sea for our flows?',
        'Full truckload, groupage, rail or river: which fits each lane?',
        'Are we paying the right freight rates, and which lanes should we re-tender?',
      ],
      deliverables: [
        'Corridor and mode comparison on cost, time and risk',
        'Carrier shortlist, tender pack and scorecards',
        'Freight invoice audit against contracted rates',
      ],
    },
    {
      id: 'carbon',
      tab: 'Carbon',
      title: 'Logistics emissions',
      text: 'How much CO₂e your freight emits by lane, mode, shipment and customer, calculated with the GLEC Framework and ISO 14083, and which changes cut it without raising cost.',
      questions: [
        'What is the carbon footprint of our transport?',
        'How much would moving from road to rail or river save?',
        'What do we tell customers who ask for shipment emissions?',
      ],
      deliverables: [
        'Transport emissions baseline by lane and mode',
        'Reduction scenarios with their cost impact',
        'Emission figures for customer and sustainability reporting',
      ],
    },
    {
      id: 'data',
      tab: 'Data and dashboards',
      title: 'Refreshable models and dashboards',
      text: 'Not a one-off report: we build data flows and models in Power Query, Excel, Alteryx, Tableau Prep and Python that refresh with each new data drop, and interactive dashboards in Power BI, Tableau and Looker, so your team always sees the latest results. Any analysis we do for you can be handed over this way, with workshops to train your people.',
      questions: [
        'Can we trust the numbers in our logistics reports?',
        'Where do deliveries slow down or fail, and why?',
        'How do we stop rebuilding the same report every month?',
      ],
      deliverables: [
        'Interactive dashboard in Power BI, Tableau or Looker, refreshed automatically',
        'Documented, refreshable flows and models (Power Query, Excel, Alteryx, Tableau Prep, Python)',
        'Workshops and training on your own data',
      ],
    },
    {
      id: 'websites',
      tab: 'Websites',
      title: 'Websites',
      text: 'A clear company website that explains what you do and makes it easy to contact you. We plan the pages, write the texts, design and build the site, and put it online. It works well on a phone and can be in more than one language.',
      questions: [
        'Does our website explain what we do in a few seconds?',
        'Can customers find us, read the site on a phone and contact us easily?',
        'How do we add another language or a new page without starting again?',
      ],
      deliverables: [
        'Website designed and built for phone and computer',
        'Page texts in English, Azerbaijani or Turkish',
        'Contact form or WhatsApp link, and basic search engine setup',
      ],
    },
    {
      id: 'content',
      tab: 'AI content',
      title: 'Content made with AI',
      text: 'Short videos, posts and articles about your company, made faster with AI tools. We agree the topics and the style with you, AI helps with drafts, pictures and voice, and a person checks every fact and every line before you publish.',
      questions: [
        'How do we post regularly without a full marketing team?',
        'How do we explain a technical product in simple words?',
        'How do we use AI and still sound like ourselves?',
      ],
      deliverables: [
        'Monthly content plan with topics and dates',
        'Short videos with voice-over, posts and articles, ready to publish',
        'A short style guide, so everything sounds like your company',
      ],
    },
  ],
  questionsLabel: 'Questions we answer',
  deliverablesLabel: 'What you receive',
  steps: [
    {
      title: 'Fix the position',
      text: 'We collect your data, map how goods, cost and service really move today, and agree on the facts.',
    },
    {
      title: 'Model the options',
      text: 'We build scenarios for the choices in front of you, with cost, service, time and carbon side by side.',
    },
    {
      title: 'Set the course',
      text: 'We recommend one direction, a plan to deliver it, and the tools your team needs to keep track.',
    },
  ],
  engagements: [
    {
      title: 'Cost-to-serve review',
      length: '4–6 weeks',
      text: 'Profit by customer, product and channel after logistics cost, with a ranked list of actions.',
    },
    {
      title: 'Warehouse location study',
      length: '6–10 weeks',
      text: 'Where to hold stock, how many sites and which flows, tested on total cost and service, ready for an investment decision.',
    },
    {
      title: 'Inventory segmentation',
      length: '4–8 weeks',
      text: 'ABC-XYZ analysis of your range, with safety stock and reorder rules for every segment.',
    },
    {
      title: 'Corridor and mode study',
      length: '4–6 weeks',
      text: 'Routes and modes for a flow compared on landed cost, transit time, reliability and CO₂e, with operators who can run them.',
    },
    {
      title: 'Logistics carbon footprint',
      length: '3–6 weeks',
      text: 'Transport emissions by lane, mode and customer under the GLEC Framework, with reduction scenarios.',
    },
    {
      title: 'Refreshable reporting build',
      length: '2–6 weeks',
      text: 'A refreshable data flow and an interactive dashboard in your tool of choice, so results update without rebuilding anything, handed over with a workshop for your team.',
    },
  ],
  start: {
    title: 'Ways to start',
    lead: 'Small, fixed pieces of work that each answer one question quickly. A good first step before a larger project.',
    items: [
      {
        title: 'Cost-to-serve snapshot',
        tag: 'Our core offer',
        text: 'Which customers, products and channels lose money once delivery, warehousing and service costs are counted.',
      },
      {
        title: 'Warehouse location check',
        tag: 'Fixed fee',
        text: 'Where a warehouse, hub or depot should sit, found from your customers weighted by volume, with your real candidate sites compared on transport cost and delivery time. It needs only delivery addresses, or just towns, and volumes.',
      },
      {
        title: 'Stock health check',
        tag: 'Fixed fee',
        text: 'An ABC-XYZ and safety stock review that shows where cash is stuck in stock and where you risk running out.',
      },
      {
        title: 'Logistics cost check',
        tag: 'Fixed fee',
        text: 'Cost per order, per drop and per delivery route, and where each of them can come down.',
      },
      {
        title: 'Mini-analysis of your range',
        tag: 'Free',
        text: 'After a first conversation, and under an NDA, send 12 months of sales by item: item codes and monthly quantities only, no customer names or prices. Within 5 days we send back an ABC-XYZ chart and three findings.',
      },
      {
        title: 'Seminar for associations',
        tag: 'Free, for groups',
        text: 'For associations, chambers and trade houses: 30 minutes online, built on a made-up example. Attendees work with their own numbers privately and share nothing.',
      },
    ],
  },
  servicesPage: {
    title: 'Services | Meridel Advisory',
    description:
      'Supply chain and logistics consulting: cost to serve, warehouse location and networks, inventory and ABC-XYZ analysis, transport and corridors, logistics emissions, data analysis and dashboards. Also websites and content made with AI.',
    h1: 'Services',
    lead: 'We find where logistics eats your margin and fix it, starting with cost to serve. Each engagement ends with one clear recommendation and tools your team keeps using. We also build company websites and make content with AI.',
    independentTitle: 'Independent by design',
    independentText:
      'We do not sell freight, storage or software. That is what lets us compare every option honestly, and it is why our recommendations hold up when finance and operations look at them together.',
    workshopsTitle: 'Workshops and training',
    workshopsText:
      'Half-day to two-day sessions for analysts, planners and managers, run in person or online, in English, Azerbaijani or Turkish. We use your own data, so the dashboards and models built in the room are ones you keep.',
    workshopTopics: [
      'Dashboard design that people actually read',
      'Data preparation with Power Query, Alteryx and Tableau Prep',
      'Logistics KPIs: what to measure and how',
      'AI and automation in supply chain analytics',
    ],
    pricingTitle: 'How we price',
    pricingText:
      'After a free first call, we send a short proposal with the question, scope, timeline and a fixed fee. No open-ended hourly billing.',
  },
  diagrams: {
    example: 'Illustrative example',
    modes: {
      title: 'Choosing a mode: cost against time',
      x: 'Faster',
      y: 'Cheaper per tonne',
      sea: 'Sea',
      river: 'River',
      rail: 'Rail',
      multimodal: 'Rail + road',
      road: 'Road',
    },
    network: {
      title: 'Finding the best warehouse location',
      customers: 'Customers, by volume',
      sites: 'Candidate sites',
      best: 'Best location',
    },
    abc: {
      title: 'ABC-XYZ: a policy for every group',
      value: 'Value',
      demand: 'Demand',
      rows: ['A', 'B', 'C'],
      cols: ['X steady', 'Y variable', 'Z irregular'],
      cells: [
        ['Lean stock, automatic reorder', 'Safety stock, close review', 'Buy or make to order'],
        ['Automatic reorder', 'Standard safety stock', 'Small buffer or to order'],
        ['Simple min–max', 'Periodic review', 'Review or delist'],
      ],
    },
    cts: {
      title: 'Same sales, different profit',
      a: 'Customer A',
      b: 'Customer B',
      margin: 'Gross margin',
      costs: 'Cost to serve',
      net: 'Net profit',
      currency: 'AZN',
    },
    carbon: {
      title: 'CO₂e per tonne shipped',
      note: 'Index, road all the way = 100',
      rows: [
        { label: 'Road all the way', value: 100 },
        { label: 'Rail with road at each end', value: 42 },
        { label: 'Sea, then rail', value: 26 },
      ],
    },
    dash: {
      title: 'Delivery performance',
      kpis: [
        { label: 'Completed', value: '94.2%' },
        { label: 'On time', value: '88.6%' },
        { label: 'Avg. delivery', value: '41 min' },
      ],
      funnelTitle: 'Order funnel',
      stages: ['Created', 'Accepted', 'Picked up', 'Delivered'],
      failTitle: 'Where orders fail',
      fails: ['No courier', 'Store delay', 'Customer'],
    },
    web: {
      title: 'A simple company website',
      address: 'yourcompany.com',
      menu: ['Products', 'About', 'Contact'],
      headline: 'What you do, in one clear line',
      button: 'Contact us',
      cards: ['Products', 'Delivery', 'Prices'],
      langs: ['EN', 'AZ', 'TR'],
    },
    content: {
      title: 'From topic to finished post',
      steps: [
        { label: 'Topic and style', text: 'We agree them with you', who: 'Together' },
        { label: 'Draft', text: 'Text, pictures and voice', who: 'With AI' },
        { label: 'Check', text: 'Every fact and every line', who: 'A person' },
        { label: 'Publish', text: 'After your approval', who: 'You' },
      ],
      note: 'Nothing is published without your approval.',
    },
  },
  insights: {
    title: 'Insights | Meridel Advisory',
    description: 'Practical articles on supply chain cost, inventory and logistics data, written for the people who run the numbers.',
    h1: 'Insights',
    lead: 'Practical articles on supply chain cost, inventory and logistics data, written for the people who run the numbers.',
    readMore: 'Read the article',
    by: 'By',
    back: 'All insights',
    otherLang: 'Bu məqaləni azərbaycanca oxuyun',
    keyTakeaways: 'Key takeaways',
    contents: 'In this article',
    related: 'More insights',
    watch: 'Watch the short video',
    watchText: 'A short animated explainer with the same example as this article.',
    minRead: 'min read',
  },
  anim: {
    replay: 'Play again',
    cts: {
      title: 'Same sales, different profit',
      a: 'Customer A',
      b: 'Customer B',
      margin: 'Gross margin',
      costs: ['Order handling', 'Warehousing', 'Transport', 'Returns', 'Payment terms'],
      net: 'Net profit',
      note: 'Example figures per customer per month, in AZN.',
    },
    safety: {
      title: 'How safety stock protects service',
      stock: 'Stock on hand',
      rop: 'Reorder point',
      ss: 'Safety stock',
      order: 'Order placed',
      arrive: 'Delivery arrives',
      lead: 'Lead time',
      time: 'Weeks',
      note: 'Demand of about 100 units a week, a four-week lead time and a 95% service level.',
    },
    audit: {
      title: 'Checking invoices against the contract',
      shipment: 'Shipment',
      invoiced: 'Invoiced',
      contract: 'Contract',
      check: 'Check',
      ok: 'OK',
      found: 'Overcharges found',
      rows: [
        { lane: 'Warsaw → Berlin', invoiced: 1150, contract: 1150, note: '' },
        { lane: 'Warsaw → Prague', invoiced: 1386, contract: 1300, note: 'Fuel surcharge' },
        { lane: 'Łódź → Vilnius', invoiced: 1050, contract: 1050, note: '' },
        { lane: 'Poznań → Riga', invoiced: 1542, contract: 1450, note: 'Wrong weight band' },
        { lane: 'Warsaw → Kyiv', invoiced: 1636, contract: 1600, note: 'Waiting time not ordered' },
      ],
    },
  },
  about: {
    title: 'About | Meridel Advisory',
    description: 'Meridel Advisory is a small, independent team of supply chain, finance and data specialists working from Warsaw and Baku.',
    h1: 'About us',
    lead: 'A meridian is the line navigators use to fix their position. We do the same for your supply chain: establish where you stand, then set a clear direction.',
    bio: [
      'Meridel Advisory is a small, independent team of supply chain, finance and data specialists. We work from Warsaw and Baku with companies in Azerbaijan, the UAE, Poland and Türkiye, wherever logistics is a big cost, and with those that trade across Europe, the Caucasus, Central Asia, China and the Gulf.',
      'We built our experience inside international companies in Poland and Azerbaijan: in banking, healthcare and medical products, retail, building materials manufacturing, and on-demand delivery and ride-hailing. That is where we learned how logistics, cost and service decisions are really made, and what it takes for a model to be used after the consultants leave.',
      'Our work covers logistics network and cost-to-serve models, inventory risk simulations, warehouse location studies, logistics carbon emission calculations, delivery performance analytics and the dashboards that track them. Together these models have delivered over €700,000 in annual savings across Benelux, DACH, Iberia, Italy and the wider EMEA region.',
      'Because our background is in finance as well as operations, every recommendation we make is tied to the profit and loss statement, not only to operational metrics.',
    ],
    industriesTitle: 'Industries we have worked in',
    industries: [
      'Banking and financial services',
      'Healthcare and medical products',
      'Retail',
      'Building materials manufacturing',
      'On-demand delivery and ride-hailing',
      'Logistics and transport',
    ],
    founderTitle: 'Founder',
    founderRole: 'Founder, supply chain finance and network optimisation',
    credentialsTitle: 'Education and certifications',
    credentials: [
      'Master’s degree in Data Science (WSB University, Poland), with distinction',
      'Master’s degree in Accounting and Audit (UNEC, Azerbaijan)',
      'Bachelor’s degree in Finance (UNEC, Azerbaijan)',
      'Alteryx Designer Core certification',
      'J.P. Morgan Greenbelt certificate in Alteryx, Tableau and Python',
      'CFA Institute Investment Foundations',
    ],
    toolsTitle: 'Tools we work with',
    languagesTitle: 'Languages',
    languages: 'English, Azerbaijani and Turkish',
    principlesTitle: 'How we work',
    principles: [
      { title: 'Facts before opinions', text: 'Every recommendation traces back to your own data, and we show the working.' },
      { title: 'One clear direction', text: 'We compare the options, then recommend one. You should never leave with only a list of possibilities.' },
      { title: 'Tools that stay', text: 'Models and dashboards are handed over, documented, so your team can run them without us.' },
    ],
  },
  contact: {
    title: 'Contact | Meridel Advisory',
    description: 'Book a free 20-minute call with Meridel Advisory.',
    h1: 'Start with a 20-minute call',
    lead: 'Tell us what you are trying to decide. The first call is free, and if we are not the right fit, we will say so.',
    emailLabel: 'Email us',
    whatTitle: 'Useful to include',
    what: [
      'The decision or problem in one or two sentences',
      'Which systems your data lives in (ERP, TMS, planning tools, spreadsheets)',
      'Any deadline you are working to',
    ],
    locationTitle: 'Where we are',
    location:
      'Warsaw, Poland and Baku, Azerbaijan. We work with companies in Azerbaijan, the UAE, Poland and Türkiye. Meetings in person or online.',
    linkedinLabel: 'Tural Bayramli on LinkedIn',
  },
  cta: {
    title: 'Have a supply chain decision to make?',
    text: 'Tell us about it. The first call is free.',
    button: 'Book a free call',
  },
  footer: {
    rights: 'All rights reserved.',
    tagline: 'Supply chain and logistics consulting, from Europe to Asia and the Gulf.',
  },
  notFound: {
    title: 'Page not found',
    text: 'This page does not exist or has moved.',
    home: 'Go to the home page',
  },
};

const az: Dict = {
  htmlLang: 'az',
  locale: 'az-AZ',
  skip: 'Məzmuna keçin',
  nav: {
    services: 'Xidmətlər',
    insights: 'Məqalələr',
    about: 'Haqqımızda',
    contact: 'Əlaqə',
    menu: 'Menyu',
    main: 'Əsas bölmələr',
    close: 'Menyunu bağlayın',
    bookCall: 'Görüş təyin edin',
    allServices: 'Bütün xidmətlər',
    company: 'Şirkət',
  },
  switchLabel: 'English',
  switchShort: 'EN',
  home: {
    title: 'Meridel Advisory | Təchizat zənciri və logistika üzrə konsaltinq',
    description:
      'Varşava və Bakıdan Azərbaycan, BƏƏ, Polşa və Türkiyədəki şirkətlər üçün təchizat zənciri üzrə konsaltinq. Logistikanın mənfəətinizi harada azaltdığını xidmət xərcindən başlayaraq tapır, ehtiyat, anbar yeri, daşıma və emissiya qərarlarının arxasındakı modelləri qururuq.',
    h1: 'Mövqeyinizi müəyyən edirik. İstiqaməti birlikdə qururuq.',
    lead:
      'Meridel Advisory təchizat zənciri üzrə konsaltinq şirkətidir. Logistikanın mənfəətinizi harada azaltdığını xidmət xərcindən başlayaraq tapıb düzəldirik, sonra növbəti qərarlarınız üçün modellər qururuq: ehtiyat, anbar yeri, marşrutlar və yük emissiyaları.',
    ctaPrimary: 'Ödənişsiz görüş təyin edin',
    ctaSecondary: 'Xidmətlərimizə baxın',
    adviseTitle: 'Yüklərinizin necə hərəkət edəcəyini biz qururuq. Daşımanı isə biz etmirik.',
    adviseText:
      'Ekspeditor və ya daşıyıcı deyilik, ona görə sizə satacağımız yeganə şey düzgün cavabdır. Mallarınızı daşımağın və saxlamağın hər yolunu xərc, vaxt, risk və karbon baxımından müqayisə edir, sizə uyğun olanı tövsiyə edirik.',
    servicesTitle: 'Nə üzərində işləyirik',
    servicesLead: 'Əsas işimiz təchizat zənciri və məlumat üzrə altı sahədir, metod isə birdir: faktları dəqiqləşdiririk, variantları modelləşdiririk, bir istiqamət tövsiyə edirik. Bundan əlavə, veb-saytlar qurur və süni intellektlə kontent hazırlayırıq.',
    servicesMore: 'Bütün xidmətlər ətraflı',
    marketsTitle: 'Kimlərlə işləyirik',
    marketsLead:
      'Distribyutorlar, topdan satış şirkətləri, pərakəndə şəbəkələr, onlayn satıcılar, qida istehsalçıları və istehsal müəssisələri: logistikanın böyük xərc və ya gündəlik baş ağrısı olduğu istənilən şirkət.',
    marketsNote: 'Ölkələr arası ticarət üstünlükdür, amma şərt deyil.',
    markets: [
      { name: 'Azərbaycan', text: 'Bakıdan, əyani və ya onlayn, Azərbaycan və ya ingilis dilində.' },
      { name: 'Birləşmiş Ərəb Əmirlikləri', text: 'Onlayn, ingilis dilində.' },
      { name: 'Polşa', text: 'Varşavadan, əyani və ya onlayn, ingilis dilində.' },
      { name: 'Türkiyə', text: 'Onlayn, türk və ya ingilis dilində.' },
    ],
    mapTitle: 'Avropadan Çinə və Körfəzə, Qafqaz və Mərkəzi Asiya üzərindən',
    mapLead:
      'Avropanı Türkiyə, Qafqaz, Xəzər, Mərkəzi Asiya, Çin və Körfəzlə birləşdirən ticarət yolları üzərində işləyirik. Bu yollardakı operatorları və daşıyıcıları tanıyırıq, ona görə modelləşdirdiyimiz hər variant real olaraq sifariş verə biləcəyiniz variantdır.',
    lanes: {
      middle: 'Orta Dəhliz: Çin, Qazaxıstan, Xəzər, Qafqaz, Türkiyə və Avropa',
      south: 'Şimal–Cənub: Xəzərdən Körfəzə',
      europe: 'Avropa daxilində: avtomobil, dəmir yolu və çay',
    },
    cities: {
      rotterdam: 'Rotterdam',
      warsaw: 'Varşava',
      istanbul: 'İstanbul',
      tbilisi: 'Tbilisi',
      baku: 'Bakı',
      aktau: 'Aktau',
      almaty: 'Almatı',
      xian: 'Sian',
      dubai: 'Dubay',
    },
    regions: {
      europe: 'Avropa',
      turkiye: 'Türkiyə',
      caucasus: 'Qafqaz',
      centralAsia: 'Mərkəzi Asiya',
      china: 'Çin',
      gulf: 'Körfəz',
    },
    dataTitle: 'Komandanızın istifadə edə biləcəyi məlumatlar',
    dataText:
      'Xam əməliyyat məlumatlarını insanların davamlı istifadə etdiyi modellərə və canlı panellərə çeviririk: təmiz, sənədləşdirilmiş və asan dəyişdirilə bilən, birdəfəlik cədvəl deyil.',
    dataPoints: [
      'Çatdırılma və son mil performansı: sifarişdən qapıya qədər sifarişlər harada yavaşlayır, uğursuz olur və ya ləğv edilir',
      'Logistika KPI sistemləri və idarəetmə panelləri: rəhbərlik üçün bir görünüş, gündəlik əməliyyat üçün digəri',
      'ERP, TMS və cədvəllərdən avtomatlaşdırılmış məlumat hazırlığı ki, aylıq hesabat özü qurulsun',
    ],
    toolsLabel: 'İşlədiyimiz alətlər',
    workshopTitle: 'Seminarlar və təlimlər',
    workshopText:
      'Analitiklər və menecerlər üçün sizin öz məlumatlarınız üzərində praktik məşğələlər: panel dizaynı, məlumatların hazırlanması və modelləşdirmə, süni intellekt və avtomatlaşdırmanın təchizat zənciri analitikasını necə dəyişdirdiyi.',
    approachTitle: 'Layihə necə gedir',
    approachLead: 'Hər layihə eyni üç mərhələdən keçir, ona görə harada olduğumuzu və növbəti addımı həmişə bilirsiniz.',
    engagementsTitle: 'Tipik layihələr',
    engagementsLead: 'Gördüyümüz işlərdən nümunələr. Hər biri aydın sual, müddət və sabit ödəniş üzrə planlaşdırılır.',
    insightsTitle: 'Son məqalələr',
    insightsAll: 'Bütün məqalələr',
    founderTitle: 'Biz kimik',
    founderText:
      'Biz Tural Bayramli tərəfindən təsis edilmiş, təchizat zənciri, maliyyə və məlumat üzrə mütəxəssislərdən ibarət kiçik komandayıq. Polşa və Azərbaycanda beynəlxalq şirkətlərin daxilində bankçılıq, səhiyyə, pərakəndə satış, tikinti materialları istehsalı və çatdırılma sahələrində çalışmışıq, ona görə bu qərarların içəridən necə göründüyünü bilirik. Şəbəkə, xidmət xərci və ehtiyat modellərimiz illik 700 000 avrodan çox qənaət gətirib.',
    founderMore: 'Bizim haqqımızda ətraflı',
    videoPause: 'Fon videosunu dayandırın',
    videoPlay: 'Fon videosunu oynadın',
    bandText: 'Hər konteyner, gəmi və yük maşını məlumatlarınızda bir sətirdir. Biz bu sətirləri qərarlara çeviririk.',
    bandCta: 'Ödənişsiz 20 dəqiqəlik görüşlə başlayın.',
  },
  modes: [
    {
      key: 'sea-river',
      title: 'Dəniz və çay',
      text: 'Konteyner xətləri, Xəzər bərələri və çay barjaları: vaxt imkan verəndə tona düşən ən aşağı xərc.',
    },
    {
      key: 'rail',
      title: 'Dəmir yolu',
      text: 'Çin ilə Avropa arasında, Mərkəzi Asiya və Qafqaz üzərindən blok qatarlar və vaqonlar.',
    },
    {
      key: 'road',
      title: 'Avtomobil yolu',
      text: 'Sürət, çeviklik və müştəriyə qədər son mil üçün tam yük və yığma yük daşımaları.',
    },
    {
      key: 'warehouse',
      title: 'Anbar',
      text: 'Ehtiyatınızın harada saxlanması hər bazara nə qədər tez və ucuz xidmət göstərə biləcəyinizi müəyyən edir.',
    },
  ],
  services: [
    {
      id: 'cost-to-serve',
      tab: 'Xidmət xərci',
      title: 'Xidmət xərci',
      text: 'Sifarişlərin emalı, anbar, daşıma, qaytarmalar və ödəniş şərtlərindən sonra hər müştərinin, məhsulun və kanalın real mənfəəti.',
      questions: [
        'Hansı müştərilər gətirdiyindən çox xərc yaradır?',
        'Hansı minimum sifariş və ya çatdırılma şərtləri bunu düzəldər?',
        'Harada xidmət səviyyəsinə görə qiymət qoymalıyıq?',
      ],
      deliverables: [
        'Müştəri, məhsul və marşrut üzrə xidmət xərci modeli',
        'Prioritetə görə sıralanmış addımlarla gəlirlilik xəritəsi',
        'Qiymət və xidmət siyasəti variantları',
      ],
    },
    {
      id: 'network',
      tab: 'Anbarlar',
      title: 'Şəbəkələr və anbarlar',
      text: 'Anbarlarınız, hablarınız və depolarınız harada olmalıdır, neçəsi lazımdır və hansı axınlar onlardan keçməlidir. Ağırlıq mərkəzindən başlayırıq: hər müştəri həcminə görə nəzərə alınanda tələbin əslində harada cəmləşdiyi. Sonra real namizəd yerləri daşıma xərci və çatdırılma vaxtı üzrə yoxlayırıq.',
      questions: [
        'Anbarımız müştərilərimizin əslində olduğu yerə uyğun yerləşirmi?',
        'Növbəti anbarımız harada olmalıdır?',
        'Bu regiona özümüz, yoxsa 3PL vasitəsilə xidmət göstərməliyik?',
        'Anbar sahəmiz tələbin getdiyi istiqamətdə yerləşirmi?',
      ],
      deliverables: [
        'Ağırlıq mərkəzi və yer ssenariləri ilə şəbəkə modeli',
        'Anbar tutumu və axınlarının təhlili',
        '3PL variantlarının ümumi xərc üzrə müqayisəsi',
      ],
    },
    {
      id: 'inventory',
      tab: 'Ehtiyat',
      title: 'Ehtiyat',
      text: 'Nə qədər ehtiyat lazımdır, harada və hansı məhsullardan. ABC-XYZ təhlili çeşidinizi dəyərə və tələbin nə qədər sabit olduğuna görə qruplaşdırır ki, hər qrupa düzgün siyasət tətbiq edilsin.',
      questions: [
        'Hansı məhsullar xidməti qorumadan pulu dondurur?',
        'Əslində nə qədər sığorta ehtiyatı lazımdır?',
        'Hansı məhsulları anbarda saxlamalı, hansını sifarişlə almalıyıq?',
      ],
      deliverables: [
        'Çeşidinizin ABC-XYZ seqmentasiyası',
        'Hər məhsul üzrə sığorta ehtiyatı və sifariş nöqtələri',
        'Ehtiyat və xidmət səviyyəsi paneli',
      ],
    },
    {
      id: 'transport',
      tab: 'Daşıma',
      title: 'Daşıma və dəhlizlər',
      text: 'Hansı marşrut və hansı daşıma növü: dəniz, çay, dəmir yolu, avtomobil yolu və ya onların birləşməsi. Dəhlizləri və daşıyıcıları çatdırılmış xərc, yolda keçən vaxt, etibarlılıq və risk baxımından müqayisə edir, sonra tender keçirməyə kömək edirik.',
      questions: [
        'Yüklərimiz üçün Orta Dəhliz dənizdən daha sürətli və ucuzdurmu?',
        'Tam yük, yığma yük, dəmir yolu, yoxsa çay: hər marşruta hansı uyğundur?',
        'Daşımaya düzgün tarif ödəyirikmi və hansı marşrutları yenidən tenderə çıxarmalıyıq?',
      ],
      deliverables: [
        'Dəhliz və daşıma növlərinin xərc, vaxt və risk üzrə müqayisəsi',
        'Daşıyıcıların qısa siyahısı, tender paketi və reytinqlər',
        'Hesab-fakturaların müqavilə tarifləri ilə auditi',
      ],
    },
    {
      id: 'carbon',
      tab: 'Karbon',
      title: 'Logistika emissiyaları',
      text: 'Yükləriniz marşrut, daşıma növü, göndəriş və müştəri üzrə nə qədər CO₂e atır: GLEC Framework və ISO 14083 standartı ilə hesablanır. Həmçinin xərci artırmadan emissiyanı azaldan dəyişiklikləri göstəririk.',
      questions: [
        'Daşımalarımızın karbon izi nə qədərdir?',
        'Avtomobil yolundan dəmir yoluna və ya çaya keçid nə qədər qənaət edər?',
        'Göndəriş emissiyalarını soruşan müştərilərə nə deyək?',
      ],
      deliverables: [
        'Marşrut və daşıma növü üzrə emissiyaların ilkin hesabı',
        'Xərc təsiri ilə birlikdə azaltma ssenariləri',
        'Müştəri və davamlılıq hesabatları üçün emissiya rəqəmləri',
      ],
    },
    {
      id: 'data',
      tab: 'Məlumat və panellər',
      title: 'Yenilənən modellər və panellər',
      text: 'Birdəfəlik hesabatla kifayətlənmirik: Power Query, Excel, Alteryx, Tableau Prep və Python-da hər yeni məlumatla yenilənən məlumat axınları və modellər, Power BI, Tableau və Looker-də interaktiv panellər qururuq ki, komandanız nəticələri həmişə görsün. Sizin üçün etdiyimiz istənilən təhlil bu şəkildə təhvil verilə bilər; komandanız üçün seminarlar da keçirik.',
      questions: [
        'Logistika hesabatlarımızdakı rəqəmlərə etibar edə bilərikmi?',
        'Çatdırılmalar harada yavaşlayır və ya uğursuz olur, niyə?',
        'Hər ay eyni hesabatı yenidən qurmağı necə dayandıraq?',
      ],
      deliverables: [
        'Power BI, Tableau və ya Looker-də avtomatik yenilənən interaktiv panel',
        'Sənədləşdirilmiş, yenilənən axınlar və modellər (Power Query, Excel, Alteryx, Tableau Prep, Python)',
        'Sizin məlumatlarınız üzərində seminarlar və təlimlər',
      ],
    },
    {
      id: 'websites',
      tab: 'Veb-saytlar',
      title: 'Veb-saytlar',
      text: 'Nə iş gördüyünüzü aydın izah edən və sizinlə əlaqəni asanlaşdıran şirkət saytı. Səhifələri planlaşdırır, mətnləri yazır, saytın dizaynını hazırlayır, qurur və yayıma veririk. Sayt telefonda rahat açılır və bir neçə dildə ola bilər.',
      questions: [
        'Saytımız nə iş gördüyümüzü bir neçə saniyəyə izah edirmi?',
        'Müştərilər bizi asanlıqla tapıb telefondan əlaqə saxlaya bilirmi?',
        'Hər şeyi yenidən qurmadan yeni dil və ya səhifəni necə əlavə edək?',
      ],
      deliverables: [
        'Telefon və kompüter üçün hazırlanmış sayt',
        'Azərbaycan, ingilis və ya türk dilində səhifə mətnləri',
        'Əlaqə forması və ya WhatsApp keçidi, axtarış sistemləri üçün ilkin sazlama',
      ],
    },
    {
      id: 'content',
      tab: 'Sİ ilə kontent',
      title: 'Süni intellektlə kontent',
      text: 'Şirkətiniz haqqında qısa videolar, paylaşımlar və məqalələr; süni intellekt alətləri ilə daha tez hazırlanır. Mövzuları və üslubu sizinlə razılaşdırırıq, süni intellekt qaralama, şəkil və səsləndirmədə kömək edir, dərcdən əvvəl isə hər faktı və hər cümləni insan yoxlayır.',
      questions: [
        'Böyük marketinq komandası olmadan necə müntəzəm paylaşım edək?',
        'Texniki məhsulu sadə dillə necə izah edək?',
        'Süni intellektdən istifadə edib öz üslubumuzu necə qoruyaq?',
      ],
      deliverables: [
        'Mövzular və tarixlərlə aylıq kontent planı',
        'Dərcə hazır səsli qısa videolar, paylaşımlar və məqalələr',
        'Bütün mətnlərin şirkətinizin üslubunda olması üçün qısa üslub bələdçisi',
      ],
    },
  ],
  questionsLabel: 'Cavab verdiyimiz suallar',
  deliverablesLabel: 'Nə əldə edirsiniz',
  steps: [
    {
      title: 'Mövqeyi müəyyən edirik',
      text: 'Məlumatlarınızı toplayır, malların, xərcin və xidmətin bu gün necə hərəkət etdiyini xəritələyir və faktlar üzərində razılaşırıq.',
    },
    {
      title: 'Variantları modelləşdiririk',
      text: 'Qarşınızdakı seçimlər üçün ssenarilər qurur, onların xərcini, xidmət səviyyəsini, vaxtını və karbonunu yan-yana qoyuruq.',
    },
    {
      title: 'İstiqaməti təyin edirik',
      text: 'Bir aydın istiqamət, onu həyata keçirmək üçün plan və komandanızın nəzarəti davam etdirməsi üçün alətlər təklif edirik.',
    },
  ],
  engagements: [
    {
      title: 'Xidmət xərcinin təhlili',
      length: '4–6 həftə',
      text: 'Logistika xərcləri nəzərə alınmaqla müştəri, məhsul və kanal üzrə mənfəət və prioritetə görə sıralanmış addımlar.',
    },
    {
      title: 'Anbar yeri tədqiqatı',
      length: '6–10 həftə',
      text: 'Ehtiyatı harada saxlamaq, neçə anbar və hansı axınlar: ümumi xərc və xidmət üzrə yoxlanılmış, investisiya qərarına hazır.',
    },
    {
      title: 'Ehtiyatın seqmentasiyası',
      length: '4–8 həftə',
      text: 'Çeşidinizin ABC-XYZ təhlili, hər seqment üçün sığorta ehtiyatı və sifariş qaydaları ilə.',
    },
    {
      title: 'Dəhliz və daşıma növü tədqiqatı',
      length: '4–6 həftə',
      text: 'Bir axın üçün marşrut və daşıma növlərinin çatdırılmış xərc, vaxt, etibarlılıq və CO₂e üzrə müqayisəsi, onları icra edə biləcək operatorlarla.',
    },
    {
      title: 'Logistikanın karbon izi',
      length: '3–6 həftə',
      text: 'GLEC Framework əsasında marşrut, daşıma növü və müştəri üzrə emissiyalar və azaltma ssenariləri.',
    },
    {
      title: 'Yenilənən hesabat qurulması',
      length: '2–6 həftə',
      text: 'Seçdiyiniz alətdə yenilənən məlumat axını və interaktiv panel: nəticələr heç nəyi yenidən qurmadan yenilənir. Komandanız üçün seminarla birlikdə təhvil verilir.',
    },
  ],
  start: {
    title: 'Necə başlamaq olar',
    lead: 'Hər biri bir suala tez cavab verən kiçik, həcmi əvvəlcədən müəyyən işlər. Böyük layihədən əvvəl yaxşı ilk addım.',
    items: [
      {
        title: 'Xidmət xərcinə qısa baxış',
        tag: 'Əsas təklifimiz',
        text: 'Çatdırılma, anbar və xidmət xərcləri hesablananda hansı müştərilərin, məhsulların və kanalların zərərə işlədiyini göstəririk.',
      },
      {
        title: 'Anbar yerinin yoxlanması',
        tag: 'Sabit ödəniş',
        text: 'Anbarın, habın və ya deponun harada olmalı olduğunu müştərilərinizin həcminə görə tapır, real namizəd yerləri daşıma xərci və çatdırılma vaxtı üzrə müqayisə edirik. Yalnız çatdırılma ünvanları (və ya sadəcə şəhərlər) və həcmlər lazımdır.',
      },
      {
        title: 'Ehtiyatın sağlamlıq yoxlaması',
        tag: 'Sabit ödəniş',
        text: 'ABC-XYZ və sığorta ehtiyatı təhlili: pulun ehtiyatda harada ilişib qaldığını və malın harada qurtara biləcəyini göstərir.',
      },
      {
        title: 'Logistika xərclərinin yoxlanması',
        tag: 'Sabit ödəniş',
        text: 'Sifariş, boşaltma nöqtəsi və çatdırılma marşrutu başına xərc və hər birinin harada azala biləcəyi.',
      },
      {
        title: 'Çeşidinizin mini-təhlili',
        tag: 'Ödənişsiz',
        text: 'İlk söhbətdən sonra, NDA əsasında, məhsullar üzrə 12 aylıq satışı göndərin: yalnız məhsul kodları və aylıq miqdarlar, müştəri adları və qiymətlər olmadan. 5 gün ərzində ABC-XYZ qrafikini və üç nəticəni göndəririk.',
      },
      {
        title: 'Assosiasiyalar üçün seminar',
        tag: 'Ödənişsiz, qruplar üçün',
        text: 'Assosiasiyalar, palatalar və ticarət evləri üçün: 30 dəqiqə onlayn, uydurma nümunə üzərində. İştirakçılar öz rəqəmləri ilə fərdi işləyir və heç nə paylaşmırlar.',
      },
    ],
  },
  servicesPage: {
    title: 'Xidmətlər | Meridel Advisory',
    description:
      'Təchizat zənciri və logistika üzrə konsaltinq: xidmət xərci, anbar yeri və şəbəkələr, ehtiyat və ABC-XYZ təhlili, daşıma və dəhlizlər, logistika emissiyaları, məlumat təhlili və panellər. Həmçinin veb-saytlar və süni intellektlə kontent.',
    h1: 'Xidmətlər',
    lead: 'Logistikanın mənfəətinizi harada azaltdığını tapır və bunu düzəldirik, xidmət xərcindən başlayaraq. Hər layihə bir aydın tövsiyə və komandanızın istifadə etməyə davam edəcəyi alətlərlə bitir. Həmçinin şirkət saytları qurur və süni intellektlə kontent hazırlayırıq.',
    independentTitle: 'Müstəqil yanaşma',
    independentText:
      'Daşıma, anbar xidməti və ya proqram təminatı satmırıq. Məhz buna görə hər variantı obyektiv müqayisə edə bilirik və tövsiyələrimiz maliyyə ilə əməliyyat birlikdə baxanda da özünü doğruldur.',
    workshopsTitle: 'Seminarlar və təlimlər',
    workshopsText:
      'Analitiklər, planlaşdırıcılar və menecerlər üçün yarım gündən iki günə qədər məşğələlər: əyani və ya onlayn, ingilis, Azərbaycan və ya türk dilində. Sizin öz məlumatlarınızdan istifadə edirik, ona görə məşğələdə qurulan panellər və modellər sizdə qalır.',
    workshopTopics: [
      'İnsanların həqiqətən oxuduğu panellərin dizaynı',
      'Power Query, Alteryx və Tableau Prep ilə məlumat hazırlığı',
      'Logistika KPI-ları: nəyi və necə ölçmək',
      'Təchizat zənciri analitikasında süni intellekt və avtomatlaşdırma',
    ],
    pricingTitle: 'Qiymətləndirmə',
    pricingText:
      'Ödənişsiz ilk görüşdən sonra sual, əhatə, müddət və sabit ödənişi göstərən qısa təklif göndəririk. Saatlıq, sonu bilinməyən hesablaşma yoxdur.',
  },
  diagrams: {
    example: 'İllüstrativ nümunə',
    modes: {
      title: 'Daşıma növünün seçimi: xərc və vaxt',
      x: 'Daha sürətli',
      y: 'Tona görə daha ucuz',
      sea: 'Dəniz',
      river: 'Çay',
      rail: 'Dəmir yolu',
      multimodal: 'Dəmir yolu + avtomobil',
      road: 'Avtomobil',
    },
    network: {
      title: 'Anbar üçün ən yaxşı yerin tapılması',
      customers: 'Müştərilər, həcmə görə',
      sites: 'Mümkün yerlər',
      best: 'Ən yaxşı yer',
    },
    abc: {
      title: 'ABC-XYZ: hər qrup üçün öz siyasəti',
      value: 'Dəyər',
      demand: 'Tələb',
      rows: ['A', 'B', 'C'],
      cols: ['X sabit', 'Y dəyişkən', 'Z qeyri-müntəzəm'],
      cells: [
        ['Az ehtiyat, avtomatik sifariş', 'Sığorta ehtiyatı, yaxın nəzarət', 'Sifarişlə alış və ya istehsal'],
        ['Avtomatik sifariş', 'Standart sığorta ehtiyatı', 'Kiçik bufer və ya sifarişlə'],
        ['Sadə min–maks', 'Dövri yoxlama', 'Yoxlayın və ya çeşiddən çıxarın'],
      ],
    },
    cts: {
      title: 'Eyni satış, fərqli mənfəət',
      a: 'Müştəri A',
      b: 'Müştəri B',
      margin: 'Ümumi marja',
      costs: 'Xidmət xərci',
      net: 'Xalis mənfəət',
      currency: 'AZN',
    },
    carbon: {
      title: 'Daşınan hər ton üçün CO₂e',
      note: 'İndeks, bütün yol avtomobillə = 100',
      rows: [
        { label: 'Bütün yol avtomobillə', value: 100 },
        { label: 'Dəmir yolu, uclarda avtomobil', value: 42 },
        { label: 'Dəniz, sonra dəmir yolu', value: 26 },
      ],
    },
    dash: {
      title: 'Çatdırılma performansı',
      kpis: [
        { label: 'Tamamlanıb', value: '94,2%' },
        { label: 'Vaxtında', value: '88,6%' },
        { label: 'Orta çatdırılma', value: '41 dəq' },
      ],
      funnelTitle: 'Sifariş mərhələləri',
      stages: ['Yaradılıb', 'Qəbul edilib', 'Götürülüb', 'Çatdırılıb'],
      failTitle: 'Sifarişlər harada pozulur',
      fails: ['Kuryer yoxdur', 'Mağazada gecikmə', 'Müştəri'],
    },
    web: {
      title: 'Sadə şirkət saytı',
      address: 'sirketiniz.az',
      menu: ['Məhsullar', 'Haqqımızda', 'Əlaqə'],
      headline: 'Nə iş gördüyünüz, bir aydın cümlə ilə',
      button: 'Bizə yazın',
      cards: ['Məhsullar', 'Çatdırılma', 'Qiymətlər'],
      langs: ['AZ', 'EN', 'TR'],
    },
    content: {
      title: 'Mövzudan hazır paylaşıma',
      steps: [
        { label: 'Mövzu və üslub', text: 'Sizinlə razılaşdırırıq', who: 'Birlikdə' },
        { label: 'Qaralama', text: 'Mətn, şəkil və səsləndirmə', who: 'Sİ ilə' },
        { label: 'Yoxlama', text: 'Hər fakt və hər cümlə', who: 'İnsan' },
        { label: 'Dərc', text: 'Sizin təsdiqinizdən sonra', who: 'Siz' },
      ],
      note: 'Sizin təsdiqiniz olmadan heç nə dərc edilmir.',
    },
  },
  insights: {
    title: 'Məqalələr | Meridel Advisory',
    description: 'Təchizat zənciri xərcləri, ehtiyat və logistika məlumatları haqqında rəqəmlərlə işləyən insanlar üçün praktik məqalələr.',
    h1: 'Məqalələr',
    lead: 'Təchizat zənciri xərcləri, ehtiyat və logistika məlumatları haqqında rəqəmlərlə işləyən insanlar üçün praktik məqalələr.',
    readMore: 'Məqaləni oxuyun',
    by: 'Müəllif:',
    back: 'Bütün məqalələr',
    otherLang: 'Read this article in English',
    keyTakeaways: 'Əsas məqamlar',
    contents: 'Bu məqalədə',
    related: 'Digər məqalələr',
    watch: 'Qısa videoya baxın',
    watchText: 'Bu məqalədəki nümunəni izah edən qısa animasiyalı video.',
    minRead: 'dəq oxu',
  },
  anim: {
    replay: 'Yenidən oynadın',
    cts: {
      title: 'Eyni satış, fərqli mənfəət',
      a: 'Müştəri A',
      b: 'Müştəri B',
      margin: 'Ümumi marja',
      costs: ['Sifarişlərin emalı', 'Anbar əməliyyatları', 'Daşıma', 'Qaytarmalar', 'Ödəniş müddəti'],
      net: 'Xalis mənfəət',
      note: 'Nümunə rəqəmlər, bir müştəri üzrə bir ayda, AZN ilə.',
    },
    safety: {
      title: 'Sığorta ehtiyatı xidməti necə qoruyur',
      stock: 'Anbardakı ehtiyat',
      rop: 'Sifariş nöqtəsi',
      ss: 'Sığorta ehtiyatı',
      order: 'Sifariş verilir',
      arrive: 'Mal gəlir',
      lead: 'Çatdırılma müddəti',
      time: 'Həftələr',
      note: 'Həftəlik tələb təxminən 100 ədəd, çatdırılma müddəti dörd həftə, xidmət səviyyəsi 95%.',
    },
    audit: {
      title: 'Hesab-fakturaların müqavilə ilə yoxlanılması',
      shipment: 'Daşıma',
      invoiced: 'Faktura',
      contract: 'Müqavilə',
      check: 'Yoxlama',
      ok: 'Düzdür',
      found: 'Aşkar edilən artıq ödənişlər',
      rows: [
        { lane: 'Bakı → Tbilisi', invoiced: 1100, contract: 1100, note: '' },
        { lane: 'Bakı → İstanbul', invoiced: 3486, contract: 3400, note: 'Yanacaq əlavəsi' },
        { lane: 'Sumqayıt → Gəncə', invoiced: 460, contract: 460, note: '' },
        { lane: 'Bakı → Aktau', invoiced: 2612, contract: 2520, note: 'Yanlış çəki aralığı' },
        { lane: 'Bakı → Varşava', invoiced: 4516, contract: 4480, note: 'Sifariş edilməmiş gözləmə' },
      ],
    },
  },
  about: {
    title: 'Haqqımızda | Meridel Advisory',
    description: 'Meridel Advisory Varşava və Bakıdan işləyən, təchizat zənciri, maliyyə və məlumat üzrə mütəxəssislərdən ibarət kiçik, müstəqil komandadır.',
    h1: 'Haqqımızda',
    lead: 'Meridian dənizçilərin öz mövqelərini müəyyən etmək üçün istifadə etdiyi xətdir. Biz də təchizat zənciriniz üçün eyni şeyi edirik: harada dayandığınızı dəqiqləşdirir, sonra aydın istiqamət təyin edirik.',
    bio: [
      'Meridel Advisory təchizat zənciri, maliyyə və məlumat üzrə mütəxəssislərdən ibarət kiçik, müstəqil komandadır. Varşava və Bakıdan Azərbaycan, BƏƏ, Polşa və Türkiyədə logistikanın böyük xərc olduğu şirkətlərlə, həmçinin Avropa, Qafqaz, Mərkəzi Asiya, Çin və Körfəz arasında ticarət edən şirkətlərlə işləyirik.',
      'Təcrübəmizi Polşa və Azərbaycanda beynəlxalq şirkətlərin daxilində qazanmışıq: bankçılıq, səhiyyə və tibbi məhsullar, pərakəndə satış, tikinti materialları istehsalı, sifarişlə çatdırılma və taksi xidmətləri. Logistika, xərc və xidmət qərarlarının əslində necə verildiyini və modelin məsləhətçilər gedəndən sonra da istifadə olunması üçün nə lazım olduğunu orada öyrənmişik.',
      'İşimizə logistika şəbəkəsi və xidmət xərci modelləri, ehtiyat risklərinin simulyasiyası, anbar yerləşdirmə tədqiqatları, logistika karbon emissiyalarının hesablanması, çatdırılma performansı analitikası və bunları izləyən panellər daxildir. Bu modellər birlikdə Benilüks, DACH, İberiya, İtaliya və daha geniş EMEA regionunda illik 700 000 avrodan çox qənaət gətirib.',
      'Təcrübəmiz həm maliyyə, həm də əməliyyat sahəsində olduğuna görə hər tövsiyəmiz yalnız əməliyyat göstəriciləri ilə deyil, mənfəət və zərər hesabatı ilə də əlaqələndirilir.',
    ],
    industriesTitle: 'Çalışdığımız sahələr',
    industries: [
      'Bank və maliyyə xidmətləri',
      'Səhiyyə və tibbi məhsullar',
      'Pərakəndə satış',
      'Tikinti materialları istehsalı',
      'Sifarişlə çatdırılma və taksi xidmətləri',
      'Logistika və daşıma',
    ],
    founderTitle: 'Təsisçi',
    founderRole: 'Təsisçi, təchizat zənciri maliyyəsi və şəbəkə optimallaşdırılması',
    credentialsTitle: 'Təhsil və sertifikatlar',
    credentials: [
      'Data Elmi üzrə magistr dərəcəsi (WSB Universiteti, Polşa), fərqlənmə ilə',
      'Mühasibat uçotu və audit üzrə magistr dərəcəsi (UNEC, Azərbaycan)',
      'Maliyyə üzrə bakalavr dərəcəsi (UNEC, Azərbaycan)',
      'Alteryx Designer Core sertifikatı',
      'J.P. Morgan Greenbelt sertifikatı (Alteryx, Tableau, Python)',
      'CFA Institute Investment Foundations',
    ],
    toolsTitle: 'İstifadə etdiyimiz alətlər',
    languagesTitle: 'Dillər',
    languages: 'İngilis, Azərbaycan və türk dilləri',
    principlesTitle: 'Necə işləyirik',
    principles: [
      { title: 'Əvvəl faktlar, sonra fikirlər', text: 'Hər tövsiyə sizin öz məlumatlarınıza əsaslanır və hesablamaları açıq göstəririk.' },
      { title: 'Bir aydın istiqamət', text: 'Variantları müqayisə edir, sonra birini tövsiyə edirik. Əlinizdə yalnız imkanlar siyahısı qalmamalıdır.' },
      { title: 'Sizdə qalan alətlər', text: 'Modellər və panellər sənədləşdirilərək təhvil verilir ki, komandanız onları bizsiz də işlədə bilsin.' },
    ],
  },
  contact: {
    title: 'Əlaqə | Meridel Advisory',
    description: 'Meridel Advisory ilə ödənişsiz 20 dəqiqəlik görüş təyin edin.',
    h1: '20 dəqiqəlik görüşlə başlayın',
    lead: 'Nəyə qərar vermək istədiyinizi bizə yazın. İlk görüş ödənişsizdir; uyğun tərəfdaş olmasaq, bunu açıq deyəcəyik.',
    emailLabel: 'Bizə yazın',
    whatTitle: 'Yazmağınız faydalı olar',
    what: [
      'Qərar və ya problem bir-iki cümlə ilə',
      'Məlumatlarınızın hansı sistemlərdə olduğu (ERP, TMS, planlaşdırma alətləri, cədvəllər)',
      'Əgər varsa, son tarix',
    ],
    locationTitle: 'Harada yerləşirik',
    location:
      'Varşava, Polşa və Bakı, Azərbaycan. Azərbaycan, BƏƏ, Polşa və Türkiyədəki şirkətlərlə işləyirik. Görüşlər əyani və ya onlayn.',
    linkedinLabel: 'Tural Bayramli LinkedIn-də',
  },
  cta: {
    title: 'Təchizat zəncirinizdə qərar verməlisiniz?',
    text: 'Bizə danışın. İlk görüş ödənişsizdir.',
    button: 'Ödənişsiz görüş təyin edin',
  },
  footer: {
    rights: 'Bütün hüquqlar qorunur.',
    tagline: 'Təchizat zənciri və logistika üzrə konsaltinq, Avropadan Asiyaya və Körfəzə qədər.',
  },
  notFound: {
    title: 'Səhifə tapılmadı',
    text: 'Bu səhifə mövcud deyil və ya köçürülüb.',
    home: 'Ana səhifəyə keçin',
  },
};

export const tools = [
  'Excel',
  'Power Query',
  'Alteryx',
  'Tableau Prep',
  'Tableau',
  'Power BI',
  'Looker Studio',
  'Looker',
  'SQL',
  'Python',
  'SAP S/4HANA',
  'Blue Yonder',
  'Databricks',
];

// Turkish: the main pages only. Article and animation labels are never shown in Turkish,
// so they reuse the English ones.
const tr: Dict = {
  htmlLang: 'tr',
  locale: 'tr-TR',
  skip: 'İçeriğe geç',
  nav: {
    services: 'Hizmetler',
    insights: 'Makaleler',
    about: 'Hakkımızda',
    contact: 'İletişim',
    menu: 'Menü',
    main: 'Ana menü',
    close: 'Menüyü kapat',
    bookCall: 'Görüşme planlayın',
    allServices: 'Tüm hizmetler',
    company: 'Şirket',
  },
  switchLabel: 'English',
  switchShort: 'EN',
  home: {
    title: 'Meridel Advisory | Tedarik zinciri ve lojistik danışmanlığı',
    description:
      'Varşova ve Bakü’den Azerbaycan, BAE, Polonya ve Türkiye’deki şirketlere tedarik zinciri danışmanlığı. Lojistiğin kârınızı nerede erittiğini hizmet maliyetinden başlayarak buluyor; stok, depo yeri, taşıma ve emisyon kararlarının arkasındaki modelleri kuruyoruz.',
    h1: 'Konumunuzu belirliyoruz. Rotayı birlikte çiziyoruz.',
    lead:
      'Meridel Advisory bir tedarik zinciri danışmanlık şirketidir. Lojistiğin kârınızı nerede erittiğini hizmet maliyetinden başlayarak bulup düzeltiyor, ardından sonraki kararlarınızın modellerini kuruyoruz: stok, depo yeri, rotalar ve navlun emisyonları.',
    ctaPrimary: 'Ücretsiz görüşme planlayın',
    ctaSecondary: 'Hizmetlerimizi inceleyin',
    adviseTitle: 'Mallarınızın nasıl taşınacağını biz tasarlarız. Taşımayı biz yapmayız.',
    adviseText:
      'Nakliye organizatörü ya da taşıyıcı değiliz; size satacağımız tek şey doğru cevap. Mallarınızı taşımanın ve depolamanın her yolunu maliyet, süre, risk ve karbon açısından karşılaştırır, size uyanı öneririz.',
    servicesTitle: 'Neler üzerinde çalışıyoruz',
    servicesLead: 'Asıl işimiz tedarik zinciri ve veride altı alan, yöntem ise tek: gerçekleri netleştir, seçenekleri modelle, tek bir yön öner. Ayrıca web siteleri kuruyor ve yapay zekâ ile içerik hazırlıyoruz.',
    servicesMore: 'Tüm hizmetlerin ayrıntıları',
    marketsTitle: 'Kimlerle çalışıyoruz',
    marketsLead:
      'Distribütörler, toptancılar, perakende zincirleri, e-ticaret satıcıları, gıda üreticileri ve sanayi şirketleri: lojistiğin büyük bir maliyet ya da günlük bir baş ağrısı olduğu her şirket.',
    marketsNote: 'Ülkeler arası ticaret bir artı, asla bir şart değil.',
    markets: [
      { name: 'Azerbaycan', text: 'Bakü’den, yüz yüze veya çevrim içi; Azerbaycan Türkçesi veya İngilizce.' },
      { name: 'Birleşik Arap Emirlikleri', text: 'Çevrim içi, İngilizce.' },
      { name: 'Polonya', text: 'Varşova’dan, yüz yüze veya çevrim içi; İngilizce.' },
      { name: 'Türkiye', text: 'Çevrim içi; Türkçe veya İngilizce.' },
    ],
    mapTitle: 'Avrupa’dan Çin’e ve Körfez’e, Kafkasya ve Orta Asya üzerinden',
    mapLead:
      'Avrupa’yı Türkiye, Kafkasya, Hazar, Orta Asya, Çin ve Körfez’e bağlayan ticaret yolları üzerinde çalışıyoruz. Bu yollardaki operatörleri ve taşıyıcıları tanıyoruz; bu yüzden modellediğimiz her seçenek gerçekten rezerve edebileceğiniz bir seçenektir.',
    lanes: {
      middle: 'Orta Koridor: Çin, Kazakistan, Hazar, Kafkasya, Türkiye ve Avrupa',
      south: 'Kuzey–Güney: Hazar’dan Körfez’e',
      europe: 'Avrupa içinde: karayolu, demiryolu ve nehir',
    },
    cities: {
      rotterdam: 'Rotterdam',
      warsaw: 'Varşova',
      istanbul: 'İstanbul',
      tbilisi: 'Tiflis',
      baku: 'Bakü',
      aktau: 'Aktau',
      almaty: 'Almatı',
      xian: 'Şian',
      dubai: 'Dubai',
    },
    regions: {
      europe: 'Avrupa',
      turkiye: 'Türkiye',
      caucasus: 'Kafkasya',
      centralAsia: 'Orta Asya',
      china: 'Çin',
      gulf: 'Körfez',
    },
    dataTitle: 'Ekibinizin harekete geçebileceği veriler',
    dataText:
      'Ham operasyon verisini insanların kullanmaya devam ettiği modellere ve canlı panolara dönüştürüyoruz: temiz, belgelenmiş ve kolayca değiştirilebilir; tek seferlik bir tablo değil.',
    dataPoints: [
      'Teslimat ve son kilometre performansı: siparişten kapıya kadar siparişlerin nerede yavaşladığı, başarısız olduğu veya iptal edildiği',
      'Lojistik KPI çerçeveleri ve kontrol kulesi panoları: biri yönetim, biri günlük operasyon için',
      'ERP, TMS ve tablolardan otomatik veri hazırlığı; böylece aylık rapor kendi kendini hazırlar',
    ],
    toolsLabel: 'Kullandığımız araçlar',
    workshopTitle: 'Atölyeler ve eğitimler',
    workshopText:
      'Analistler ve yöneticiler için kendi verileriniz üzerinde uygulamalı oturumlar: pano tasarımı, veri hazırlığı ve modelleme, yapay zekâ ve otomasyonun tedarik zinciri analitiğini nasıl değiştirdiği.',
    approachTitle: 'Bir proje nasıl ilerler',
    approachLead: 'Her proje aynı üç aşamadan geçer; böylece nerede olduğumuzu ve sırada ne olduğunu her zaman bilirsiniz.',
    engagementsTitle: 'Tipik projeler',
    engagementsLead: 'Üstlendiğimiz işlerden örnekler. Her biri net bir soru, süre ve sabit ücretle planlanır.',
    insightsTitle: 'Son makaleler',
    insightsAll: 'Tüm makaleler',
    founderTitle: 'Biz kimiz',
    founderText:
      'Tural Bayramli’nin kurduğu, tedarik zinciri, finans ve veri uzmanlarından oluşan küçük bir ekibiz. Polonya ve Azerbaycan’daki uluslararası şirketlerin içinde bankacılık, sağlık, perakende, yapı malzemeleri üretimi ve hızlı teslimat alanlarında çalıştık; bu yüzden bu kararların içeriden nasıl göründüğünü biliyoruz. Ağ, hizmet maliyeti ve stok modellerimiz yıllık 700.000 avronun üzerinde tasarruf sağladı.',
    founderMore: 'Hakkımızda daha fazlası',
    videoPause: 'Arka plan videosunu durdur',
    videoPlay: 'Arka plan videosunu oynat',
    bandText: 'Her konteyner, gemi ve tır verilerinizde bir satırdır. Biz bu satırları kararlara dönüştürüyoruz.',
    bandCta: 'Ücretsiz 20 dakikalık bir görüşmeyle başlayın.',
  },
  modes: [
    {
      key: 'sea-river',
      title: 'Deniz ve nehir',
      text: 'Konteyner hatları, Hazar feribotları ve nehir mavnaları: zaman elverdiğinde ton başına en düşük maliyet.',
    },
    {
      key: 'rail',
      title: 'Demiryolu',
      text: 'Orta Asya ve Kafkasya üzerinden, Çin ile Avrupa arasında blok trenler ve vagonlar.',
    },
    {
      key: 'road',
      title: 'Karayolu',
      text: 'Hız, esneklik ve müşteriye son kilometre için komple ve parsiyel yükler.',
    },
    {
      key: 'warehouse',
      title: 'Depolama',
      text: 'Stokunuzun nerede durduğu, her pazara ne kadar hızlı ve ne kadar ucuza hizmet verebileceğinizi belirler.',
    },
  ],
  services: [
    {
      id: 'cost-to-serve',
      tab: 'Hizmet maliyeti',
      title: 'Hizmet maliyeti',
      text: 'Sipariş işleme, depolama, taşıma, iadeler ve ödeme vadeleri hesaba katıldıktan sonra her müşterinin, ürünün ve kanalın gerçek kârı.',
      questions: [
        'Hangi müşteriler kazandırdığından fazlasına mal oluyor?',
        'Hangi asgari sipariş veya teslimat koşulları bunu düzeltir?',
        'Nerede hizmet seviyesine göre fiyatlandırmalıyız?',
      ],
      deliverables: [
        'Müşteri, ürün ve rota bazında hizmet maliyeti modeli',
        'Önceliklendirilmiş aksiyonlarla kârlılık haritası',
        'Fiyatlandırma ve hizmet politikası seçenekleri',
      ],
    },
    {
      id: 'network',
      tab: 'Depolar',
      title: 'Ağlar ve depolar',
      text: 'Depolarınız, aktarma merkezleriniz ve dağıtım noktalarınız nerede olmalı, kaç tane gerekli ve hangi akışlar bunlardan geçmeli. Ağırlık merkeziyle başlıyoruz: her müşteri hacmine göre ağırlıklandırıldığında talebin gerçekte nerede toplandığı. Ardından gerçek aday lokasyonlarınızı taşıma maliyeti ve teslimat süresine göre test ediyoruz.',
      questions: [
        'Depomuz, müşterilerimizin gerçekte bulunduğu yere göre doğru yerde mi?',
        'Bir sonraki depomuz nerede olmalı?',
        'Bu bölgeye kendimiz mi, yoksa bir 3PL aracılığıyla mı hizmet vermeliyiz?',
        'Depo alanımız talebin gittiği yönde mi?',
      ],
      deliverables: [
        'Ağırlık merkezi ve lokasyon senaryolarıyla ağ modeli',
        'Depo kapasitesi ve akış incelemesi',
        'Toplam maliyete göre karşılaştırılmış 3PL seçenekleri',
      ],
    },
    {
      id: 'inventory',
      tab: 'Stok',
      title: 'Stok',
      text: 'Ne kadar stoka, nerede ve hangi ürünlerde ihtiyacınız olduğu. ABC-XYZ analizi ürün yelpazenizi değere ve talebin ne kadar istikrarlı olduğuna göre sınıflandırır; böylece her grup doğru politikayı alır.',
      questions: [
        'Hangi ürünler hizmeti korumadan nakit bağlıyor?',
        'Gerçekte ne kadar emniyet stokuna ihtiyacımız var?',
        'Hangi ürünleri stokta tutmalı, hangilerini siparişe göre almalıyız?',
      ],
      deliverables: [
        'Ürün yelpazenizin ABC-XYZ segmentasyonu',
        'Ürün bazında emniyet stoku ve yeniden sipariş noktaları',
        'Stok ve hizmet seviyesi panosu',
      ],
    },
    {
      id: 'transport',
      tab: 'Taşıma',
      title: 'Taşıma ve koridorlar',
      text: 'Hangi rota ve hangi mod: deniz, nehir, demiryolu, karayolu ya da bir kombinasyon. Koridorları ve taşıyıcıları varış noktasına kadar toplam maliyet, transit süre, güvenilirlik ve risk açısından karşılaştırır, ardından ihaleye çıkmanıza yardımcı oluruz.',
      questions: [
        'Orta Koridor bizim akışlarımız için denizden daha hızlı ve ucuz mu?',
        'Komple yük, parsiyel, demiryolu ya da nehir: her hatta hangisi uygun?',
        'Doğru navlun fiyatlarını mı ödüyoruz ve hangi hatları yeniden ihaleye çıkarmalıyız?',
      ],
      deliverables: [
        'Maliyet, süre ve risk açısından koridor ve mod karşılaştırması',
        'Taşıyıcı kısa listesi, ihale dosyası ve değerlendirme kartları',
        'Sözleşme fiyatlarına göre navlun faturası denetimi',
      ],
    },
    {
      id: 'carbon',
      tab: 'Karbon',
      title: 'Lojistik emisyonları',
      text: 'Navlununuzun hat, mod, sevkiyat ve müşteri bazında ne kadar CO₂e saldığı, GLEC Çerçevesi ve ISO 14083 ile hesaplanır; maliyeti artırmadan hangi değişikliklerin bunu azalttığını gösteririz.',
      questions: [
        'Taşımacılığımızın karbon ayak izi nedir?',
        'Karayolundan demiryoluna veya nehre geçmek ne kadar tasarruf sağlar?',
        'Sevkiyat emisyonlarını soran müşterilere ne söyleriz?',
      ],
      deliverables: [
        'Hat ve mod bazında taşıma emisyonları başlangıç değeri',
        'Maliyet etkileriyle birlikte azaltım senaryoları',
        'Müşteri ve sürdürülebilirlik raporlaması için emisyon rakamları',
      ],
    },
    {
      id: 'data',
      tab: 'Veri ve panolar',
      title: 'Güncellenebilir modeller ve panolar',
      text: 'Tek seferlik bir raporla kalmıyoruz: Power Query, Excel, Alteryx, Tableau Prep ve Python ile her yeni veriyle güncellenen veri akışları ve modeller, Power BI, Tableau ve Looker ile etkileşimli panolar kuruyoruz; böylece ekibiniz sonuçları her zaman görür. Sizin için yaptığımız her analiz bu şekilde teslim edilebilir; ekibinizi eğitmek için atölyeler de düzenliyoruz.',
      questions: [
        'Lojistik raporlarımızdaki rakamlara güvenebilir miyiz?',
        'Teslimatlar nerede ve neden yavaşlıyor ya da başarısız oluyor?',
        'Aynı raporu her ay yeniden hazırlamaktan nasıl kurtuluruz?',
      ],
      deliverables: [
        'Power BI, Tableau veya Looker ile otomatik güncellenen etkileşimli pano',
        'Belgelenmiş, güncellenebilir akışlar ve modeller (Power Query, Excel, Alteryx, Tableau Prep, Python)',
        'Kendi verileriniz üzerinde atölyeler ve eğitim',
      ],
    },
    {
      id: 'websites',
      tab: 'Web siteleri',
      title: 'Web siteleri',
      text: 'Ne yaptığınızı net anlatan ve size ulaşmayı kolaylaştıran bir şirket sitesi. Sayfaları planlıyor, metinleri yazıyor, siteyi tasarlayıp kuruyor ve yayına alıyoruz. Site telefonda rahat açılır ve birden fazla dilde olabilir.',
      questions: [
        'Sitemiz ne yaptığımızı birkaç saniyede anlatıyor mu?',
        'Müşteriler bizi kolayca bulup telefondan iletişime geçebiliyor mu?',
        'Baştan başlamadan yeni bir dili veya sayfayı nasıl ekleriz?',
      ],
      deliverables: [
        'Telefon ve bilgisayar için tasarlanıp kurulmuş site',
        'Türkçe, İngilizce veya Azerbaycan Türkçesi sayfa metinleri',
        'İletişim formu veya WhatsApp bağlantısı ve temel arama motoru ayarları',
      ],
    },
    {
      id: 'content',
      tab: 'YZ ile içerik',
      title: 'Yapay zekâ ile içerik',
      text: 'Şirketiniz hakkında kısa videolar, paylaşımlar ve yazılar; yapay zekâ araçlarıyla daha hızlı hazırlanır. Konuları ve üslubu sizinle belirliyoruz, yapay zekâ taslak, görsel ve seslendirmede yardımcı oluyor, yayından önce her bilgiyi ve her satırı bir insan kontrol ediyor.',
      questions: [
        'Büyük bir pazarlama ekibi olmadan nasıl düzenli paylaşım yaparız?',
        'Teknik bir ürünü sade bir dille nasıl anlatırız?',
        'Yapay zekâ kullanırken kendi üslubumuzu nasıl koruruz?',
      ],
      deliverables: [
        'Konuları ve tarihleriyle aylık içerik planı',
        'Yayına hazır seslendirmeli kısa videolar, paylaşımlar ve yazılar',
        'Her metnin şirketiniz gibi konuşması için kısa bir üslup rehberi',
      ],
    },
  ],
  questionsLabel: 'Cevapladığımız sorular',
  deliverablesLabel: 'Size teslim ettiklerimiz',
  steps: [
    {
      title: 'Konumu belirle',
      text: 'Verilerinizi toplar, malların, maliyetin ve hizmetin bugün gerçekte nasıl aktığını haritalar ve gerçeklerde uzlaşırız.',
    },
    {
      title: 'Seçenekleri modelle',
      text: 'Önünüzdeki seçimler için senaryolar kurar; maliyet, hizmet, süre ve karbonu yan yana koyarız.',
    },
    {
      title: 'Rotayı çiz',
      text: 'Tek bir yön, onu hayata geçirecek bir plan ve ekibinizin takip için ihtiyaç duyduğu araçları öneririz.',
    },
  ],
  engagements: [
    {
      title: 'Hizmet maliyeti incelemesi',
      length: '4–6 hafta',
      text: 'Lojistik maliyetleri sonrası müşteri, ürün ve kanal bazında kârlılık ve önceliklendirilmiş aksiyon listesi.',
    },
    {
      title: 'Depo yeri çalışması',
      length: '6–10 hafta',
      text: 'Stoku nerede tutmalı, kaç lokasyon ve hangi akışlar: toplam maliyet ve hizmete göre test edilmiş, yatırım kararına hazır.',
    },
    {
      title: 'Stok segmentasyonu',
      length: '4–8 hafta',
      text: 'Ürün yelpazenizin ABC-XYZ analizi; her segment için emniyet stoku ve yeniden sipariş kurallarıyla.',
    },
    {
      title: 'Koridor ve mod çalışması',
      length: '4–6 hafta',
      text: 'Bir akış için rota ve modların toplam maliyet, transit süre, güvenilirlik ve CO₂e açısından karşılaştırması; bunları yürütebilecek operatörlerle.',
    },
    {
      title: 'Lojistik karbon ayak izi',
      length: '3–6 hafta',
      text: 'GLEC Çerçevesi kapsamında hat, mod ve müşteri bazında taşıma emisyonları ve azaltım senaryoları.',
    },
    {
      title: 'Güncellenebilir raporlama kurulumu',
      length: '2–6 hafta',
      text: 'Seçtiğiniz araçta güncellenebilir bir veri akışı ve etkileşimli bir pano: sonuçlar hiçbir şeyi yeniden kurmadan güncellenir. Ekibiniz için bir atölyeyle birlikte teslim edilir.',
    },
  ],
  start: {
    title: 'Nasıl başlanır',
    lead: 'Her biri tek bir soruyu hızla cevaplayan, kapsamı baştan belli küçük işler. Daha büyük bir projeden önce iyi bir ilk adım.',
    items: [
      {
        title: 'Hizmet maliyeti özeti',
        tag: 'Temel hizmetimiz',
        text: 'Teslimat, depolama ve hizmet maliyetleri hesaba katıldığında hangi müşterilerin, ürünlerin ve kanalların zarar ettirdiği.',
      },
      {
        title: 'Depo yeri kontrolü',
        tag: 'Sabit ücret',
        text: 'Bir deponun, aktarma merkezinin veya dağıtım noktasının nerede olması gerektiğini müşterilerinizin hacmine göre buluyor, gerçek aday lokasyonlarınızı taşıma maliyeti ve teslimat süresine göre karşılaştırıyoruz. Yalnızca teslimat adresleri (ya da sadece şehirler) ve hacimler yeterli.',
      },
      {
        title: 'Stok sağlık kontrolü',
        tag: 'Sabit ücret',
        text: 'Nakdin stokta nerede sıkıştığını ve nerede stoksuz kalma riskiniz olduğunu gösteren ABC-XYZ ve emniyet stoku incelemesi.',
      },
      {
        title: 'Lojistik maliyet kontrolü',
        tag: 'Sabit ücret',
        text: 'Sipariş, teslimat noktası ve dağıtım rotası başına maliyet ve her birinin nerede düşebileceği.',
      },
      {
        title: 'Ürün yelpazenizin mini analizi',
        tag: 'Ücretsiz',
        text: 'İlk görüşmeden sonra ve bir gizlilik sözleşmesi (NDA) kapsamında, ürün bazında 12 aylık satışları gönderin: yalnızca ürün kodları ve aylık miktarlar, müşteri adı veya fiyat olmadan. 5 gün içinde bir ABC-XYZ grafiği ve üç bulgu gönderiyoruz.',
      },
      {
        title: 'Dernek ve odalar için seminer',
        tag: 'Ücretsiz, gruplar için',
        text: 'Dernekler, ticaret ve sanayi odaları ve ihracatçı birlikleri için: çevrim içi 30 dakika, kurgusal bir örnek üzerinde. Katılımcılar kendi rakamlarıyla kendi başlarına çalışır, hiçbir şey paylaşmaz.',
      },
    ],
  },
  servicesPage: {
    title: 'Hizmetler | Meridel Advisory',
    description:
      'Tedarik zinciri ve lojistik danışmanlığı: hizmet maliyeti, depo yeri ve ağlar, stok ve ABC-XYZ analizi, taşıma ve koridorlar, lojistik emisyonları, veri analizi ve panolar. Ayrıca web siteleri ve yapay zekâ ile içerik.',
    h1: 'Hizmetler',
    lead: 'Lojistiğin kârınızı nerede erittiğini hizmet maliyetinden başlayarak bulup düzeltiyoruz. Her proje net bir öneri ve ekibinizin kullanmaya devam ettiği araçlarla biter. Ayrıca şirket siteleri kuruyor ve yapay zekâ ile içerik hazırlıyoruz.',
    independentTitle: 'Bağımsız olmak için kurulduk',
    independentText:
      'Navlun, depolama ya da yazılım satmıyoruz. Her seçeneği dürüstçe karşılaştırabilmemizi sağlayan da bu; finans ve operasyon birlikte baktığında önerilerimizin ayakta kalmasının nedeni de.',
    workshopsTitle: 'Atölyeler ve eğitimler',
    workshopsText:
      'Analistler, planlamacılar ve yöneticiler için yarım günden iki güne kadar oturumlar; yüz yüze veya çevrim içi, İngilizce, Azerbaycan Türkçesi veya Türkçe. Kendi verilerinizi kullanırız; böylece oturumda kurulan panolar ve modeller sizde kalır.',
    workshopTopics: [
      'İnsanların gerçekten okuduğu pano tasarımı',
      'Power Query, Alteryx ve Tableau Prep ile veri hazırlığı',
      'Lojistik KPI’ları: neyi, nasıl ölçmeli',
      'Tedarik zinciri analitiğinde yapay zekâ ve otomasyon',
    ],
    pricingTitle: 'Nasıl fiyatlandırıyoruz',
    pricingText:
      'Ücretsiz ilk görüşmeden sonra soruyu, kapsamı, süreyi ve sabit ücreti içeren kısa bir teklif gönderiyoruz. Ucu açık saatlik faturalama yok.',
  },
  diagrams: {
    example: 'Temsili örnek',
    modes: {
      title: 'Mod seçimi: maliyet ve süre',
      x: 'Daha hızlı',
      y: 'Ton başına daha ucuz',
      sea: 'Deniz',
      river: 'Nehir',
      rail: 'Demiryolu',
      multimodal: 'Demiryolu + karayolu',
      road: 'Karayolu',
    },
    network: {
      title: 'En iyi depo yerini bulmak',
      customers: 'Müşteriler, hacme göre',
      sites: 'Aday lokasyonlar',
      best: 'En iyi lokasyon',
    },
    abc: {
      title: 'ABC-XYZ: her grup için bir politika',
      value: 'Değer',
      demand: 'Talep',
      rows: ['A', 'B', 'C'],
      cols: ['X istikrarlı', 'Y değişken', 'Z düzensiz'],
      cells: [
        ['Yalın stok, otomatik sipariş', 'Emniyet stoku, yakın takip', 'Siparişe göre al veya üret'],
        ['Otomatik sipariş', 'Standart emniyet stoku', 'Küçük tampon veya siparişe göre'],
        ['Basit min–maks', 'Periyodik gözden geçirme', 'Gözden geçir veya listeden çıkar'],
      ],
    },
    cts: {
      title: 'Aynı satış, farklı kâr',
      a: 'Müşteri A',
      b: 'Müşteri B',
      margin: 'Brüt marj',
      costs: 'Hizmet maliyeti',
      net: 'Net kâr',
      currency: 'EUR',
    },
    carbon: {
      title: 'Taşınan ton başına CO₂e',
      note: 'Endeks, tamamen karayolu = 100',
      rows: [
        { label: 'Tamamen karayolu', value: 100 },
        { label: 'Demiryolu, iki uçta karayolu', value: 42 },
        { label: 'Önce deniz, sonra demiryolu', value: 26 },
      ],
    },
    dash: {
      title: 'Teslimat performansı',
      kpis: [
        { label: 'Tamamlanan', value: '%94,2' },
        { label: 'Zamanında', value: '%88,6' },
        { label: 'Ort. teslimat', value: '41 dk' },
      ],
      funnelTitle: 'Sipariş hunisi',
      stages: ['Oluşturuldu', 'Kabul edildi', 'Teslim alındı', 'Teslim edildi'],
      failTitle: 'Siparişler nerede başarısız oluyor',
      fails: ['Kurye yok', 'Mağaza gecikmesi', 'Müşteri'],
    },
    web: {
      title: 'Sade bir şirket sitesi',
      address: 'sirketiniz.com',
      menu: ['Ürünler', 'Hakkımızda', 'İletişim'],
      headline: 'Ne yaptığınız, tek net cümleyle',
      button: 'Bize yazın',
      cards: ['Ürünler', 'Teslimat', 'Fiyatlar'],
      langs: ['TR', 'EN', 'AZ'],
    },
    content: {
      title: 'Konudan hazır paylaşıma',
      steps: [
        { label: 'Konu ve üslup', text: 'Sizinle birlikte belirliyoruz', who: 'Birlikte' },
        { label: 'Taslak', text: 'Metin, görsel ve seslendirme', who: 'YZ ile' },
        { label: 'Kontrol', text: 'Her bilgi ve her satır', who: 'Bir insan' },
        { label: 'Yayın', text: 'Sizin onayınızdan sonra', who: 'Siz' },
      ],
      note: 'Onayınız olmadan hiçbir şey yayımlanmaz.',
    },
  },
  insights: en.insights,
  anim: en.anim,
  about: {
    title: 'Hakkımızda | Meridel Advisory',
    description:
      'Meridel Advisory, Varşova ve Bakü’den çalışan, tedarik zinciri, finans ve veri uzmanlarından oluşan küçük ve bağımsız bir ekiptir.',
    h1: 'Hakkımızda',
    lead: 'Meridyen, denizcilerin konumlarını belirlemek için kullandığı çizgidir. Biz de tedarik zinciriniz için aynısını yapıyoruz: nerede durduğunuzu tespit ediyor, ardından net bir yön belirliyoruz.',
    bio: [
      'Meridel Advisory, tedarik zinciri, finans ve veri uzmanlarından oluşan küçük ve bağımsız bir ekiptir. Varşova ve Bakü’den; Azerbaycan, BAE, Polonya ve Türkiye’de lojistiğin büyük bir maliyet olduğu şirketlerle ve Avrupa, Kafkasya, Orta Asya, Çin ve Körfez arasında ticaret yapan şirketlerle çalışıyoruz.',
      'Deneyimimizi Polonya ve Azerbaycan’daki uluslararası şirketlerin içinde edindik: bankacılık, sağlık ve tıbbi ürünler, perakende, yapı malzemeleri üretimi, hızlı teslimat ve araç çağırma hizmetleri. Lojistik, maliyet ve hizmet kararlarının gerçekte nasıl alındığını ve bir modelin danışmanlar gittikten sonra da kullanılması için ne gerektiğini orada öğrendik.',
      'Çalışmalarımız lojistik ağ ve hizmet maliyeti modellerini, stok risk simülasyonlarını, depo yeri çalışmalarını, lojistik karbon emisyonu hesaplamalarını, teslimat performansı analitiğini ve bunları izleyen panoları kapsar. Bu modeller birlikte Benelüks, DACH, İberya, İtalya ve daha geniş EMEA bölgesinde yıllık 700.000 avronun üzerinde tasarruf sağladı.',
      'Geçmişimiz operasyon kadar finansa da dayandığı için her önerimiz yalnızca operasyonel göstergelere değil, kâr-zarar tablosuna da bağlıdır.',
    ],
    industriesTitle: 'Çalıştığımız sektörler',
    industries: [
      'Bankacılık ve finansal hizmetler',
      'Sağlık ve tıbbi ürünler',
      'Perakende',
      'Yapı malzemeleri üretimi',
      'Hızlı teslimat ve araç çağırma',
      'Lojistik ve taşımacılık',
    ],
    founderTitle: 'Kurucu',
    founderRole: 'Kurucu, tedarik zinciri finansı ve ağ optimizasyonu',
    credentialsTitle: 'Eğitim ve sertifikalar',
    credentials: [
      'Veri Bilimi yüksek lisansı (WSB Üniversitesi, Polonya), derece ile',
      'Muhasebe ve Denetim yüksek lisansı (UNEC, Azerbaycan)',
      'Finans lisans diploması (UNEC, Azerbaycan)',
      'Alteryx Designer Core sertifikası',
      'Alteryx, Tableau ve Python alanında J.P. Morgan Greenbelt sertifikası',
      'CFA Institute Investment Foundations',
    ],
    toolsTitle: 'Kullandığımız araçlar',
    languagesTitle: 'Diller',
    languages: 'İngilizce, Azerbaycan Türkçesi ve Türkçe',
    principlesTitle: 'Nasıl çalışıyoruz',
    principles: [
      { title: 'Önce gerçekler, sonra görüşler', text: 'Her öneri kendi verilerinize dayanır ve hesabı açıkça gösteririz.' },
      { title: 'Tek ve net bir yön', text: 'Seçenekleri karşılaştırır, sonra birini öneririz. Elinizde yalnızca bir olasılıklar listesi kalmamalı.' },
      { title: 'Kalıcı araçlar', text: 'Modeller ve panolar belgelenerek teslim edilir; ekibiniz onları biz olmadan da çalıştırabilir.' },
    ],
  },
  contact: {
    title: 'İletişim | Meridel Advisory',
    description: 'Meridel Advisory ile ücretsiz 20 dakikalık bir görüşme planlayın.',
    h1: '20 dakikalık bir görüşmeyle başlayın',
    lead: 'Neye karar vermeye çalıştığınızı bize yazın. İlk görüşme ücretsizdir; size uygun ekip biz değilsek bunu açıkça söyleriz.',
    emailLabel: 'Bize yazın',
    whatTitle: 'Eklemeniz faydalı olur',
    what: [
      'Karar veya sorun, bir iki cümleyle',
      'Verilerinizin hangi sistemlerde olduğu (ERP, TMS, planlama araçları, tablolar)',
      'Varsa, yetiştirmeniz gereken bir tarih',
    ],
    locationTitle: 'Neredeyiz',
    location:
      'Varşova, Polonya ve Bakü, Azerbaycan. Azerbaycan, BAE, Polonya ve Türkiye’deki şirketlerle çalışıyoruz. Görüşmeler yüz yüze veya çevrim içi.',
    linkedinLabel: 'LinkedIn’de Tural Bayramli',
  },
  cta: {
    title: 'Tedarik zincirinizde vermeniz gereken bir karar mı var?',
    text: 'Bize anlatın. İlk görüşme ücretsiz.',
    button: 'Ücretsiz görüşme planlayın',
  },
  footer: {
    rights: 'Tüm hakları saklıdır.',
    tagline: 'Avrupa’dan Asya’ya ve Körfez’e tedarik zinciri ve lojistik danışmanlığı.',
  },
  notFound: {
    title: 'Sayfa bulunamadı',
    text: 'Bu sayfa mevcut değil veya taşındı.',
    home: 'Ana sayfaya git',
  },
};

export const ui: Record<Lang, Dict> = { en, az, tr };
export const t = (lang: Lang): Dict => ui[lang];

export function formatDate(date: Date, lang: Lang): string {
  if (lang === 'az') {
    const months = ['yanvar', 'fevral', 'mart', 'aprel', 'may', 'iyun', 'iyul', 'avqust', 'sentyabr', 'oktyabr', 'noyabr', 'dekabr'];
    return `${date.getUTCDate()} ${months[date.getUTCMonth()]} ${date.getUTCFullYear()}`;
  }
  return date.toLocaleDateString('en-GB', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
}
