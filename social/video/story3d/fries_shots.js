// "True stories" 5: McDonald's Japan flew in its fries. 3D shots, see kit.js.
const { THREE, V, rng } = K;
const lerp = (a, b, k) => a + (b - a) * k, AX = V(0, 1, 0), q4 = new THREE.Quaternion(), e3 = new THREE.Euler(), v3 = V(0, 0, 0), s3 = V(1, 1, 1), I4 = new THREE.Quaternion();
const eul = (x, y, z) => q4.setFromEuler(e3.set(x, y, z));
const hit = (t, q, d = .4) => Math.sin(clamp((t - q) / d) * Math.PI), pop = (t, q, d = .34) => Math.max(.0001, back(prog(t, q, d)));
const studio = (c, o = {}) => { const s = K.stage({ top: c, mid: c, low: c, sunI: 2.6, sunP: [5, 10, 8], shadow: 10, amb: 1.1, fov: 34, ...o }), f = new THREE.Mesh(new THREE.PlaneGeometry(120, 120), new THREE.ShadowMaterial({ opacity: .26 })); f.rotation.x = -Math.PI / 2; f.receiveShadow = true; s.add(f); return s; };
const headline = (L0, y, x = 58) => L0.map(([h, z, c]) => { y += z * 1.04; return txt(x, y, h, z, c || CR, 'start'); }).join('');
const push = (m, a) => m.arms.forEach((o) => (o.rotation.z = a));
function rain(s, n = 420, box = [26, 26, 26], c = '#b9ccff') { const g = new THREE.BufferGeometry(), r = rng(9), P = Array.from({ length: n }, () => [(r() - .5) * box[0], r() * box[1], (r() - .5) * box[2], 18 + r() * 10]), a = new Float32Array(n * 6); g.setAttribute('position', new THREE.BufferAttribute(a, 3)); const l = new THREE.LineSegments(g, new THREE.LineBasicMaterial({ color: c, transparent: true, opacity: .45 })); l.frustumCulled = false; s.add(l);
  return (t, x, y, z) => { P.forEach(([px, py, pz, v], i) => { const h = ((py - v * t) % box[1] + box[1]) % box[1]; a.set([x + px, y + h, z + pz, x + px + .16, y + h + .8, z + pz], i * 6); }); g.attributes.position.needsUpdate = true; }; }
const pathOn = (pts, r) => { const k = new THREE.CatmullRomCurve3(pts.map((p) => K.onGlobe(...p))), c = k.getPoints(160).map((p) => p.normalize().multiplyScalar(r)); return new THREE.CatmullRomCurve3(c); };
const onBall = (o, p, dir, s) => { const up = p.clone().normalize(), f = dir.clone().sub(up.clone().multiplyScalar(dir.dot(up))).normalize(), m = new THREE.Matrix4().makeBasis(f, up, f.clone().cross(up)); o.quaternion.setFromRotationMatrix(m); o.position.copy(p); o.scale.setScalar(s); };
const space = (o = {}) => { const s = K.stage({ top: '#0b0a24', mid: '#17133a', low: '#0b0a24', sunI: 3, sunP: [-2, 5, -6], shadow: 2.2, amb: .7, fov: 30, ...o }), g = new THREE.BufferGeometry(), r = rng(2), p = []; for (let i = 0; i < 500; i++) { v3.set(r() - .5, r() - .5, r() - .5).normalize().multiplyScalar(60); p.push(v3.x, v3.y, v3.z); } g.setAttribute('position', new THREE.Float32BufferAttribute(p, 3)); s.add(new THREE.Points(g, new THREE.PointsMaterial({ color: '#cfd6ff', size: 2.4, sizeAttenuation: false }))); s.globe = K.globe(); s.add(s.globe); return s; };
const camAt = (s, lat, lon, dist, shift = 0) => { const c = K.onGlobe(lat, lon, dist); s.sun.position.copy(K.onGlobe(lat + 28, lon - 38, 6)); s.look([c.x, c.y, c.z], [0, shift, 0]); };
const fries = (o) => K.solid(K.friesParts(o));
// Something dropped from above lands with a squash: returns [y, squash]
const drop = (t, q, h = 9, d = .32) => { const k = clamp((t - q) / d); return [(1 - k * k) * h, 1 - .16 * hit(t, q + d, .28)]; };
const land = (o, t, q, sc, h) => { const [y, sq] = drop(t, q, h); o.visible = t > q; o.position.y = y; o.scale.set(sc * (2 - sq), sc * sq, sc * (2 - sq)); };

