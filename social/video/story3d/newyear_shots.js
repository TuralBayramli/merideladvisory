// New Year greeting 2027: a snowy night, a container tree, fireworks. 3D shots, see kit.js.
const { THREE, V, rng } = K;
const lerp = (a, b, k) => a + (b - a) * k, q4 = new THREE.Quaternion(), e3 = new THREE.Euler(), v3 = V(0, 0, 0), I4 = new THREE.Quaternion();
const eul = (x, y, z) => q4.setFromEuler(e3.set(x, y, z));
const pop = (t, q, d = .34) => Math.max(.0001, back(prog(t, q, d)));
const box = (w, h, d, r = .08) => new K.RoundedBoxGeometry(w, h, d, 3, r);
const GOLD = '#f0b84a', NIGHT = { top: '#0a1330', mid: '#1d3468', low: '#0f1b3d', sun: '#dfe8ff', sunI: 2.4, sunP: [-9, 16, 12], amb: .9 };
const dot = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 0, 32, 32, 32); g.addColorStop(0, '#fff'); g.addColorStop(.35, 'rgba(255,255,255,.85)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
const points = (s, n, size, o = {}) => { const g = new THREE.BufferGeometry(), a = new Float32Array(n * 3); g.setAttribute('position', new THREE.BufferAttribute(a, 3)); const p = new THREE.Points(g, new THREE.PointsMaterial({ map: dot, size, transparent: true, depthWrite: false, toneMapped: false, fog: false, ...o })); p.frustumCulled = false; s.add(p); return [a, g, p]; };
// Snow in a box around (cx, 0, cz)
function snow(s, n, [w, h, d], size, cx = 0, cz = 0, y0 = 0) {
  const [a, g] = points(s, n, size, { opacity: .9 }), r = rng(21), P = Array.from({ length: n }, () => [r(), r(), r(), .7 + r() * .8, r() * 6]);
  return (t) => { P.forEach(([x, y, z, v, f], i) => { a[i * 3] = cx + (x - .5) * w + Math.sin(t * 1.1 + f) * w * .012; a[i * 3 + 1] = y0 + ((y - v * t * .11) % 1 + 1) % 1 * h; a[i * 3 + 2] = cz + (z - .5) * d; }); g.attributes.position.needsUpdate = true; };
}
const field = (s, c = '#e9f0ff') => { const G = new THREE.Mesh(new THREE.PlaneGeometry(500, 500), K.mat(c, { roughness: .95, envMapIntensity: .35 })); G.rotation.x = -Math.PI / 2; G.receiveShadow = true; s.add(G); };
const pine = (k) => [[1.7, 2.6, 1.9], [1.35, 2.3, 3.2], [.95, 2, 4.4]].map(([r, h, y], i) => [new THREE.ConeGeometry(r, h, 12).translate(0, y, 0), K.mat(['#1c6b4a', '#237a56', '#eaf2ff'][i], { roughness: .85 })]);
const pines = (s, at) => { const c = K.crowd(pine(), at.length); at.forEach(([x, z, k], i) => c.put(i, v3.set(x, -.5 * k, z), I4, k)); c.done(); s.add(c); };
// Present: a box with a ribbon and a bow, base at y = 0
const gift = (w, h, d, c, rb = GOLD) => { const m = K.mat(rb, { roughness: .25, metalness: .25 }), b = Math.min(w, d) * .17, bow = (x) => new THREE.TorusGeometry(b * 1.1, b * .32, 10, 24).scale(1.25, .8, 1).rotateZ(x * .45).translate(x * b * 1.25, h + b * .75, 0); return [[box(w, h, d, .07).translate(0, h / 2, 0), K.mat(c, { roughness: .4 })], [box(b, h + .04, d + .04, .02).translate(0, h / 2, 0), m], [box(w + .04, h + .04, b, .02).translate(0, h / 2, 0), m], [bow(1), m], [bow(-1), m]]; };

// ===== S1a: the old year sails off =====
shot3('S1', 0, Q.thank - EARLY, () => {
  const s = K.stage({ ...NIGHT, fog: '#1d3468', fogD: [90, 300], shadow: 46, fov: 40, sunP: [24, 34, 30], sunI: 3 }), w = K.sea({ size: 420, seg: 170, deep: '#0a2348', light: '#2a5f94', foamAt: .85 }), b = K.ship(), sn = snow(s, 900, [90, 70, 90], .8, 30, 34); s.add(w, b);
  const [a, g] = points(s, 34, 2.2, { color: '#ffd98a' });
  return (t) => { w.at(t, .6); b.position.set(-9 + t * 2, .5 + .35 * Math.sin(t * 1.3), 0); b.rotation.set(.03 * Math.sin(t * 1.1), 0, .02 * Math.sin(t * 1.5)); b.updateMatrixWorld();
    for (let i = 0; i < 34; i++) { const k = i / 33; v3.set(lerp(-20, 30, k), 13.6 - Math.sin(k * Math.PI) * 1.5 - k * 9 + 1.4 * Math.sin(k * Math.PI * 1) + 1.2, 0).applyMatrix4(b.matrixWorld); a.set([v3.x, v3.y + (Math.sin(t * 6 + i * 2) > 0 ? 0 : .06), v3.z + .4], i * 3); } g.attributes.position.needsUpdate = true;
    sn(t); s.look([88, 26, 90], [0, 20.5, 0]); s.show(); };
}, (() => { let y = 250; return L.head.map(([h, z], i) => { y += z * 1.02; return txt(64, y, h, z, i === L.head.length - 1 ? AM : CR, 'start'); }).join(''); })());
// ===== S1b: thank you =====
shot3('S1', Q.thank - EARLY, S(1)[1], () => {
  const s = K.stage({ ...NIGHT, fog: '#1d3468', fogD: [26, 90], shadow: 13, fov: 36 }), sn = snow(s, 420, [22, 16, 18], .2), a = Q.thank - EARLY; field(s); pines(s, [[-9, -12, 1.5], [-4, -17, 1.8], [3, -15, 1.6], [9, -12, 1.7], [-13, -20, 2], [14, -20, 2.2]]);
  const P = [[-2.55, .2, '#ff3d2e', '#1d1206', '#e8b088'], [-1.25, 1, '#ffb21a', '#6b3a1d', '#f3bd92'], [0, .1, '#2d6bff', '#2a1a12', '#c98d62'], [1.3, .9, '#12a5a0', '#8a4a1d', '#f3bd92'], [2.6, .2, '#7a4fe0', '#1d1206', '#e3a87e']].map(([x, z, top, hair, skin], i) => {
    const p = K.person({ top, hair, skin }); p.position.set(x, 0, z); p.rotation.y = -Math.PI / 2 + x * .05; p.smile(1);
    const hat = new THREE.Mesh(new THREE.ConeGeometry(.24, .62, 20), K.mat([GOLD, '#ff3d2e', '#fff3dc'][i % 3], { roughness: .4 })); hat.position.set(-.05, .66, 0); hat.rotation.z = .12; hat.castShadow = true; const pm = new THREE.Mesh(new THREE.SphereGeometry(.09, 12, 10), K.mat('#fff')); pm.position.y = .34; hat.add(pm); p.head.add(hat);
    const sc = new THREE.Mesh(new THREE.TorusGeometry(.27, .1, 10, 24), K.mat(['#fff3dc', '#ff3d2e', GOLD][i % 3], { roughness: .8 })); sc.rotation.x = Math.PI / 2; sc.position.y = 1.08; p.body.add(sc); s.add(p); return p; });
  [[-3.1, 2, 1.1, '#2d6bff'], [3.1, 2, 1.2, '#ff3d2e'], [.05, 2.6, .9, '#2f9e4f']].forEach(([x, z, k, c], i) => { const g = K.solid(gift(1, .9, 1, c, i === 2 ? '#fff3dc' : GOLD)); g.position.set(x, 0, z); g.rotation.y = .3 - i * .4; g.scale.setScalar(k); s.add(g); });
  return (t) => { P.forEach((p, i) => { p.position.y = .22 * Math.max(0, Math.sin(t * 7 + i * 1.3)); p.arms[i % 2].rotation.z = 2.75 + .28 * Math.sin(t * 10 + i); p.arms[i % 2].rotation.x = (i % 2 ? 1 : -1) * .35; p.head.rotation.x = .1 * Math.sin(t * 4 + i); }); sn(t); s.look([-1 + (t - a) * .5, 3.8, 20.6 - (t - a) * .3], [0, 1.7, 0]); s.show(); };
});
// ===== S2a: goods on time: the truck is the present =====
shot3('S2', S(2)[0], Q.shelves - EARLY, () => {
  const s = K.stage({ ...NIGHT, fog: '#1d3468', fogD: [50, 150], shadow: 26, fov: 38 }), sn = snow(s, 700, [50, 34, 44], .42, 4, 8), a = S(2)[0], tr = new THREE.Group(), rb = K.mat(GOLD, { roughness: .25, metalness: .25 }); field(s);
  tr.add(K.solid(K.truckParts({ cab: '#ff3d2e', box: '#2f9e4f' })), K.solid([[box(.9, 4.42, 4.12, .05).translate(-1, 3.45, 0), rb], [box(12.3, .9, 4.12, .05).translate(-1, 3.45, 0), rb], ...[1, -1].map((x) => [new THREE.TorusGeometry(1.05, .3, 12, 30).scale(1.25, .8, 1).rotateZ(x * .45).translate(-1 + x * 1.2, 6.4, 0), rb])])); s.add(tr);
  const h = K.solid(K.shopParts('#ff3d2e')); h.scale.setScalar(2.3); h.position.set(13.5, 0, -5); h.rotation.y = -.35; s.add(h);
  const road = new THREE.Mesh(new THREE.PlaneGeometry(200, 7.5), K.mat('#8fa3cc', { roughness: .9 })); road.rotation.x = -Math.PI / 2; road.position.y = .02; road.receiveShadow = true; s.add(road);
  pines(s, [[-14, -10, 2], [-7, -13, 2.4], [0, -11, 2], [6, -15, 2.6], [22, -14, 2.4], [-21, -14, 2.5]]); const lamp = new THREE.PointLight('#ffd98a', 60, 30); lamp.position.set(12, 5, 2); s.add(lamp);
  return (t) => { const k = t - a, p = ease.out(prog(t, a - .1, 1.9)); tr.position.x = lerp(-26, 0, p); tr.position.y = .05 * Math.abs(Math.sin(t * 16)) * (1 - p); tr.rotation.z = -.02 * Math.sin(prog(t, a + 1.6, .5) * Math.PI); sn(t); s.look([17 - k * .5, 10, 43 - k * .7], [1.5, 4.2, 0]); s.show(); };
});
// ===== S2b: full shelves =====
shot3('S2', Q.shelves - EARLY, Q.costs - EARLY, () => {
  const s = K.stage({ top: '#b3241c', mid: '#b3241c', low: '#b3241c', sunI: 2.6, sunP: [5, 10, 9], shadow: 11, amb: 1.2, fov: 34 }), W = K.mat('#f3e6cd', { roughness: .7 }), a = Q.shelves - EARLY, sh = K.solid([0, 1, 2, 3].map((i) => [box(8, .18, 2, .04).translate(0, .1 + i * 2.3, 0), W]).concat([-4, 4].map((x) => [box(.2, 7.2, 2, .04).translate(x, 3.6, 0), W])));
  const f = new THREE.Mesh(new THREE.PlaneGeometry(120, 120), new THREE.ShadowMaterial({ opacity: .28 })); f.rotation.x = -Math.PI / 2; f.receiveShadow = true; s.add(f, sh);
  const C = [['#2f9e4f', GOLD], ['#2d6bff', '#fff3dc'], ['#ffb21a', '#ff3d2e'], ['#fff3dc', '#ff3d2e'], ['#7a4fe0', GOLD]].map(([c, r]) => { const g = K.crowd(gift(1.2, 1.25, 1.1, c, r), 3); s.add(g); return g; });
  return (t) => { for (let i = 0; i < 15; i++) { const col = i % 5, row = Math.floor(i / 5), c = (col + row * 2) % 5; C[c].put(row, v3.set((col - 2) * 1.52, .2 + row * 2.3, .05), eul(0, (i % 3 - 1) * .1, 0), pop(t, a - .1 + ((i * 7) % 15) * .055, .28)); } C.forEach((c) => c.done()); s.look([-1.4 + (t - a) * .5, 5.2, 26.5 - (t - a) * .4], [0, 2.7, 0]); s.show(); };
});
// ===== S2c: low costs =====
shot3('S2', Q.costs - EARLY, Q.happy - EARLY, () => {
  const s = K.stage({ top: '#14539a', mid: '#14539a', low: '#14539a', sunI: 2.6, sunP: [5, 10, 8], shadow: 11, amb: 1.1, fov: 34 }), a = Q.costs - EARLY, H = [19, 13, 8, 3], D = [], r = rng(6); H.forEach((h, j) => { for (let i = 0; i < 19; i++) D.push([(j - 1.5) * 2.05 + (r() - .5) * .12, i, j, (r() - .5) * .12]); });
  const f = new THREE.Mesh(new THREE.PlaneGeometry(120, 120), new THREE.ShadowMaterial({ opacity: .26 })), c = K.crowd(K.coinParts(), D.length); f.rotation.x = -Math.PI / 2; f.receiveShadow = true; s.add(f, c);
  return (t) => { D.forEach(([x, i, j, z], q) => { const go = a + .2 + j * .1 + (18 - i) * .028, k = i < H[j] ? 0 : prog(t, go, .32); c.put(q, v3.set(x + k * (2 + j), .12 + i * .245 + k * 3.4 - k * k * 2, z + k * 4), eul(k * 5, 0, k * 3), k >= 1 ? .0001 : .95 * (1 - k * k)); }); c.done(); const g = t - a; s.look([-1 + g * .4, 6, 28.5 - g * .3], [0, 2, 0]); s.show(); };
});
// ===== S2d and S3: the container tree, 2027 and fireworks =====
const SEG = { 2: 'abged', 0: 'abcdef', 7: 'abc' };
const digit = (n, m) => { const w = 1.9, h = 3.6, k = .62, g = { a: [0, h - k / 2, w, k], d: [0, k / 2, w, k], g: [0, h / 2, w, k], f: [-w / 2 + k / 2, h * .75 - k / 4, k, h / 2 + k / 2], b: [w / 2 - k / 2, h * .75 - k / 4, k, h / 2 + k / 2], e: [-w / 2 + k / 2, h * .25 + k / 4, k, h / 2 + k / 2], c: [w / 2 - k / 2, h * .25 + k / 4, k, h / 2 + k / 2] }; return K.solid([...SEG[n]].map((q) => { const [x, y, a, b] = g[q]; return [box(a, b, .9, .16).translate(x, y, 0), m]; })); };
let treeDraw;
const tree = () => treeDraw || (treeDraw = (() => {
  const s = K.stage({ ...NIGHT, fog: '#1d3468', fogD: [70, 190], shadow: 26, fov: 40, sunI: 2.7, sunP: [-12, 22, 24] }), a = Q.happy - EARLY, sn = snow(s, 800, [46, 44, 40], .4, 0, 10); field(s); pines(s, [[-19, -18, 2.6], [-13, -24, 3], [14, -24, 3.1], [20, -17, 2.6], [-25, -28, 3.4], [27, -30, 3.6]]);
  const B = [], G = ['#1f8a4c', '#27a35c', '#177041', '#2f9e4f']; let n = 0;
  for (let row = 0; row < 6; row++) for (let i = 0; i < 6 - row; i++) { const spot = { 1: '#e2382b', 7: '#fff3dc', 9: '#e2382b', 12: '#ffb21a', 14: '#e2382b', 16: '#fff3dc', 19: '#e2382b' }[n], b = K.container(spot || G[(n * 7 + row) % 4]); b.scale.set(.5, 1, 1); b.home = [(i - (5 - row) / 2) * 3.12, 1.32 + row * 2.62]; b.n = n++; s.add(b); B.push(b); }
  const st = new THREE.Shape(); for (let i = 0; i < 10; i++) { const r = i % 2 ? .82 : 1.95, q = Math.PI / 2 + i * Math.PI / 5; st[i ? 'lineTo' : 'moveTo'](r * Math.cos(q), r * Math.sin(q)); } st.closePath();
  const star = new THREE.Mesh(new THREE.ExtrudeGeometry(st, { depth: .4, bevelEnabled: true, bevelSize: .14, bevelThickness: .2, bevelSegments: 3 }).translate(0, 0, -.2), K.mat(GOLD, { roughness: .25, metalness: .3, emissive: '#ff9d1a', emissiveIntensity: .55 })); star.castShadow = true; s.add(star);
  const [la, lg] = points(s, 66, 1.25, { vertexColors: true }), lc = new Float32Array(66 * 3); lg.setAttribute('color', new THREE.BufferAttribute(lc, 3)); const LC = ['#ffe08a', '#ff8a7a', '#9fd0ff', '#ffffff'].map((c) => new THREE.Color(c));
  const LP = []; for (let row = 0; row < 6; row++) { const c = 6 - row, half = c * 1.56, m = [16, 14, 12, 10, 8, 6][row]; for (let i = 0; i < m; i++) { const k = i / (m - 1), sag = Math.abs(Math.sin(k * Math.PI * Math.max(1, c / 2))); LP.push([lerp(-half, half, k), 2.62 * (row + 1) - .15 - sag * .7, 1.55]); } }
  const gm = K.mat(GOLD, { roughness: .22, metalness: .35, emissive: '#c26a00', emissiveIntensity: .25 }), DG = [2, 0, 2, 7].map((d, i) => { const o = digit(d, gm); o.home = (i - 1.5) * 2.5; o.position.set(o.home, 0, 5.4); s.add(o); return o; });
  [[-7.2, 4.2, 1.9, '#ff3d2e', GOLD], [7.2, 4.4, 1.8, '#2d6bff', '#fff3dc']].forEach(([x, z, k, c, r]) => { const g = K.solid(gift(1.1, 1, 1.1, c, r)); g.position.set(x, 0, z); g.rotation.y = -x * .05; g.scale.setScalar(k); s.add(g); });
  // Fireworks: bursts one after another, each 80 sparks with a short tail
  const NB = 22, NS = 80, r = rng(33), FC = ['#ffd36b', '#ff6a5a', '#7fc4ff', '#ffffff', '#8df0b0'].map((c) => new THREE.Color(c)), F = Array.from({ length: NB }, (_, i) => ({ t0: a + .12 + i * .42, x: (i % 2 ? 1 : -1) * (6 + r() * 6), y: 17 + r() * 13, c: FC[i % 5], R: 6 + r() * 4, d: Array.from({ length: NS }, () => { const z = r() * 2 - 1, q = r() * 6.283, w = Math.sqrt(1 - z * z), k = .82 + r() * .18; return [w * Math.cos(q) * k, w * Math.sin(q) * k, z * k]; }) }));
  const [fa, fg] = points(s, NB * NS * 3, 1, { vertexColors: true, blending: THREE.AdditiveBlending }), fc = new Float32Array(NB * NS * 9); fg.setAttribute('color', new THREE.BufferAttribute(fc, 3));
  return (t) => {
    B.forEach((b) => { const t0 = a - .25 + b.n * .022, k = clamp((t - t0) / .26); b.visible = t > t0; b.position.set(b.home[0], b.home[1] + (1 - k * k) * 14, 0); });
    const ts = a + .42; star.visible = t > ts; star.scale.setScalar(pop(t, ts, .4)); star.position.set(0, 17.6, 0); star.rotation.y = Math.sin(t * 1.6) * .35;
    LP.forEach(([x, y, z], i) => { la.set(t > a + .45 ? [x, y, z] : [0, -40, 0], i * 3); const c = LC[i % 4], k = .55 + .45 * Math.sin(t * 5 + i * 1.9); lc.set([c.r * k, c.g * k, c.b * k], i * 3); }); lg.attributes.position.needsUpdate = lg.attributes.color.needsUpdate = true;
    DG.forEach((o, i) => { const t0 = a + .3 + i * .09, k = clamp((t - t0) / .26); o.visible = t > t0; o.position.y = (1 - k * k) * 10; o.rotation.y = .1 * Math.sin(t * 1.4 + i * .6); });
    let j = 0; F.forEach((f) => { for (let h = 0; h < 3; h++) { const u = (t - f.t0 - h * .045) / 1.5, on = u > 0 && u < 1, rr = f.R * (1 - Math.pow(1 - clamp(u), 3)), br = on ? Math.pow(1 - u, 1.3) * (1 - h * .3) * 1.25 : 0; for (const [x, y, z] of f.d) { fa.set(on ? [f.x + x * rr, f.y + y * rr - u * u * 3.2, -13 + z * rr] : [0, -60, 0], j * 3); fc.set([f.c.r * br, f.c.g * br, f.c.b * br], j * 3); j++; } } }); fg.attributes.position.needsUpdate = fg.attributes.color.needsUpdate = true;
    sn(t); const g = t - a; s.look([-2.5 + g * .5, 11, 77 - g * .5], [0, 12.4, 0]); s.show();
  };
})());
const greet = (() => { let y = 205; return L.greet.map(([h, z], i) => { y += z * 1.1; return txt(540, y, h, z, i === L.greet.length - 1 ? AM : CR); }).join(''); })();
shot3('S2', Q.happy - EARLY, S(2)[1], tree, `<g id="gr">${greet}</g>`);
shot3('S3', S(3)[0], 1e4, tree, greet); shots[shots.length - 1].soft = true;
onSeek((t) => { const p = back(prog(t, Q.happy - .05, .3)); op($('gr'), prog(t, Q.happy - .05, .12)); tr($('gr'), `translate(540 420) scale(${(.8 + .2 * p).toFixed(3)}) translate(-540 -420)`); });
const SFX_CUES = { horn: [.35], pop: [Q.thank + .1, Q.shelves + .05, Q.shelves + .3, Q.shelves + .55, Q.happy + .1, Q.happy + .55, Q.happy + 1], crash: [] };
