import type { Lang } from './ui';

// Article topics, as on the Insights pages and in the menu.
export const TOPICS = ['strategy', 'logistics', 'inventory', 'data'] as const;
export type TopicId = (typeof TOPICS)[number];

const names: Record<Lang, Record<TopicId, { name: string; text: string }>> = {
  en: {
    strategy: {
      name: 'Supply chain strategy',
      text: 'Network design, warehouse location and what it really costs to serve each customer.',
    },
    logistics: {
      name: 'Logistics and transport',
      text: 'Freight costs, transport modes and corridors, and the emissions they cause.',
    },
    inventory: {
      name: 'Inventory and planning',
      text: 'How much stock to hold, of which items, and how good your forecasts really are.',
    },
    data: {
      name: 'Data and analytics',
      text: 'KPIs, dashboards and the data work behind faster logistics decisions.',
    },
  },
  az: {
    strategy: {
      name: 'Təchizat zənciri strategiyası',
      text: 'Şəbəkə dizaynı, anbarın yeri və hər müştəriyə xidmətin əslində nəyə başa gəldiyi.',
    },
    logistics: {
      name: 'Logistika və daşıma',
      text: 'Daşıma xərcləri, nəqliyyat növləri və dəhlizlər, eləcə də onların yaratdığı emissiyalar.',
    },
    inventory: {
      name: 'Ehtiyat və planlaşdırma',
      text: 'Hansı məhsuldan nə qədər ehtiyat saxlamaq və proqnozlarınızın əslində nə qədər dəqiq olduğu.',
    },
    data: {
      name: 'Məlumat və analitika',
      text: 'KPI-lar, panellər və logistika qərarlarını sürətləndirən məlumat işi.',
    },
  },
  // Turkish names label the menu links; the topic pages themselves are in English.
  tr: {
    strategy: {
      name: 'Tedarik zinciri stratejisi',
      text: 'Ağ tasarımı, depo yeri ve her müşteriye hizmetin gerçekte neye mal olduğu.',
    },
    logistics: {
      name: 'Lojistik ve taşıma',
      text: 'Navlun maliyetleri, taşıma modları ve koridorlar ile bunların yol açtığı emisyonlar.',
    },
    inventory: {
      name: 'Stok ve planlama',
      text: 'Hangi üründen ne kadar stok tutulmalı ve tahminleriniz gerçekte ne kadar doğru.',
    },
    data: {
      name: 'Veri ve analitik',
      text: 'KPI’lar, panolar ve lojistik kararlarını hızlandıran veri çalışması.',
    },
  },
};

export const topic = (lang: Lang, id: TopicId) => names[lang][id];
export const topicPath = (id: TopicId) => `/insights/topics/${id}`;