// ===== S1a: no large fries =====
shot3('S1', 0, Q.ask - EARLY, () => {
  const s = studio('#ffb21a', { shadow: 12 }), f = fries(), sm = [-1, 1].map((x) => { const o = fries({ n: 24, seed: 9 + x }); o.scale.setScalar(.52); o.position.set(x * 2.3, 0, 1); o.rotation.y = -x * .3; s.add(o); return o; }); s.add(f); f.position.z = -.6;
  return (t) => { f.scale.setScalar(1.02 + .03 * Math.sin(t * 3)); f.rotation.y = -.35 + t * .2; sm.forEach((o, i) => (o.position.y = .35 * Math.max(0, Math.sin(t * 5 + i * 2)))); s.look([0, 5.4, 21.5 - t * .4], [0, 4.5, 0]); s.show(); };
}, `${txt(64, 292, L.place, 58, INK, 'start', 'Barlow')}${headline(L.head, 300)}`, true);
// ===== S1b: at the counter =====
shot3('S1', Q.ask - EARLY, Q.sorry - EARLY, () => {
  const s = studio('#12a5a0', { shadow: 12 }), a = Q.ask - EARLY, me = K.person({ top: '#ff7a1a' }), he = K.person({ top: '#fff3dc', legs: '#1d1206', hair: '#1d1206' }), f = fries(), ct = K.solid([[new K.RoundedBoxGeometry(1.3, 1.6, 3.2, 3, .1).translate(0, .8, 0), K.mat('#ff3d2e')], [new K.RoundedBoxGeometry(1.6, .16, 3.5, 3, .06).translate(0, 1.67, 0), K.mat('#fff3dc')]]);
  s.add(me, he, ct, f); me.position.set(-2.1, 0, .4); he.position.set(2, 0, .2); he.rotation.y = Math.PI; f.scale.setScalar(.72); ct.position.x = .1;
  return (t) => { const k = t - a; me.arms[1].rotation.z = 1.9 + .25 * Math.sin(k * 7); me.head.rotation.z = .2; he.smile(1); he.head.rotation.z = .1 * Math.sin(k * 5); f.scale.setScalar(.6 * pop(t, a + .25)); f.position.set(-1.1, 3.75 + .07 * Math.sin(t * 4), 0); f.rotation.y = .3 * Math.sin(t * 2); s.look([-.4 + k * .2, 4, 20 - k * .4], [0, 2.1, 0]); s.show(); };
});
// ===== S1c: sorry, only small =====
shot3('S1', Q.sorry - EARLY, Q.three - EARLY, () => {
  const s = studio('#7a4fe0', { shadow: 11 }), f = fries({ c: '#ff3d2e' }), a = Q.small1 - .08; s.add(f);
  return (t) => { const p = ease.inOut(prog(t, a, .22)), k = lerp(1.6, .72, p) * (1 + .12 * hit(t, a + .22, .25)); f.scale.set(k, k * (1 - .25 * hit(t, a + .1, .3)), k); f.rotation.y = -.3 + p * 6.28; s.look([0, 5, 19.5], [0, 2.35, 0]); s.show(); };
}, `<g id="o1">${txt(540, 560, L.only, L.onlyz, CR)}</g>`);
// ===== S1d: more than 3,000 restaurants =====
shot3('S1', Q.three - EARLY, S(1)[1], () => {
  const s = K.stage({ top: '#0d1550', mid: '#e0567a', low: '#3b2a6a', fog: '#7a4080', fogD: [60, 170], sun: '#ffc79a', sunI: 2.6, sunP: [-20, 26, 16], shadow: 42, fov: 42 }), G = new THREE.Mesh(new THREE.PlaneGeometry(600, 600), K.mat('#3f3270', { roughness: .95, envMapIntensity: .25 })); G.rotation.x = -Math.PI / 2; G.receiveShadow = true; s.add(G);
  const n = 220, on = ['#ff3d2e', '#ffb21a', '#2d6bff'].map((c) => { const g = K.crowd(K.shopParts(c), 80); s.add(g); return g; }), a = Q.three - EARLY, r = rng(5), D = Array.from({ length: n }, (_, i) => [((i % 11) - 5) * 6.6 + (r() - .5), 8 - Math.floor(i / 11) * 7.5, r()]);
  return (t) => { const g = t - a; on.forEach((c) => { for (let i = 0; i < 80; i++) c.put(i, v3.set(0, -50, 0), I4, .0001); }); D.forEach(([x, z, q], i) => on[i % 3].put(Math.floor(i / 3), v3.set(x, 0, z + g * .8), I4, 1.12 * pop(t, a - .1 + q * .7 + i * .002, .3))); on.forEach((c) => c.done()); s.look([-6 + g * .6, 20, 41 - g * .5], [0, 10, 0]); s.show(); };
}, `<text id="n1" x="540" y="560" font-family="Anton" font-size="330" fill="${AM}" text-anchor="middle"></text>${txt(540, 680, L.rest, 100, CR)}`);

