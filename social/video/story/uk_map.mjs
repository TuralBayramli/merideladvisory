// Outline of the UK and 900 illustrative restaurant dots (denser around cities, not real addresses)
// for the KFC story. Run from the repo root: node social/video/story/uk_map.mjs
import fs from 'node:fs';
import { feature } from 'topojson-client';
import { geoMercator, geoPath, geoContains } from 'd3-geo';
const topo = JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-50m.json', 'utf-8'));
const uk = feature(topo, topo.objects.countries.geometries.find((g) => g.id === '826'));
uk.geometry.coordinates = uk.geometry.coordinates.filter((p) => Math.max(...p[0].map((c) => c[1])) < 59.2 && p[0].length > 12);
const pr = geoMercator().fitExtent([[0, 0], [760, 1120]], uk);
let s = 7; const rnd = () => ((s = (s * 16807) % 2147483647) / 2147483647);
const g = () => Math.sqrt(-2 * Math.log(rnd() + 1e-9)) * Math.cos(6.28318 * rnd());
const cities = [[-0.12, 51.5, 9, .32], [-1.9, 52.48, 5, .22], [-2.24, 53.48, 4, .2], [-1.55, 53.8, 3, .2], [-4.25, 55.86, 3, .22], [-1.6, 54.97, 2, .15], [-2.6, 51.45, 2, .18], [-3.2, 51.5, 1.5, .18], [-2.98, 53.4, 2, .12], [-1.47, 53.38, 2, .15], [-1.15, 52.95, 2, .18], [-1.4, 50.92, 1.5, .18], [-3.2, 55.93, 1.5, .15], [-5.93, 54.6, 1.6, .15], [-4.14, 50.4, .8, .15], [1.29, 52.63, .8, .2], [-0.14, 50.85, 1, .2], [-1.24, 54.57, 1, .12], [-0.34, 53.75, .8, .12], [-2.1, 57.15, .5, .1]];
const tot = cities.reduce((a, c) => a + c[2], 0);
const pts = [];
while (pts.length < 900) {
  let p;
  if (rnd() < .72) { let r = rnd() * tot, c; for (c of cities) if ((r -= c[2]) < 0) break; p = [c[0] + g() * c[3] * 1.5, c[1] + g() * c[3]]; }
  else p = [-5.5 + rnd() * 7.2, 50.2 + rnd() * 5.6];
  if (geoContains(uk, p)) pts.push(pr(p).map((v) => Math.round(v * 10) / 10));
}
const wh = { rugby: [-1.26, 52.37], n: [-2.6, 53.6], s: [-0.4, 51.3], w: [-2.9, 51.6], sc: [-3.7, 55.85], ne: [-1.4, 54.5] };
for (const k in wh) wh[k] = pr(wh[k]).map((v) => Math.round(v));
fs.writeFileSync('social/video/story/uk_map.json', JSON.stringify({ path: geoPath(pr).digits(1)(uk), pts, wh }));
console.log(wh, pts.length);
