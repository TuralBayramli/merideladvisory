// Land polygons for the globe texture. Run from the repo root: node social/video/story3d/earth.mjs
import fs from 'node:fs';
import { feature } from 'topojson-client';
const topo = JSON.parse(fs.readFileSync('node_modules/world-atlas/land-50m.json', 'utf-8'));
const f = feature(topo, topo.objects.land); const g = f.features ? f.features[0].geometry : f.geometry;
const rings = g.coordinates.map((p) => p[0]).filter((r) => r.length > 14).map((r) => r.filter((_, i) => i % 2 === 0 || r.length < 60).map((c) => c.map((v) => +v.toFixed(1))));
fs.writeFileSync('social/video/story3d/earth.js', 'export default ' + JSON.stringify(rings) + ';\n');