// ===== S2a: from America, by ship =====
shot3('S2', S(2)[0], Q.port - EARLY, () => {
  const s = space({ top: '#071a3a', mid: '#0d2a5c', low: '#071a3a' }), curve = pathOn([[46, -125], [50, -145], [50.5, -170], [46, 165], [38, 146], [35.2, 140.6]], 1.012), tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 160, .0075, 8), new THREE.MeshBasicMaterial({ color: AM })), b = K.ship(), a = S(2)[0], n = tube.geometry.index.count, pins = [[46, -123.5], [35.7, 139.6]].map((p, i) => { const m = new THREE.Mesh(new THREE.SphereGeometry(.026, 20, 14), K.mat(i ? '#ff3d2e' : '#4fe0d6')); m.position.copy(K.onGlobe(...p, 1.01)); s.add(m); return m; }); s.add(tube, b);
  return (t) => { const p = ease.inOut(prog(t, a + .5, Math.max(1.2, Q.port - a - .8))); tube.geometry.setDrawRange(0, Math.floor(n * p / 48) * 48); const u = Math.min(p, .999); onBall(b, curve.getPointAt(u), curve.getTangentAt(u), .0036); pins.forEach((m) => m.scale.setScalar(1 + .3 * Math.sin(t * 8))); camAt(s, 34, lerp(-142, -204, p), 4.1 - p * .1, .06); s.show(); };
});
// ===== S2b: the ports slow down =====
shot3('S2', Q.port - EARLY, Q.slow - EARLY, () => {
  const s = K.stage({ top: '#2b62b8', mid: '#ffd2a0', low: '#4f86a8', fog: '#f0c9a4', fogD: [90, 330], sun: '#ffe2b0', sunI: 3.1, sunP: [-30, 40, 26], shadow: 70, fov: 42 }), w = K.sea({ size: 500, seg: 160, deep: '#0b4a6e', light: '#2a93ad', foamAt: .85 }), q = K.solid([[new THREE.BoxGeometry(190, 5, 30).translate(0, -.5, -30), K.mat('#8b8f9c', { roughness: .9 })]]), a = Q.port - EARLY, bs = [[-8, -8, 0], [6, 22, .06], [-26, 44, -.05], [30, 60, .1]].map(([x, z, y]) => { const b = K.ship(); s.add(b); return [b, x, z, y]; }), cr = [-24, 4, 30].map((x) => { const c = K.crane(); c.position.set(x, 2, -22); s.add(c); return c; }); s.add(w, q);
  const r = rng(3), pile = K.crowd([[new K.RoundedBoxGeometry(5.7, 2.4, 2.2, 1, .06), K.mat('#e8593a', { roughness: .5 })]], 60); for (let i = 0; i < 60; i++) pile.put(i, v3.set(-60 + (i % 15) * 8 + r(), 3.2 + Math.floor(i / 30) * 2.5, -37 - (Math.floor(i / 15) % 2) * 4), I4, 1); pile.done(); s.add(pile);
  return (t) => { const k = t - a; w.at(t, .5); bs.forEach(([b, x, z, y], i) => { b.position.set(x, .7 + .25 * Math.sin(t * 1.2 + i), z); b.rotation.set(.012 * Math.sin(t + i), y + .15, 0); }); s.look([46 - k * 1.6, 44 - k * .5, 104 - k * 1.5], [2, 9, 6]); s.show(); };
});
// ===== S2c: twice as long =====
shot3('S2', Q.slow - EARLY, Q.exp - EARLY, () => {
  const s = K.stage({ top: '#1f62c8', mid: '#8cc7ee', low: '#3b86b8', fog: '#8cc7ee', fogD: [70, 260], sun: '#fff0cf', sunI: 3.1, sunP: [20, 30, 34], shadow: 44, fov: 40 }), w = K.sea({ size: 420, seg: 170, deep: '#075a86', light: '#19a3bd', foamAt: .8 }), b = K.ship(), a = Q.slow - EARLY; s.add(w, b);
  return (t) => { const k = t - a; w.at(t, .7); b.position.set(-5 + k * 1.1, .5 + .4 * Math.sin(t * 1.3), 0); b.rotation.set(.04 * Math.sin(t * 1.1), 0, .025 * Math.sin(t * 1.5)); s.look([90, 24, 86], [0, 9, 0]); s.show(); };
}, `<g id="x2">${txt(540, 640, '×2', 430, CR)}</g>`);
// ===== S2d: something expensive =====
shot3('S2', Q.exp - EARLY, Q.put - EARLY, () => {
  const s = studio('#1257d8', { shadow: 11 }), n = 54, c = K.crowd(K.coinParts(), n), r = rng(6), J = Array.from({ length: n }, () => [(r() - .5) * .14, (r() - .5) * .14]), a = Q.exp - EARLY, H = [7, 14, 21, 12]; s.add(c); const D = []; H.forEach((h, j) => { for (let i = 0; i < h; i++) D.push([(j - 1.5) * 1.95, i, j]); });
  return (t) => { D.forEach(([x, i, j], q) => { const t0 = a - .15 + i * .055 + j * .08, k = clamp((t - t0) / .22); c.put(q, v3.set(x + J[q][0], .12 + i * .245 + (1 - k * k) * 9, J[q][1]), I4, t > t0 ? .93 : .0001); }); c.done(); const g = t - a; s.look([-1 + g * .3, 5.6, 25 - g * .3], [0, 2.3, 0]); s.show(); };
});
// ===== Sky with clouds =====
const clouds = (s, n = 46) => { const c = K.crowd([[new THREE.SphereGeometry(1, 18, 12), K.mat('#ffffff', { roughness: 1, envMapIntensity: .6 })]], n * 5), r = rng(15), D = Array.from({ length: n * 5 }, (_, i) => { if (i % 5 === 0) D0 = [r() * 160 - 80, -12 - r() * 5, -r() * 80 + 12, 2.2 + r() * 2.4]; const [x, y, z, k] = D0; return [x + (i % 5 - 2) * k * .8, y + (i % 2) * k * .35, z + (r() - .5) * k, k * (.75 + r() * .5)]; }); s.add(c); return (x0) => { D.forEach(([x, y, z, k], i) => c.put(i, v3.set(((x - x0) % 160 + 240) % 160 - 80, y, z), I4, s3.set(k * 1.3, k * .72, k))); c.done(); }; };
let D0;
// ===== S2e: fries on a plane =====
shot3('S2', Q.put - EARLY, Q.tons - EARLY, () => {
  const s = K.stage({ top: '#1c5fd0', mid: '#9fd2f5', low: '#cfe6f5', fog: '#bfe0f5', fogD: [40, 130], sun: '#fff0cf', sunI: 3.2, sunP: [8, 16, 12], shadow: 14, fov: 40 }), g = new THREE.Group(), p = K.plane(), f = fries(), cl = clouds(s), a = Q.put - EARLY; g.add(p, f); s.add(g); f.scale.setScalar(1.5); f.position.set(.2, .8, 0); f.rotation.y = .6;
  return (t) => { const k = t - a; cl(k * 15); g.position.set(-1.5 + ease.out(clamp(k / 1.2)) * 1.7 - 7 * (1 - ease.out(clamp(k / .6))), .25 * Math.sin(t * 2.2), 0); g.rotation.set(.1 * Math.sin(t * 1.5), -.8, .05 + .02 * Math.sin(t * 3)); f.rotation.z = .05 * Math.sin(t * 9); s.look([3.5 - k * .6, 7, 33 - k * .4], [0, .9, 0]); s.show(); };
});
// ===== S2f: more than 1,000 tons =====
shot3('S2', Q.tons - EARLY, S(2)[1], () => {
  const s = studio('#ff7a1a', { shadow: 12 }), n = 60, c = K.crowd(K.cartonParts(1.5, 1.1, 1.3, '#f1d9a8'), n), a = Q.tons - EARLY, r = rng(4), J = Array.from({ length: n }, () => (r() - .5) * .16); s.add(c); const D = []; for (let y = 0; y < 5; y++) for (let x = 0; x < 4; x++) for (let z = 0; z < 3; z++) D.push([(x - 1.5) * 1.58, y * 1.12 + .56, (z - 1) * 1.38]);
  return (t) => { D.forEach(([x, y, z], i) => { const t0 = a - .3 + i * .016, k = clamp((t - t0) / .24); c.put(i, v3.set(x, y + (1 - k * k) * 10, z), eul(0, J[i], 0), t > t0 ? 1 : .0001); }); c.done(); s.rotation.y = -.5 + (t - a) * .12; s.look([0, 6.6, 25.5], [0, 4.2, 0]); s.show(); };
}, `<text id="n2" x="540" y="500" font-family="Anton" font-size="290" fill="${INK}" text-anchor="middle"></text>${txt(540, 620, L.tons, 110, INK)}`, true);

