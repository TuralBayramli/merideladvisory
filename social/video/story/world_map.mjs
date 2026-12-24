// Land outline and the sea routes for the Ever Given story (Europe, Africa, Asia). Run from the repo root.
import fs from 'node:fs';
import { feature } from 'topojson-client';
import { geoMercator, geoPath } from 'd3-geo';
const topo = JSON.parse(fs.readFileSync('node_modules/world-atlas/land-110m.json', 'utf-8'));
const box = { type: 'MultiPoint', coordinates: [[-22, 62], [126, -40]] };
const pr = geoMercator().fitExtent([[0, 0], [1080, 900]], box).clipExtent([[-60, -200], [1140, 1000]]);
const line = (c) => 'M' + c.map((p) => pr(p).map((v) => v.toFixed(1)).join(' ')).join('L');
const asia = [[122, 30], [119, 23], [112, 13], [105, 3], [103.6, 1.1], [100, 3.5], [95, 6], [80, 5.3], [60, 11.5], [51.5, 12.2], [45, 12.1], [43.2, 12.8], [41, 16.5], [38, 21], [34.5, 26.5], [32.56, 29.95]];
const suez = asia.concat([[32.4, 31.4], [25, 33.7], [12, 37], [3, 37.6], [-5.6, 36], [-9.8, 37], [-9.8, 43.5], [-5.5, 48.8], [1.3, 50.9], [4, 52]]);
const cape = [[122, 30], [119, 23], [112, 13], [105, 3], [103.6, 1.1], [100, 3.5], [95, 6], [70, -8], [40, -30], [27, -36], [18, -36], [8, -20], [-8, 0], [-18.5, 12], [-18, 22], [-12, 34], [-10.5, 43.5], [-5.5, 48.8], [1.3, 50.9], [4, 52]];
fs.writeFileSync('social/video/story/world_map.json', JSON.stringify({ land: geoPath(pr).digits(1)(feature(topo, topo.objects.land)), suez: line(suez), cape: line(cape), at: pr([32.5, 30]).map(Math.round), eu: pr([4, 52]).map(Math.round), as: pr([122, 30]).map(Math.round) }));