// ===== S3a: as many small ones as you like =====
shot3('S3', S(3)[0], Q.jan - EARLY, () => {
  const s = studio('#12a5a0', { shadow: 12 }), tray = K.solid([[new K.RoundedBoxGeometry(8.4, .22, 7.4, 3, .1).translate(0, .11, 0), K.mat('#ff3d2e')], ...[[8.6, .5, .25, 0, 3.65], [8.6, .5, .25, 0, -3.65]].map(([w, h, d, x, z]) => [new K.RoundedBoxGeometry(w, h, d, 3, .1).translate(x, .25, z), K.mat('#d92f22')])]), n = 20, c = K.crowd(K.friesParts({ n: 24 }), n), a = Q.many - .1, r = rng(8), sp = Math.max(1.2, Q.jan - a - .9); s.add(tray, c); const ord = Array.from({ length: n }, (_, i) => i).sort(() => r() - .5); ord.splice(ord.indexOf(12), 1); ord.unshift(12);
  return (t) => { ord.forEach((cell, i) => { const x = (cell % 5 - 2) * 1.55, z = (Math.floor(cell / 5) - 1.5) * 1.7, t0 = i ? a + i / n * sp : S(3)[0] - .2, k = clamp((t - t0) / .24); c.put(i, v3.set(x, .22 + (1 - k * k) * 9, z), eul(0, (cell % 3 - 1) * .2, 0), t > t0 ? .66 : .0001); }); c.done(); const g = t - S(3)[0]; s.look([-2.4 + g * .35, 10, 25 - g * .15], [0, .9, 0]); s.show(); };
});
// ===== S3b: January, the large ones are back =====
shot3('S3', Q.jan - EARLY, Q.again - EARLY, () => {
  const s = studio('#2f9e4f', { shadow: 12 }), f = fries({ c: '#ff3d2e' }), a = Q.jan - EARLY; s.add(f);
  return (t) => { land(f, t, Q.large - .32, 1.3, 11); f.rotation.y = -.4 + (t - a) * .25; s.look([0, 5.4, 21.5], [0, 2.8, 0]); s.show(); };
}, `<g id="j1">${txt(540, 480, L.jan, L.janz, CR)}</g>`);
// ===== S3c: 2021, again =====
shot3('S3', Q.again - EARLY, Q.flood - EARLY, () => {
  const s = studio('#ffb21a', { shadow: 12 }), f = fries({ c: '#ff3d2e' }), a = Q.again2; s.add(f);
  return (t) => { const sh = t > a ? .13 * Math.exp(-(t - a) * 1.2) : 0; f.scale.setScalar(1.18); f.rotation.set(0, -.3, sh * Math.sin(t * 34)); f.position.x = sh * 1.2 * Math.sin(t * 41); s.look([0, 5.4, 21.5], [0, 2.8, 0]); s.show(); };
}, `<g id="y1">${txt(540, 610, '2021', 360, INK)}</g>`, true);
// ===== S3d: floods in Canada =====
shot3('S3', Q.flood - EARLY, Q.small - EARLY, () => {
  const s = K.stage({ top: '#2d3f63', mid: '#7f95ad', low: '#5a6f80', fog: '#7f95a8', fogD: [22, 95], sun: '#e3ecff', sunI: 2.5, sunP: [6, 14, 10], shadow: 22, fov: 42 }), w = K.sea({ deep: '#5b4a34', light: '#9a8058', foam: '#d8c8a4', foamAt: .8 }), n = 60, r = rng(19), tr = K.crowd([[new THREE.ConeGeometry(1.5, 4.4, 9).translate(0, 3, 0), K.mat('#1f6a45', { roughness: .85 })], [new THREE.ConeGeometry(1.15, 3, 9).translate(0, 4.8, 0), K.mat('#27805a', { roughness: .85 })]], n), D = Array.from({ length: n }, (_, i) => [(r() - .5) * 60, -6 - r() * 46, .8 + r() * .9]), h = K.solid(K.shopParts('#c8452f')), cs = ['#2d6bff', '#ffb21a'].map((c) => { const o = K.container(c); s.add(o); return o; }), rn = rain(s, 620, [30, 26, 24], '#dfe8f5'), a = Q.flood - EARLY; s.add(w, tr, h);
  for (let i = 0; i < 6; i++) { const m = new THREE.Mesh(new THREE.ConeGeometry(16, 22 + (i % 3) * 6, 6), K.mat('#4c6270', { roughness: .95, flatShading: true })); m.position.set(-50 + i * 20, 6, -72); s.add(m); }
  D.forEach(([x, z, k], i) => tr.put(i, v3.set(x, -1.6, z), I4, k)); tr.done();
  return (t) => { const k = t - a; w.at(t * .9, .5); h.position.set(2.6, -1.1, -8); h.rotation.set(0, -.3, .06); h.scale.setScalar(1.25); K.float(cs[0], -2.6 + k * .9, 1.2, t, { a: .5, yaw: .35, sink: .5 }); K.float(cs[1], -5.5 + k * .7, -7, t, { a: .5, yaw: -.4, sink: .6 }); rn(t, 0, -2, 4); s.look([1 - k * .2, 5.4, 17.5 - k * .3], [0, 2.1, 0]); s.show(); };
});
// ===== S3e: and again, only small =====
shot3('S3', Q.small - EARLY, S(3)[1], () => {
  const s = studio('#ff3d2e', { sunI: 2.4, shadow: 11 }), f = fries({ n: 24 }), a = Q.small - EARLY; s.add(f);
  return (t) => { land(f, t, a + .02, .74, 7); f.rotation.y = -.4 + (t - a) * .4; s.look([0, 4.6, 17], [0, 2.7, 0]); s.show(); };
}, `<g id="o2">${txt(540, 560, L.only, L.onlyz, CR)}</g>`);

// ===== S4a: one coin by sea, twelve by air =====
shot3('S4', S(4)[0], Q.planb - EARLY, () => {
  const s = studio('#0f8f8a', { shadow: 12 }), c = K.crowd(K.coinParts(), 13), b = K.ship(), p = K.plane(), a = S(4)[0], t12 = Q.twelve - .25, r = rng(6), J = Array.from({ length: 13 }, () => [(r() - .5) * .12, (r() - .5) * .12]); s.add(c, b, p); b.scale.setScalar(.052); p.scale.setScalar(.235);
  return (t) => { for (let i = 0; i < 13; i++) { const sea = i === 12, t0 = sea ? a + .25 : t12 + i * .06, k = clamp((t - t0) / .2); c.put(i, v3.set((sea ? 1.75 : -1.75) + J[i][0], .12 + (sea ? 0 : i * .245) + (1 - k * k) * 8, J[i][1]), I4, t > t0 ? 1 : .0001); } c.done(); const top = .3 + .245 * 11 * ease.out(prog(t, t12, .8)); p.position.set(-1.75, top + .75 + .08 * Math.sin(t * 3), 0); p.rotation.set(.12 * Math.sin(t * 2), -.45, .08); b.position.set(1.75, .42 + .02 * Math.sin(t * 2), 0); b.rotation.set(0, -.45, .03 * Math.sin(t * 2.4)); const g = t - a; s.look([0, 4.8, 21.5 - g * .15], [0, 1.9, 0]); s.show(); };
}, `<g id="t1">${txt(540, 520, '×12', 320, AM)}</g>`);
// ===== S4b: no plan B =====
shot3('S4', Q.planb - EARLY, Q.find - EARLY, () => {
  const s = studio('#7a4fe0', { shadow: 11 }), f = fries({ c: '#ff3d2e', full: false }), one = new THREE.Mesh(new K.RoundedBoxGeometry(.21, 2.1, .21, 1, .03), K.mat('#ffc62e', { roughness: .55 })), a = Q.planb - EARLY; one.castShadow = true; one.position.set(.35, 1.95, 0); one.rotation.z = -.22; f.add(one); s.add(f);
  return (t) => { f.scale.setScalar(1.45 * (1 + .05 * hit(t, a, .3))); f.rotation.y = -.35 + (t - a) * .22; one.rotation.z = -.22 + .05 * Math.sin(t * 6); s.look([0, 8, 20], [0, 1.9, 0]); s.show(); };
}, `<g id="b1">${txt(540, 520, L.planb, L.planbz, CR)}</g>`);
// ===== S4c: find the one product =====
shot3('S4', Q.find - EARLY, Q.keep - EARLY, () => {
  const s = studio('#1d2a5c', { shadow: 12, amb: 1.3 }), W = K.mat('#e8dcc4', { roughness: .7 }), sh = K.solid([0, 1, 2, 3].map((i) => [new K.RoundedBoxGeometry(8, .18, 2, 2, .04).translate(0, .1 + i * 2.3, 0), W]).concat([-4, 4].map((x) => [new K.RoundedBoxGeometry(.2, 7.2, 2, 2, .04).translate(x, 3.6, 0), W]))), g = K.crowd(K.cartonParts(1, 1.3, .9, '#8794b5'), 14), f = fries({ n: 24 }), a = Q.find - EARLY; s.add(sh, g, f); let n = 0; for (let i = 0; i < 15; i++) if (i !== 7) g.put(n++, v3.set((i % 5 - 2) * 1.5, .85 + Math.floor(i / 5) * 2.3, 0), eul(0, (i % 3 - 1) * .1, 0), 1); g.done(); const lt = new THREE.PointLight('#ffd98a', 0, 12); lt.position.set(0, 4.4, 3); s.add(lt);
  return (t) => { const p = ease.inOut(prog(t, a + .55, .4)); f.position.set(0, 2.5 + p * .1, .1 + p * 2.6); f.scale.setScalar(lerp(.42, .72, p)); f.rotation.y = p * 6.28 - .2; lt.intensity = 9 * p; s.look([-1.2 + (t - a) * .3, 5, 22 - (t - a) * .3], [0, 2.9, 0]); s.show(); };
});
// ===== S4d: keep extra stock of it =====
shot3('S4', Q.keep - EARLY, Q.ask4 - EARLY, () => {
  const s = studio('#2f9e4f', { shadow: 12 }), c = K.crowd(K.friesParts({ n: 24 }), 15), a = Q.keep - EARLY; s.add(c); const D = []; for (let row = 0; row < 3; row++) for (let i = 0; i < 5; i++) D.push([(i - 2) * 1.5, row * 1.75, 1.6 - row * 1.7]); const st = K.solid([0, 1].map((i) => [new K.RoundedBoxGeometry(8, 1.75 * (i + 1), 1.65, 3, .08).translate(0, .875 * (i + 1), -.1 - i * 1.7), K.mat('#fff3dc')])); s.add(st);
  return (t) => { D.forEach(([x, y, z], i) => { const t0 = a - .1 + i * .075, k = clamp((t - t0) / .24); c.put(i, v3.set(x, y + (1 - k * k) * 9, z), eul(0, (i % 3 - 1) * .12, 0), t > t0 ? .62 : .0001); }); c.done(); const g = t - a; s.look([-2 + g * .4, 6.6, 25 - g * .2], [0, 2.4, 0]); s.show(); };
});
// ===== S4e: what is your French fry? =====
shot3('S4', Q.ask4 - EARLY, S(4)[1], () => {
  const s = studio('#ff3d2e', { sunI: 2.4, shadow: 12 }), f = fries(), a = Q.ask4 - EARLY; s.add(f);
  return (t) => { f.scale.setScalar(1.02 * pop(t, a + .05)); f.position.y = .5 * Math.max(0, hit(t, Q.fry, .4)); f.rotation.y = -.4 + Math.sin(t * 1.8) * .35; s.look([0, 5, 20.5], [0, 4.3, 0]); s.show(); };
}, (() => { let y = 250; return L.ask.map(([h, z]) => { y += z * 1.12; return txt(540, y, h, z, CR); }).join(''); })());
// SVG parts that follow the voice
const inn = (id, q, d = .12) => (t) => op($(id), prog(t, q, d));
const FX = [inn('o1', Q.small1 - .05), inn('x2', Q.twice - .05), inn('j1', Q.jan), inn('y1', S(3)[0]), inn('o2', Q.small + .3), inn('t1', Q.twelve - .05), inn('b1', Q.planb + .25)];
const num = (n) => Math.round(n).toLocaleString('en-US').replace(',', L.lang === 'az' ? ' ' : ',') + '+';
onSeek((t) => { FX.forEach((f) => f(t)); $('n1').textContent = num(3000 * ease.out(prog(t, Q.three - .05, .9))); $('n2').textContent = num(1000 * ease.out(prog(t, Q.tons - .05, .7))); });
const SFX_CUES = { horn: [Q.port + .3], crash: [Q.large, Q.flood + .2], pop: [Q.ask + .2, Q.small1, Q.twice, Q.small + .3, Q.twelve, Q.find + .5, Q.fry] };
